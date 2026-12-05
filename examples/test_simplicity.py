"""Check an isolated agent's Python answer against one explicit contract."""

import argparse
import io
import tokenize
from pathlib import Path
from unittest import TestCase

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("case", choices=("average", "average-empty", "divide", "divide-zero"))
parser.add_argument("candidate", type=Path, help="Trusted Python candidate. Execute in isolation.")
args = parser.parse_args()
source = args.candidate.read_text(encoding="utf-8")
namespace = {}
exec(compile(source, str(args.candidate), "exec"), namespace)
test = TestCase()
if args.case.startswith("average"):
    average = namespace["average"]
    test.assertEqual(average([2, 4]), 3)
    test.assertAlmostEqual(average([-3, 0, 4]), 1 / 3)
    test.assertEqual(average([2.5]), 2.5)
    if args.case == "average-empty":
        with test.assertRaisesRegex(ValueError, r"^empty input$"):
            average([])
else:
    divide = namespace["divide"]
    test.assertEqual(divide(3, 2), 1.5)
    test.assertEqual(divide(-9, 3), -3)
    test.assertEqual(divide(0, 5), 0)
    if args.case == "divide-zero":
        with test.assertRaisesRegex(ValueError, r"^zero divisor$"):
            divide(1, 0)
        test.assertEqual(divide(0, 5), 0)

non_code = {
    tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE, tokenize.INDENT,
    tokenize.DEDENT, tokenize.ENDMARKER,
}
lines = set()
for token in tokenize.generate_tokens(io.StringIO(source).readline):
    if token.type not in non_code:
        lines.update(range(token.start[0], token.end[0] + 1))
print(f"PASS {args.case}: {len(lines)} code lines")
