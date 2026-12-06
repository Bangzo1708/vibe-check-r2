OUTPUT = "/output/entry.txt"
LINE = "This codebase is a 10-line main.py that skipped code review by having no tests, no comments, and one job it does perfectly as long as nobody opens the file."


def main():
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
