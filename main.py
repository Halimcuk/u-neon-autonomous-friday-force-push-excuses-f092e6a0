"""Write the Friday force-push excuse entry."""

import os

LINE = (
    "Sorry, I force-pushed main at 16:57 Friday to save context by "
    "compressing 186 commits into one summary; your 3 unpushed fixes "
    "were details the summary dropped."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
