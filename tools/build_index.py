#!/usr/bin/env python3
"""Check the templates and build <browser>/index.json from <browser>/templates/*.json.

  python3 tools/build_index.py          rebuild every index.json
  python3 tools/build_index.py --check  fail if a template is invalid or an index is out of date

Uses only the Python standard library.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BROWSERS = {
    # folder: values allowed in a template's "browsers" list
    "chromium": {"chromium", "chrome"},
    "edge": {"edge"},
    "firefox": {"firefox"},
}
FIELDS = {"id", "name", "description", "tags", "author", "browsers", "minVersion", "review", "policies", "recommended", "notes"}
ID = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME = re.compile(r"^[A-Za-z0-9_.-]+$")


def check(path, folder):
    errors = []
    try:
        t = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return None, [f"not valid JSON: {e}"]
    if not isinstance(t, dict):
        return None, ["must be a JSON object"]
    for k in sorted(set(t) - FIELDS):
        errors.append(f"unknown field {k!r}")
    if t.get("id") != path.stem:
        errors.append(f"id must match the file name ({path.stem!r})")
    if not isinstance(t.get("id"), str) or not ID.match(t.get("id", "")):
        errors.append("id: lower-case letters, digits and dashes only")
    for k in ("name", "description"):
        if not isinstance(t.get(k), str) or not t[k].strip():
            errors.append(f"{k} is required text")
    if len(t.get("name", "")) > 80:
        errors.append("name: at most 80 characters")
    for k in ("tags", "review", "browsers"):
        if k in t and not (isinstance(t[k], list) and all(isinstance(x, str) for x in t[k])):
            errors.append(f"{k} must be a list of strings")
    if "browsers" in t and isinstance(t["browsers"], list):
        bad = set(t["browsers"]) - BROWSERS[folder]
        if bad or not t["browsers"]:
            errors.append(f"browsers: use {sorted(BROWSERS[folder])}")
    if "minVersion" in t and not (isinstance(t["minVersion"], int) and t["minVersion"] > 0):
        errors.append("minVersion must be a positive whole number")
    for k in ("author", "notes"):
        if k in t and not isinstance(t[k], str):
            errors.append(f"{k} must be text")
    names = set()
    for k in ("policies", "recommended"):
        if k not in t:
            continue
        if not isinstance(t[k], dict):
            errors.append(f"{k} must be a JSON object of policy names and values")
            continue
        for n in t[k]:
            if not NAME.match(n):
                errors.append(f"{k}: {n!r} is not a policy name")
            if n in names:
                errors.append(f"{n} is in both policies and recommended")
            names.add(n)
    if not names:
        errors.append("set at least one policy in policies or recommended")
    for n in t.get("review", []) if isinstance(t.get("review"), list) else []:
        if n not in names:
            errors.append(f"review: {n} is not set in this template")
    return t, errors


def build(folder):
    found, problems = [], []
    for path in sorted((ROOT / folder / "templates").glob("*.json")):
        t, errors = check(path, folder)
        problems += [f"{folder}/templates/{path.name}: {e}" for e in errors]
        if t is not None and not errors:
            found.append(t)
    found.sort(key=lambda t: t["name"].lower())
    index = {"schema": 1, "browser": folder, "templates": found}
    return json.dumps(index, indent=2, ensure_ascii=False) + "\n", problems


def main():
    check_only = "--check" in sys.argv[1:]
    failed = False
    for folder in BROWSERS:
        text, problems = build(folder)
        for p in problems:
            print("error:", p)
        failed |= bool(problems)
        out = ROOT / folder / "index.json"
        current = out.read_text(encoding="utf-8") if out.exists() else ""
        if check_only:
            if current != text:
                print(f"error: {folder}/index.json is out of date; run python3 tools/build_index.py")
                failed = True
        elif not problems and current != text:
            out.write_text(text, encoding="utf-8")
            print(f"wrote {folder}/index.json")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
