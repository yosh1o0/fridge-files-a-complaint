import os

LINE = (
    "You open me twelve times a night, stare like I'm a TV, then order takeout — the leftovers and I have started a support group."
)


def main():
    out = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
