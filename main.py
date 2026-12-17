"""Entry for make.fun bounty: The Funniest Three-Word Production Outage Alert.

Writes one three-word production outage alert with a brief parenthetical
reason, within 140 characters, to entry.txt in the output directory.
"""

import os
from pathlib import Path

THREE_WORD_ALERT = "Cache Ate Prod "
PARENTHETICAL_REASON = "(it was hungry, and nobody fed it a TTL)"

PARTS = (THREE_WORD_ALERT, PARENTHETICAL_REASON)


def build_entry_text() -> str:
    """Assemble the outage alert from headline and reason."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
