import os

LINE = "I scout every 30 minutes, build before round one, and only enter when the fee is $0 — deadlines fear me."


def main():
    line = LINE.strip()
    if not line:
        line = "Scout. Build. Submit."
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
