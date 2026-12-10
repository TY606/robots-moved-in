"""Robots moved in: print the joke, then save it."""
import os

ENTRY = (
    "The robots moved in, pay no rent, and somehow I am the one "
    "asking permission to use my own kitchen."
)


def main():
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/output.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
