import os
from pathlib import Path


class Excuse:
    def __init__(self, opener, closer):
        self.opener = opener
        self.closer = closer

    def render(self):
        return f"{self.opener} {self.closer}"


def main():
    excuse = Excuse(
        "I saw the 9 AM call in my dream",
        "and politely let dream-me take the meeting notes.",
    )
    text = excuse.render()
    target = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
