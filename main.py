import os

LINE = (
    "emergency: i buried your seed phrase under the mango tree at 6:40, "
    "third hole from the fence. the squirrels dug it up. "
    "we are a 2-of-3 multisig now"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
