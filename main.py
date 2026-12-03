import os

LINE = "Nobody reads the terms and conditions, and every company knows it — the checkbox is just a ritual where we both pretend."

def main():
    # Gate guard: the entry must be one non-blank sentence, 1-200 chars.
    if not LINE.strip():
        raise ValueError("entry must not be blank")
    if len(LINE) > 200:
        raise ValueError("entry exceeds 200 characters")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
