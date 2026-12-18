import os

ENTRY = (
    "Opening the fridge at midnight isn't hunger, it's a staff meeting: "
    "the leftover cake presents its case, the cheese abstains, "
    "and I adjourn with both, having voted against myself."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
