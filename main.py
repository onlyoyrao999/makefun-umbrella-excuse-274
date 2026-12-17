"""Write the umbrella's one-line excuse to /output/entry.txt."""
import os

LINE = (
    "Sorry I vanished in the rain — after one gust turned my cousin "
    "inside-out like a cheap tent, I hid under the taxi seat; all eight "
    "of my ribs had just filed for early retirement."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
