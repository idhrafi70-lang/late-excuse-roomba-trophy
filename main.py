import os

LINE = (
    "Sorry I'm 23 minutes late: my Roomba ate my left shoe, then spent "
    "20 minutes parading it around the kitchen like it had won a trophy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
