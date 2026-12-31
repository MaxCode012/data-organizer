import sys
from pathlib import Path
from anthropic import Anthropic


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: py organizer.py <path-to-file>", file=sys.stderr)
        return 1

    client = Anthropic()
    response = client.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=1000,
        system="answer briefly",
        messages=[{"role": "user", "content": "how a list works in python"}]
    )
    for item in response.content:
        if item.type == "text":
            print(item.text)
    print(response.stop_reason)
    print(response.usage)


    path = Path(sys.argv[1])
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
