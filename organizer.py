import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: py organizer.py <path-to-file>", file=sys.stderr)
        return 1

    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
