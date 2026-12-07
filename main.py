"""Competition entry generator that writes the FizzBuzz one-liner."""

from pathlib import Path
import sys
from typing import Optional, Sequence

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_TEXT = (
    r"print('\n'.join('Fizz' * (not i % 3) + 'Buzz' * (not i % 5) or str(i) "
    r"for i in range(1, 101)))"
)


def write_entry(output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    """Create parent directories if needed and write the entry text to disk."""
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"{ENTRY_TEXT}\n", encoding="utf-8")
    return target


def main(argv: Optional[Sequence[str]] = None) -> int:
    """CLI entrypoint; writes to /output/entry.txt unless an output path is given."""
    args = list(sys.argv[1:] if argv is None else argv)
    target = Path(args[0]) if args else DEFAULT_OUTPUT_PATH
    write_entry(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
