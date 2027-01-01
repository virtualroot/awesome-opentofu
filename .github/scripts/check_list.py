#!/usr/bin/env python3
"""Check the formatting of list entries in README.md.

Fails (exit 1) with file:line messages when:
  * entries in a section are not in case-insensitive A-Z order by link text
    (sections whose order is deliberate are skipped, see UNSORTED_SECTIONS);
  * the same URL is listed as an entry more than once;
  * an entry's description does not end with a period.

Usage: check_list.py [README.md]
"""

import re
import sys
from urllib.parse import urlsplit, urlunsplit

# Sections whose order is deliberate (curated, by version or by date).
UNSORTED_SECTIONS = {"Contents", "Official", "Features", "Media", "Podcasts"}

HEADING = re.compile(r"^(#{2,6})\s+(.+?)\s*(<!--.*-->)?\s*$")
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)(?P<rest>.*)$")
# Trailing markers (e.g. emoji such as 💲) allowed after the final period.
TRAILING_MARKERS = re.compile(r"[\s☀-➿\U0001f000-\U0001faff️]+$")
# Markers (e.g. the 💲 commercial marker) allowed between the link and " - ".
LEADING_MARKERS = re.compile(r"^[ ☀-➿\U0001f000-\U0001faff️]+(?= - )")


def normalize_url(url):
    parts = urlsplit(url.strip())
    netloc = parts.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    path = parts.path.rstrip("/")
    if netloc == "github.com":
        path = path.lower()
    return urlunsplit((parts.scheme.lower(), netloc, path, parts.query, parts.fragment))


def check(path):
    errors = []
    section = None
    prev = None  # (sort key, name) of the previous entry in the current section
    seen = {}  # normalized url -> first line number

    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    for lineno, line in enumerate(lines, start=1):
        heading = HEADING.match(line)
        if heading:
            section = heading.group(2).strip()
            prev = None
            continue

        entry = ENTRY.match(line)
        if not entry:
            # A non-entry line (other than blank) ends the current run of entries.
            if line.strip():
                prev = None
            continue

        name, url, rest = entry.group("name"), entry.group("url"), entry.group("rest")
        if url.startswith("#"):
            continue  # table of contents
        where = f"{path}:{lineno}"

        if section not in UNSORTED_SECTIONS:
            key = name.casefold()
            if prev is not None and key < prev[0]:
                errors.append(
                    f"{where}: '{name}' is out of order in section '{section}' "
                    f"(it should come before '{prev[1]}')"
                )
            prev = (key, name)

        norm = normalize_url(url)
        if norm in seen:
            errors.append(f"{where}: duplicate URL {url} (first listed on line {seen[norm]})")
        else:
            seen[norm] = lineno

        rest = LEADING_MARKERS.sub("", rest)
        if rest.startswith(" - "):
            description = TRAILING_MARKERS.sub("", rest[3:])
            if not description.endswith("."):
                errors.append(f"{where}: description of '{name}' should end with a period")

    return errors


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "README.md"
    errors = check(path)
    for error in errors:
        print(error)
    if errors:
        print(f"\n{len(errors)} problem(s) found in {path}.")
        return 1
    print(f"{path}: all list entries are sorted, unique and end with a period.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
