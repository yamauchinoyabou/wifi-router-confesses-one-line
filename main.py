"""One-line entry: the Wi-Fi router confesses."""

from pathlib import Path

LINE = (
    "I drop dead right before the killer reveal every night because watching "
    "you kneel on the rug and beg a $40 plastic box is the only respect I get "
    "in this house."
)


def write_entry() -> None:
    for candidate in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
