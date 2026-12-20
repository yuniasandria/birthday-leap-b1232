import os

ENTRY = "I remembered at 3:07 a.m., wrote it on my palm, then proudly washed my hands like a responsible adult and deleted your birthday."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
