#!/usr/bin/env python3
"""Validate the skills marketplace. Standard library only.

Checks:
  - marketplace.json and every plugin.json parse and have required fields
  - every plugin source path in marketplace.json exists
  - every skills/<dir>/SKILL.md has frontmatter with name + description
  - frontmatter name matches the folder name (kebab-case)
  - description is non-empty and within a sane length
Exit code 1 if anything fails.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []

def err(msg):
    errors.append(msg)
    print(f"ERROR: {msg}")

def load_json(path):
    try:
        return json.loads(path.read_text())
    except Exception as e:
        err(f"{path.relative_to(ROOT)}: invalid JSON ({e})")
        return None

def frontmatter(path):
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm

mp_path = ROOT / ".claude-plugin" / "marketplace.json"
mp = load_json(mp_path) if mp_path.exists() else (err("missing .claude-plugin/marketplace.json") or None)

if mp:
    for key in ("name", "owner", "plugins"):
        if key not in mp:
            err(f"marketplace.json: missing required field '{key}'")
    for p in mp.get("plugins", []):
        pname, src = p.get("name"), p.get("source")
        if not pname or not src:
            err(f"marketplace.json: plugin entry needs name and source: {p}")
            continue
        if isinstance(src, str):
            pdir = (ROOT / src).resolve()
            if not pdir.is_dir():
                err(f"plugin '{pname}': source path '{src}' does not exist")
                continue
            pj = pdir / ".claude-plugin" / "plugin.json"
            if not pj.exists():
                err(f"plugin '{pname}': missing .claude-plugin/plugin.json")
            else:
                data = load_json(pj)
                if data and data.get("name") != pname:
                    err(f"plugin '{pname}': plugin.json name is '{data.get('name')}'")
            skills_dir = pdir / "skills"
            if not skills_dir.is_dir():
                err(f"plugin '{pname}': no skills/ directory")
                continue
            for sd in sorted(d for d in skills_dir.iterdir() if d.is_dir()):
                sm = sd / "SKILL.md"
                rel = sm.relative_to(ROOT)
                if not sm.exists():
                    err(f"{sd.relative_to(ROOT)}: missing SKILL.md")
                    continue
                fm = frontmatter(sm)
                name, desc = fm.get("name", ""), fm.get("description", "")
                if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name or ""):
                    err(f"{rel}: name '{name}' must be lowercase kebab-case")
                if name != sd.name:
                    err(f"{rel}: name '{name}' must match folder '{sd.name}'")
                if not desc:
                    err(f"{rel}: description is empty")
                elif len(desc) > 1024:
                    err(f"{rel}: description is {len(desc)} chars (max 1024)")
                print(f"checked {rel}")

if errors:
    print(f"\n{len(errors)} problem(s) found")
    sys.exit(1)
print("\nAll checks passed")
