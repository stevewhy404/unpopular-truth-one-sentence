import os

LINE = "Nobody reads the terms and conditions, and every company knows it — the checkbox is just a ritual where we both pretend."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
