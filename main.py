from pathlib import Path


ENTRY = "Three leaves left. I am auctioning them one by one, starting with the one you liked in the photos."

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
print(ENTRY)
