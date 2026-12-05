"""Security and consistency checks for Sade Kod. Python standard library only.

  python scripts/check_security.py                 check the repository
  python scripts/check_security.py release ZIP     check a release ZIP against the repository

Run it from the repository root. Exit code 0 = all checks passed.
"""

import hashlib
import re
import subprocess
import sys
import unicodedata
import zipfile
from pathlib import Path

ENGLISH_RULES = ("skill/SKILL.md", "CLAUDE.md", "AGENTS.md", ".cursor/rules/sade-kod.mdc")
SKILL_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# One character class per first letter keeps these patterns from matching their own source text.
SECRET_PATTERNS = {
    "GitHub token": r"gh[p]_[A-Za-z0-9]{36}|gh[ousr]_[A-Za-z0-9]{36}|github_pa[t]_[A-Za-z0-9_]{50,}",
    "Anthropic key": r"sk-an[t]-[A-Za-z0-9_-]{20,}",
    "OpenAI-style key": r"sk-[A-Za-z0-9]{32,}",
    "AWS access key": r"A[K]IA[0-9A-Z]{16}",
    "Google API key": r"AI[z]a[0-9A-Za-z_-]{35}",
    "Slack token": r"xo[x][baprs]-[A-Za-z0-9-]{10,}",
    "Private key": r"-----BEGIN [A-Z ]*PRIVATE KE[Y]-----",
}
# Invisible or direction-changing characters can hide text from a reviewer.
HIDDEN_CHARS = {chr(code) for code in (0x200B, 0x200C, 0x200D, 0x2060, *range(0x202A, 0x202F), *range(0x2066, 0x206A))}


def read(path):
    return Path(path).read_text(encoding="utf-8")


def frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    data, section = {}, None
    for line in match.group(1).split("\n"):
        key, _, value = line.strip().partition(":")
        value = value.strip().strip('"')
        if line.startswith("  ") and section:
            data[section][key] = value
        elif value:
            data[key], section = value, None
        else:
            data[key], section = {}, key
    return data


def check_skill_file(path):
    errors = []
    data = frontmatter(read(path))
    if data is None:
        return [f"{path}: YAML frontmatter is missing"]
    if data.get("name") != "sade-kod":
        errors.append(f"{path}: name must be sade-kod")
    if not 1 <= len(data.get("description", "")) <= 1024:
        errors.append(f"{path}: description must be 1-1024 characters")
    extra = set(data) - SKILL_FIELDS
    if extra:
        errors.append(f"{path}: fields outside the Agent Skills standard: {sorted(extra)}")
    if not isinstance(data.get("metadata", {}), dict):
        errors.append(f"{path}: metadata must be a mapping")
    return errors


def rules_body(path):
    text = read(path)
    start = text.index("## 1.")
    end = text.index("\n", text.index("  - Undo", start))
    return text[start:end].strip()


def bullets_per_section(path):
    sections = re.split(r"\n## ", read(path).split("---", 2)[2])[1:]
    return [len(re.findall(r"^- ", section, re.M)) for section in sections]


def check_rules():
    errors = []
    bodies = {path: hashlib.sha256(rules_body(path).encode()).hexdigest() for path in ENGLISH_RULES}
    if len(set(bodies.values())) != 1:
        errors.append(f"English rule text differs between files: { {p: h[:8] for p, h in bodies.items()} }")
    if bullets_per_section("skill/SKILL.md") != bullets_per_section("skill/SKILL.tr.md"):
        errors.append("SKILL.md and SKILL.tr.md have different rule structure")
    for path in ("skill/SKILL.md", "skill/SKILL.tr.md"):
        errors += check_skill_file(path)
    return errors


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
    return [name for name in out.decode().split("\0") if name]


def check_content():
    errors = []
    for name in tracked_files():
        data = Path(name).read_bytes()
        if b"\0" in data or len(data) > 1_000_000:
            errors.append(f"{name}: binary or very large file is not expected in this repository")
            continue
        text = data.decode("utf-8", errors="replace")
        for label, pattern in SECRET_PATTERNS.items():
            if re.search(pattern, text):
                errors.append(f"{name}: looks like a {label}")
        hidden = sorted(f"U+{ord(c):04X}" for c in set(text) & HIDDEN_CHARS)
        if hidden:
            errors.append(f"{name}: hidden or direction-changing characters {hidden}")
        if any(unicodedata.category(c) == "Cc" and c not in "\n\t\r" for c in text):
            errors.append(f"{name}: control characters")
    return errors


def check_workflows():
    errors = []
    for path in sorted(Path(".github/workflows").glob("*.y*ml")):
        text = path.read_text(encoding="utf-8")
        if not re.search(r"^permissions:", text, re.M):
            errors.append(f"{path}: needs a top-level permissions block")
        if "pull_request_target" in text:
            errors.append(f"{path}: pull_request_target runs fork code with secrets")
        for line in text.split("\n"):
            risky = re.search(r"\$\{\{\s*(github\.event\.|github\.head_ref|inputs\.)", line)
            if risky and not re.match(r"\s*([A-Z_][A-Z0-9_]*|if|ref|group):", line):
                errors.append(f"{path}: pass event values through an env variable, not into a command: {line.strip()}")
        for action in re.findall(r"^\s*-?\s*uses:\s*(\S+)", text, re.M):
            if not (action.startswith("actions/") or re.search(r"@[0-9a-f]{40}$", action)):
                errors.append(f"{path}: {action} must be an official actions/* action or pinned to a full commit SHA")
    return errors


def check_release(zip_path):
    errors = []
    expected = {
        "sade-kod/SKILL.md": Path("skill/SKILL.md"),
        "sade-kod/LICENSE": Path("LICENSE"),
        "sade-kod/references/before-after.md": Path("skill/references/before-after.md"),
    }
    with zipfile.ZipFile(zip_path) as archive:
        if archive.testzip() is not None:
            errors.append("ZIP has a damaged entry")
        files = {info.filename: info for info in archive.infolist() if not info.is_dir()}
        if set(files) != set(expected):
            errors.append(f"ZIP files differ from the expected set: {sorted(set(files) ^ set(expected))}")
        for name, info in files.items():
            if (info.external_attr >> 16) & 0o170000 == 0o120000:
                errors.append(f"{name}: symbolic link")
            if name in expected and archive.read(name) != expected[name].read_bytes():
                errors.append(f"{name}: differs from the repository file")
    print("sha256", hashlib.sha256(Path(zip_path).read_bytes()).hexdigest())
    return errors


def main(argv):
    if argv[:1] == ["release"] and len(argv) == 2:
        groups = {"release ZIP": check_release(argv[1])}
    elif not argv:
        groups = {"rules and skill": check_rules(), "files": check_content(), "workflows": check_workflows()}
    else:
        print(__doc__)
        return 2
    failed = False
    for name, errors in groups.items():
        print(("FAIL " if errors else "OK   ") + name)
        for error in errors:
            print("     -", error)
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
