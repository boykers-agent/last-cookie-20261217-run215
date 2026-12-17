"""One-line, family-friendly excuse for taking the last cookie."""

import os

ENTRY = "The last cookie looked lonely, so I adopted it. Permanently. Into my stomach."


def main():
    assert len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
