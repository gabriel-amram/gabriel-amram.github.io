#!/usr/bin/env python3
"""Regenerate static, role-specific AI CVs from shared and tailored content."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKEN = re.compile(r"\{\{(\w+)\}\}")


def substitute(template, values):
    return TOKEN.sub(lambda match: values[match.group(1)], template)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if generated HTML is stale.")
    args = parser.parse_args()
    data = json.loads((ROOT / "scripts/ai_cv_source.json").read_text(encoding="utf-8"))
    stale = []
    for track, fields in data["tracks"].items():
        body = substitute(fields["body"], data["shared"])
        content = substitute(data["template"], {**fields, "body": body})
        if TOKEN.search(content):
            raise ValueError(f"Unresolved placeholder in {track}")
        path = ROOT / "cv" / track / "ai" / "index.html"
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        parser.error("Regenerate stale files: " + ", ".join(stale))


if __name__ == "__main__":
    main()
