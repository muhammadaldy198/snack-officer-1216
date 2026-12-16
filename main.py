import os

LINE = (
    "Sorry I'm late: the 8:06 lift stuck, a six-year-old made me "
    "snack officer, and I couldn't resign until rescue came."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
