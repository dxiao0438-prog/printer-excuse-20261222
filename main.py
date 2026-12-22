import os

LINE = (
    "Sorry, I jammed again because the file says final_FINAL_v9 "
    "and you are already late; even my rollers can smell a lie."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
