"""
make.fun entry: penguin-ice

Writes the one-line entry to /output/entry.txt.
"""

import os

# Chosen because it turns the hardest sale into a climate-pitch punchline.
ENTRY = "Sir, this isn't ice—it's a portable, penguin-sized iceberg with a lifetime warranty, and your current home is melting."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
