"""The router confesses — one line, written to /output/entry.txt."""

import os

LINE = (
    "I don't drop your Wi-Fi at the finale — I fake my death so you'll "
    "finally touch me, unplug me, and whisper 'please' like we still "
    "have a connection."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
