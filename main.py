# 2030 Prediction entry: one warm, headline-plausible prediction line.
import os

LINE = (
    "By 2030, Grandma's TV will pause itself when she naps, "
    "rewind what she missed, and still ask if anyone wants tea."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
