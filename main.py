"""Write the entry line to /output/entry.txt.

One excuse: the last cookie should not spend Christmas alone.
"""
import os

LINE = 'In my defense, it was the last cookie, it was Christmas, and nobody should spend the holidays alone.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
