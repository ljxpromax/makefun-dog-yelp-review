import os

PARTS = [
    "★★★★☆ Great human, terrible restaurant: ",
    "dinner is always the same brown biscuits, ",
    "the waiter eats steak in front of me, ",
    "but the belly rubs keep me coming back.",
]


def main():
    line = "".join(PARTS)
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
