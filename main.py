import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("Our Airbnb password sat ")
    parts.append("on page 39 of the house manual, ")
    parts.append("between 'no parties' and ")
    parts.append("the checkout we'd already missed.")
    return "".join(parts)


def main():
    text = entry_text()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
