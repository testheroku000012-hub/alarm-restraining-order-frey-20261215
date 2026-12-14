"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I got a restraining order after you threw me across the room "
    "for ringing at 7:00 \u2014 now I legally have to stay silent "
    "and ten feet from your dreams."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
