import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("Drop in one frozen cube")
    parts.append(" of roast-chicken pan juices:")
    parts.append(" it melts into golden,")
    parts.append(" gelatin-rich broth")
    parts.append(" that coats each strand")
    parts.append(" with Sunday-roast depth")
    parts.append(" no seasoning packet can fake.")
    return "".join(parts)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
