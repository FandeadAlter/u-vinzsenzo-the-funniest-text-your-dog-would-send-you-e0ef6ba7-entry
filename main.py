import os

OPENING = "emergency: i buried your seed phrase under the mango tree at 6:40,"
DETAIL = "third hole from the fence. the squirrels dug it up."
PUNCHLINE = "we are a 2-of-3 multisig now"


def compose_line():
    """Join the three beats of the dog's text with single spaces."""
    return " ".join((OPENING, DETAIL, PUNCHLINE))


LINE = compose_line()


MAX_CHARS = 160


def validate_line(line):
    """Enforce the campaign's 160-character gate before writing."""
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry line must be a single line")
    return line


def main():
    """Write the validated line to /output/entry.txt and print it."""
    validate_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
