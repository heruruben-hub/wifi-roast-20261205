#!/usr/bin/env python3
"""Write one brutal Wi-Fi roast line (<=180 chars) to /output/entry.txt."""
import os

LINE = (
    "My Wi-Fi flashes full bars — five bars of confidence, zero of internet — "
    "dies on every call, and only works in one corner, like a toxic ex ghosting me from my own flat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars, must be 1-180"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
