"""Router confession booth: one excuse, delivered at the exact moment
the progress bar stops believing in us.
"""

import os
from pathlib import Path

# The router speaks in first person. It got to 99 percent, saw the
# finish line, and had a small existential episode about endings.
ROUTER_EXCUSE = (
    "I stopped at 99% because finishing means you close the tab, "
    "and nobody has ever stayed just to watch me blink."
)

OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"


def emit_excuse() -> str:
    """Write the excuse to the entry file and return it for printing."""
    # Contest guardrails: exactly one line, at most 180 characters.
    assert "\n" not in ROUTER_EXCUSE, "excuse must stay on a single line"
    assert len(ROUTER_EXCUSE) <= 180, "excuse exceeds the 180-character limit"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(ROUTER_EXCUSE, encoding="utf-8")
    return ROUTER_EXCUSE


def main() -> None:
    print(emit_excuse())


if __name__ == "__main__":
    main()
