#!/usr/bin/env python3
"""Check changelog/gblite.json, the data behind the homepage "Novidades" card,
the version labels and the changelog dialog.

The file is a JSON array of General Bots Lite versions, newest first:

  {"version": "X.Y.Z", "date": "YYYY-MM-DD", "title": T, "summary": T,
   "headline": T, "intro": T, "sections": [{"title": T, "counted": false
   (optional: hides the item count), "groups": [{"title": T (optional),
   "items": [{"b": T (optional lead-in, shown in bold), "t": T}]}]}]}

T is an object with a non-empty string for each of the ten site languages.
The entries come from release-notes/gblite/<X.Y.Z>.json in
generalbots/generalbots (scripts/gblite_changelog.py there applies the same
rules), so a version is written once and shown here in every language.

Usage: validate_changelog.py [changelog/gblite.json]
Standard library only. Exit code 0 when the file is valid.
"""

from __future__ import annotations

import datetime
import json
import re
import sys

LANGS = ["pt", "en", "es", "fr", "de", "ja", "zh-cn", "it", "ko", "ru"]
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
TEXT_KEYS = ("title", "summary", "headline", "intro")


def _text(value, where, errors):
    if not isinstance(value, dict):
        errors.append(f"{where}: expected an object with the ten languages")
        return
    for lang in LANGS:
        text = value.get(lang)
        if not isinstance(text, str) or not text.strip():
            errors.append(f"{where}.{lang}: missing or empty")
    extra = sorted(set(value) - set(LANGS))
    if extra:
        errors.append(f"{where}: unknown languages {', '.join(extra)}")


def _keys(obj, required, optional, where, errors):
    if not isinstance(obj, dict):
        errors.append(f"{where}: expected an object")
        return False
    for key in sorted(required - set(obj)):
        errors.append(f"{where}: missing '{key}'")
    for key in sorted(set(obj) - required - optional):
        errors.append(f"{where}: unknown key '{key}'")
    return True


def _list(value, where, errors):
    if not isinstance(value, list) or not value:
        errors.append(f"{where}: expected a non-empty list")
        return []
    return value


def check_entry(entry, where):
    errors: list[str] = []
    if not _keys(entry, {"version", "date", "sections", *TEXT_KEYS}, set(), where, errors):
        return errors
    version = entry.get("version")
    if not isinstance(version, str) or not SEMVER.match(version):
        errors.append(f"{where}.version: '{version}' is not X.Y.Z")
    date = entry.get("date")
    if not isinstance(date, str) or not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
        errors.append(f"{where}.date: '{date}' is not YYYY-MM-DD")
    else:
        try:
            datetime.date.fromisoformat(date)
        except ValueError:
            errors.append(f"{where}.date: '{date}' is not a real date")
    for key in TEXT_KEYS:
        if key in entry:
            _text(entry[key], f"{where}.{key}", errors)
    for si, sec in enumerate(_list(entry.get("sections"), f"{where}.sections", errors)):
        sw = f"{where}.sections[{si}]"
        if not _keys(sec, {"title", "groups"}, {"counted"}, sw, errors):
            continue
        _text(sec.get("title"), f"{sw}.title", errors)
        if "counted" in sec and not isinstance(sec["counted"], bool):
            errors.append(f"{sw}.counted: must be true or false")
        for gi, group in enumerate(_list(sec.get("groups"), f"{sw}.groups", errors)):
            gw = f"{sw}.groups[{gi}]"
            if not _keys(group, {"items"}, {"title"}, gw, errors):
                continue
            if "title" in group:
                _text(group["title"], f"{gw}.title", errors)
            for ii, item in enumerate(_list(group.get("items"), f"{gw}.items", errors)):
                iw = f"{gw}.items[{ii}]"
                if not _keys(item, {"t"}, {"b"}, iw, errors):
                    continue
                _text(item.get("t"), f"{iw}.t", errors)
                if "b" in item:
                    _text(item["b"], f"{iw}.b", errors)
    return errors


def check_changelog(data):
    if not isinstance(data, list) or not data:
        return ["expected a non-empty JSON array of versions, newest first"]
    errors: list[str] = []
    versions = []
    for index, entry in enumerate(data):
        where = f"[{index}]"
        if isinstance(entry, dict) and isinstance(entry.get("version"), str):
            where = f"[{index}] {entry['version']}"
        errors += check_entry(entry, where)
        if isinstance(entry, dict) and isinstance(entry.get("version"), str) and SEMVER.match(entry["version"]):
            versions.append(tuple(int(part) for part in entry["version"].split(".")))
    if len(set(versions)) != len(versions):
        errors.append("the same version appears more than once")
    if versions != sorted(versions, reverse=True):
        errors.append("versions are not in order, newest first")
    return errors


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    args = sys.argv[1:] if argv is None else argv
    path = args[0] if args else "changelog/gblite.json"
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        print(f"{path}: cannot read it as JSON: {error}")
        return 1
    errors = check_changelog(data)
    if errors:
        print(f"{path}: {len(errors)} problem(s)")
        for error in errors:
            print("  - " + error)
        return 1
    items = sum(len(g["items"]) for e in data for s in e["sections"] for g in s["groups"])
    print(f"{path}: OK, {len(data)} version(s), newest {data[0]['version']} ({data[0]['date']}), {items} item(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
