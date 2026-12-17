from pathlib import Path

ENTRY = (
    "I drop dead right before the killer reveal every night because watching "
    "you kneel on the rug and beg a $40 plastic box is the only respect I get "
    "in this house."
)


def main() -> None:
    target = Path("/output/entry.txt")
    try:
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
