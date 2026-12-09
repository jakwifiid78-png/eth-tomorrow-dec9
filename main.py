"""Write the make.fun entry line to /output/entry.txt."""

import os

ENTRY = "ETH drops tomorrow to $1,365 after breaking the $1,407 low, as falling closes keep sellers in control. Invalidated only by a close above $1,478."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
