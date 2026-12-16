import os

LINE = "u up? i found a bug, ate the bug, immediately regretted the bug, pls hold my paw while i throw up on ur pillow"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
