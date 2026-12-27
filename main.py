import os


def main():
    line = (
        "Sorry, I read it with groceries in my teeth, answered in my "
        "head, and my brain filed it as sent."
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
