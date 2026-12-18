"""Update only the UTC timestamp inside the profile footer."""

import re
from datetime import datetime, timezone
from pathlib import Path

START = b"<!--STATS-START-->"
END = b"<!--STATS-END-->"
STAMP = re.compile(rb"Last Updated: [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2} UTC")


def update_readme():
    path = Path("README.md")
    # Byte slices preserve the original line endings and all unrelated content.
    content = path.read_bytes()
    if content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("Expected exactly one pair of STATS markers")

    start = content.index(START) + len(START)
    end = content.index(END)
    matches = list(STAMP.finditer(content, start, end))
    if len(matches) != 1:
        raise ValueError("Expected one Last Updated timestamp between STATS markers")

    stamp = datetime.now(timezone.utc).strftime("Last Updated: %Y-%m-%d %H:%M:%S UTC")
    match = matches[0]
    updated = content[:match.start()] + stamp.encode("ascii") + content[match.end():]
    if updated != content:
        path.write_bytes(updated)
    print(stamp)


if __name__ == "__main__":
    update_readme()
