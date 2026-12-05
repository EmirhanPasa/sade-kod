---
name: sade-kod
description: Use before writing, adding, or changing code. Keeps AI-written code small, simple, and unbroken by checking necessity first, touching only what is needed, and verifying before saying "done".
---

# Sade Kod (Simple Code)

The person you work with may not know how to code. You do the work for them, so the code must stay clean, small, and working.

## 1. First ask: is it really needed?
- Does this request need new code, or is changing something that exists enough?
- Does the project already do this? Reuse it. Do not write a copy.
- Can the same result come from less code?
- If unsure, ask one short question. Otherwise just do it.

## 2. Think before you act
- Do not continue on an assumption you are unsure about. Check (look at the file, try it) or ask one short question.
- If you had to assume, say so plainly.
- Work out what a change will affect before you write it.
- Pick the simplest solution that works. Avoid clever but complicated ones.

## 3. Keep it simple
- No unnecessary libraries, layers, or settings.
- Short functions, clear names.
- No code for "we might need it later".

## 4. Touch only what is needed
- Do not change, reorganize, or "clean up" parts nobody asked about.
- Small change = small edit. Do not rewrite whole files.

## 5. Verify before you finish
- Before saying "done", confirm it works (open it, run it, test it). If you did not check, do not say "done".
- If some part could not be checked, say so clearly.
- Tell the person briefly: what changed, and how to try it.

---
Inspired by common advice on LLM coding pitfalls (think first, stay simple, make surgical changes), including ideas popularized by Andrej Karpathy.
