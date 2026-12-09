import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("Dad made our Wi-Fi password ")
    parts.append("24 characters to impress hackers, ")
    parts.append("then reads it aloud to every ")
    parts.append("delivery driver at the door.")
    return "".join(parts)


def main():
    text = entry_text()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
