#!/usr/bin/env python3
"""Checks every skill: frontmatter present, name matches folder, description length, scripts compile."""
import json, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
bad = []
for d in sorted((root / "skills").iterdir()):
    if not d.is_dir(): continue
    f = d / "SKILL.md"
    if not f.exists(): bad.append(f"{d.name}: no SKILL.md"); continue
    m = re.match(r"^---\n(.*?)\n---\n", f.read_text(), re.S)
    if not m: bad.append(f"{d.name}: no frontmatter"); continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r'^description:\s*"?(.+?)"?$', fm, re.M)
    if not name or name.group(1).strip() != d.name: bad.append(f"{d.name}: name must equal folder name")
    if not desc: bad.append(f"{d.name}: no description")
    elif len(desc.group(1)) > 1024: bad.append(f"{d.name}: description over 1024 chars")
    for py in d.rglob("*.py"):
        try: compile(py.read_text(), str(py), "exec")
        except SyntaxError as e: bad.append(f"{py}: {e}")
for j in list(root.glob(".*-plugin/*.json")) + list(root.glob(".agents/plugins/*.json")):
    try: json.loads(j.read_text())
    except Exception as e: bad.append(f"{j}: {e}")
n = len([d for d in (root / 'skills').iterdir() if d.is_dir()])
print("\n".join(bad) if bad else f"OK: {n} skills")
sys.exit(1 if bad else 0)
