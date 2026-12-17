"""Entry for make.fun bounty: The Funniest Three-Word Production Outage Alert.

Writes one three-word production outage alert with a brief parenthetical
reason, within 140 characters, to entry.txt in the output directory.
"""

import os
from pathlib import Path

ALERT = "Cache Ate Prod "
REASON = "(it was hungry, and nobody fed it a TTL)"

ENTRY_TEXT = ALERT + REASON


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
