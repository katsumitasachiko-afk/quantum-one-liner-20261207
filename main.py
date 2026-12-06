"""Write the fixed Quantum One-Liner Sprint entry."""

import os
from pathlib import Path

ENTRY = "Quantum computer: I generated a certified random number; my supervisor has asked me to justify my choice."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_bytes(ENTRY.encode("utf-8"))
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
