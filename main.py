"""The Fridge Texts at 3AM — one line a fridge would text its owner."""

import os

# Trimmed from the first draft ("the ... please close me first") for
# tightness: blunter, needier, and the punch word lands sooner.
LINE = (
    "shredded cheese is gone again. close me next time—"
    "you ate it by the handful at 3:04, barefoot in my light, like a raccoon."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
