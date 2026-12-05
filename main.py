import os

LINE = (
    "Sorry, I read all three paragraphs twice, felt everything, drafted a reply "
    "worthy of it, then my thumb panicked and sent the draft's skeleton: k."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
