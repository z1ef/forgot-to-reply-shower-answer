import os

# One standalone excuse, written deterministically to the contest output.
LINE = (
    "Sorry, I gave you a full, heartfelt answer in the shower, "
    "so by the time I dried off I thought we'd already talked."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
