"""The Funniest One-Line Excuse for Being Late. Writes one entry line to /output/entry.txt."""
import os
LINE = 'My alarm said 7 a.m., I said five more minutes, and the calendar took its side.'
def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 120, len(line)
    assert "\n" not in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
if __name__ == "__main__":
    main()
