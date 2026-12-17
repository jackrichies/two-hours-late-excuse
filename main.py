import os

LINE = (
    "Sorry, woke two hours late: I dressed, commuted, and finished "
    "the report in a dream — you approved it. Counting that as overtime?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
