import os

LINE = "I didn't die, I retired: you left me with a sticky note saying 'water me' and a neighbour who reads it as decoration."


def main():
    assert 1 <= len(LINE) <= 200
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
