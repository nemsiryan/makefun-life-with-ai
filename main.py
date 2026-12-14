"""Write a one-line entry to the output file and print it."""

from pathlib import Path


text = "My AI assistant apologized so confidently for inventing a citation that I framed the apology and cited it."

try:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text)
except OSError:
    Path("entry.txt").write_text(text)

print(text)
