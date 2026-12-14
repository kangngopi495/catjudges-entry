import os

LINE = (
    "You pretend the red dot isn't you; I pretend I don't know. "
    "Only one of us is being dignified about this."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
