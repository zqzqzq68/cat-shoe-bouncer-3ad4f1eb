"""Write the one-line cat-on-shoes excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — my cat turned both shoes into heated beds, "
    "then stared like a bouncer: apparently I'm not on the list "
    "to leave my own house."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
