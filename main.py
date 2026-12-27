"""Write one funny line about typing dots that stop."""

import os

LINE = (
    "Brother's dots stopped at 12:19; he'd already booked me "
    "to play Santa at his office party."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
