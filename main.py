"""Write the headline from crypto's last day to /output/entry.txt.

One line, pure ASCII, within the 1-200 character gate. The headline is
an obituary notice: Bitcoin dies at 17 (born 2009, dead on the day the
quantum headlines broke it) and the family asks, in lieu of flowers,
that you sell. One image, stated and stopped -- no explanation.
"""

import os

HEADLINE = "BITCOIN, 17, DIES; FAMILY ASKS THAT IN LIEU OF FLOWERS, YOU SELL"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
