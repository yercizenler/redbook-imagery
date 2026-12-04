"""Check docs/events.md: table shape, dates, HOT sources, hashtags, duplicates.

Run: python tests/check_events.py   (exit 1 on any problem)
"""
import re
import sys
from datetime import datetime
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "docs" / "events.md"
HOT_SOURCES = ("https://wiki.openstreetmap.org/wiki/", "https://tasks.hotosm.org/projects/", "https://www.hotosm.org/")
DATE = "%d %b %Y"


def table(text, heading):
    """Rows (lists of cells) of the first table under '## heading'."""
    m = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return None
    lines = [l for l in m.group(1).splitlines() if l.startswith("|")]
    return [[c.strip() for c in l.strip("|").split("|")] for l in lines[2:]]  # skip header + separator


def link(cell):
    m = re.search(r"\]\((https?://[^)\s]+)\)", cell)
    return m.group(1) if m else None


def check(text):
    errors = []
    ongoing, closed = table(text, "Ongoing HOT activations"), table(text, "Recently closed")
    if ongoing is None or closed is None:
        return ["missing 'Ongoing HOT activations' or 'Recently closed' section"]
    if not re.search(r"^_Last checked: \d{1,2} \w+ \d{4}\.", text, re.M):
        errors.append("missing or malformed '_Last checked: D Month YYYY._' line")

    seen_names, seen_tags = set(), set()
    for section, rows, width in (("Ongoing", ongoing, 5), ("Closed", closed, 4)):
        for row in rows:
            where = f"{section} row '{row[0]}'"
            if len(row) != width:
                errors.append(f"{where}: expected {width} columns, got {len(row)}")
                continue
            name, when, source, tag = row[:4]
            if section == "Ongoing":
                try:
                    if datetime.strptime(when, DATE) > datetime.now():
                        errors.append(f"{where}: start date is in the future")
                except ValueError:
                    errors.append(f"{where}: date '{when}' is not 'DD Mon YYYY'")
            elif not re.fullmatch(r"\d{1,2} \w{3}( \d{4})? – \d{1,2} \w{3} \d{4}", when):
                errors.append(f"{where}: dates '{when}' are not 'DD Mon – DD Mon YYYY'")
            url = link(source)
            if not url or not url.startswith(HOT_SOURCES):
                errors.append(f"{where}: HOT activation link must point to the OSM Wiki, Tasking Manager or hotosm.org")
            if not re.fullmatch(r"`#[\w-]+`", tag):
                errors.append(f"{where}: hashtag '{tag}' must look like `#tag`")
            for key, seen in ((name.lower(), seen_names), (tag.lower(), seen_tags)):
                if key in seen:
                    errors.append(f"{where}: duplicate '{key}'")
                seen.add(key)
    if len(closed) > 6:
        errors.append(f"Recently closed has {len(closed)} rows; keep about 5")
    return errors


def self_test():
    good = (
        "_Last checked: 5 December 2026._\n## Ongoing HOT activations\n| a | b | c | d | e |\n|---|---|---|---|---|\n"
        "| X quake | 11 Aug 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/X) | `#x_eq` | See the wiki page |\n"
        "## Recently closed\n| a | b | c | d |\n|---|---|---|---|\n"
        "| Y flood | 1 Jan – 2 Feb 2026 | [Wiki](https://wiki.openstreetmap.org/wiki/Y) | `#y` |\n"
    )
    assert check(good) == [], check(good)
    bad = good.replace("https://wiki.openstreetmap.org/wiki/X", "https://example.com").replace("`#y`", "`#x_eq`")
    errs = check(bad)
    assert any("HOT activation link" in e for e in errs) and any("duplicate" in e for e in errs), errs


if __name__ == "__main__":
    self_test()
    problems = check(PAGE.read_text(encoding="utf-8"))
    for p in problems:
        print(f"events.md: {p}")
    print("events.md OK" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
