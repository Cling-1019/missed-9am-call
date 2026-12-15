"""missed-9am-call: writes the entry line to entry.txt and echoes it."""

import os

LINE = (
    'Sorry I missed the 9 a.m. call - I was awake, dressed, and confidently '
    'watching last week\'s meeting link do nothing.'
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
