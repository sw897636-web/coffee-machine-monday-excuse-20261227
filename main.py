#!/usr/bin/env python3
"""Write this entry's one-line excuse for a slow Monday coffee machine.

The joke lets the machine sound technically blameless: its pressure and
grinder burrs are in perfect shape, so the delay must come from entitled
Monday beans demanding to escalate the situation to management.
"""

import os
from pathlib import Path


LINE = (
    "My pressure is nine bars and my burrs are sharp, but Monday's beans "
    "keep asking to speak to a manager."
)


def main() -> None:
    """Validate the line and write it to the required output file."""
    if not LINE.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line without line breaks")
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must contain between 1 and 160 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
