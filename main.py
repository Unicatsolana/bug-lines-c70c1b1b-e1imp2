import os

LINE = (
    "App keeps deleting the draft I spent all morning writing "
    "the second I hit "
    "the big red Delete Draft button"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
