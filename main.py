from pathlib import Path


ENTRY = "Three leaves left. I am auctioning them one by one, starting with the one you liked in the photos."


def main():
    """Save the chosen line as the program's output and show it."""
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
