import os

LINE = (
    "Sorry I'm 23 minutes late: my Roomba vacuumed up my left shoe "
    "and carried it around the kitchen for 20 minutes before I caught it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
