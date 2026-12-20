import os

LINE = "I didn't eat the last cookie; I rescued it from going stale, and the rescue required total discretion."

def main():
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
