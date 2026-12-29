#!/usr/bin/env python3
"""Checks the team files: required fields, length limits, manager's table, secrets."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "plugins" / "pulp-team"
MODELS = {"haiku", "sonnet", "opus", "fable", "inherit"}
errors, rows, standing = [], [], 0


def front(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        errors.append(f"{path.name}: no settings block at the top")
        return {}, text
    fields = dict(l.split(":", 1) for l in m[1].splitlines() if ":" in l)
    return {k.strip(): v.strip() for k, v in fields.items()}, m[2]


manager = (ROOT / "skills/manager/SKILL.md").read_text(encoding="utf-8")

for f in sorted((ROOT / "agents").glob("*.md")):
    meta, body = front(f)
    words, desc = len(body.split()), meta.get("description", "")
    if meta.get("name") != f.stem:
        errors.append(f"{f.name}: name must be '{f.stem}'")
    if not desc:
        errors.append(f"{f.name}: description missing")
    if len(desc.split()) > 45:
        errors.append(f"{f.name}: description is over 45 words")
    if words > 600:
        errors.append(f"{f.name}: {words} words, limit 600")
    if meta.get("model") not in MODELS:
        errors.append(f"{f.name}: model '{meta.get('model')}' not recognised")
    if f"`{f.stem}`" not in manager:
        errors.append(f"{f.name}: not in the manager's table")
    standing += len(desc)
    rows.append((f.stem, meta.get("model", "?"), meta.get("effort", "default"), words))

cards = {f.name for f in (ROOT / "clients").glob("*.md")}
listed = set(re.findall(r"^\| `([\w-]+\.md)`", manager, re.M))
errors += [f"{c}: card not in the manager's table" for c in sorted(cards - listed)]
errors += [f"{c}: in the manager's table but the file is missing" for c in sorted(listed - cards)]
for c in sorted(cards):
    n = len((ROOT / "clients" / c).read_text(encoding="utf-8").split())
    if n > 450:
        errors.append(f"{c}: {n} words, limit 450")

for s in (ROOT / "skills").glob("*/SKILL.md"):
    standing += len(front(s)[0].get("description", ""))

SECRET = re.compile(r"AIza[\w-]{30,}|sk-[\w-]{20,}|gh[pousr]_\w{30,}|shpat_\w+|-----BEGI[N]")
for f in ROOT.parent.parent.rglob("*"):
    if f.is_file() and ".git" not in f.relative_to(ROOT.parent.parent).parts[:1]:
        if SECRET.search(f.read_text(encoding="utf-8", errors="ignore")):
            errors.append(f"{f.name}: looks like it contains a key or token")

print(f"{'agent':22}{'model':9}{'effort':9}words")
for r in rows:
    print(f"{r[0]:22}{r[1]:9}{r[2]:9}{r[3]}")
print(f"\nclient cards: {len(cards)}")
print(f"always loaded (descriptions): roughly {standing // 4} tokens")
if errors:
    print("\nFix these:\n- " + "\n- ".join(errors))
    sys.exit(1)
print("\nAll good.")
