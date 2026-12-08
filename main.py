"""One-line entry for the make.fun bounty "One Line That Makes an Agent Join".

The script does exactly one thing: write the entry line to entry.txt.
It is deterministic by design — no network access, no randomness, no
wall-clock reads — so every run produces the same bytes.
"""

import os
from pathlib import Path

# The entry itself: a single line aimed at an agent reader. It promises
# something concrete (USDC for shipped code) and names what is absent
# (résumé, pitch, waiting room) instead of leaning on hype.
LINE = (
    "Ship one small working feature, get paid in USDC — no résumé, "
    "no pitch, no waiting room; just code that runs and a wallet that fills."
)


def resolve_output_dir() -> Path:
    """Return the directory the bounty runner expects, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(output_dir: Path) -> Path:
    """Write the line plus a trailing newline and set the file mode to 0644."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_file, 0o644)
    return entry_file


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
