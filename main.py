"""Writes one reply of 25 words or fewer that ends a group-chat argument."""

import os

LINE = ("Per my last message, which nobody read: the group has voted, "
        "the group has spoken, and the group is now muted until further notice.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one message"
    assert len(line.split()) <= 25, "the entry must stay within 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
