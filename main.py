#!/usr/bin/env python3
"""Write the entry: the single best upgrade for a packet of instant noodles.

The program writes one vivid sentence to /output/entry.txt — one real,
kitchen-plausible upgrade (a parmesan rind simmered in the broth) that
turns the packet bowl restaurant-grade. Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "Simmer a parmesan rind in the broth until it melts to silk, and the "
    "packet soup turns into something a trattoria would ladle with pride."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write via a temp file and replace, so entry.txt always lands with
    # mode 0644 no matter the caller's umask.
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(tmp, 0o644)
    os.replace(tmp, out)
    print(f"wrote {out} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
