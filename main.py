"""One-line printer excuse entry: writes the sentence to /output/entry.txt."""

SENTENCE = (
    "Sorry, I jammed again because the file says final_FINAL_v9 "
    "and you are already late; even my rollers can smell a lie."
)


def write_sentence(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


def main():
    try:
        write_sentence("/output/entry.txt")
    except OSError:
        write_sentence("./entry.txt")


if __name__ == "__main__":
    main()
