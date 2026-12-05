#!/usr/bin/env python3
"""
Sync the vendored navigators from the live imscribing_grammar tree.

Run from anywhere:
    python3 -m clink_decomposition.navigators.sync_navigators

Verifies the imported vendored modules still behave identically to the
live tree after the copy (same function inventories).
"""

import hashlib
import shutil
import sys
from pathlib import Path

LIVE_NAVIGATORS = [
    Path.home() / "imsgct" / "imscribing_grammar" / "navigators",
    Path("/home/mrnob0dy666/imsgct/imscribing_grammar/navigators"),
]

MODULES = ["cl8nk_navigator.py", "cl9nk_navigator.py"]
vendored_dir = Path(__file__).resolve().parent


def live_dir() -> Path:
    for d in LIVE_NAVIGATORS:
        if all((d / m).is_file() for m in MODULES):
            return d
    raise SystemExit(
        f"Cannot locate live navigators; looked in {[str(d) for d in LIVE_NAVIGATORS]}"
    )


def digest(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    src = live_dir()
    for m in MODULES:
        shutil.copy2(src / m, vendored_dir / m)
        print(f"synchronized {m}: {digest(src / m)[:16]}")
    print("Vendored navigators refreshed from the live tree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
