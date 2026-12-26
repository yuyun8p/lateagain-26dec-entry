"""One excuse for being late, alarm-clock edition."""

import os

ENTRY = (
    "Sorry I'm late — my alarm did go off, it just sounded so confident "
    "I assumed it was for someone who has their life together."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
