"""Write the alarm clock's witness-protection excuse to /output/entry.txt."""

import os

LINE = (
    "After you threw me across the room at 7:00, I entered witness "
    "protection: new spot on the floor, same beep, no contact before noon."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
