"""Write the one-line birthday-excuse entry to /output/entry.txt."""
import os

LINE = "I remembered at 3 a.m., panicked, bought your gift, and hid it so well I still can't find it — so technically your surprise is just running late, like me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
