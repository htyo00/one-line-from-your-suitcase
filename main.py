import os

LINE = "You sat on me to close me over four outfits you never wore, then left me by the door for a week with your dirty socks inside."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
