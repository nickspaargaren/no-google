import argparse
from pathlib import Path


def sort_categories(text):
    lines = text.splitlines()
    positions = []
    # A final heading flushes the last category without changing the file.
    for index, line in enumerate(lines + ["#"]):
        if line.strip().startswith("#"):
            domains = sorted((lines[i] for i in positions), key=str.lower)
            for position, domain in zip(positions, domains):
                lines[position] = domain
            positions.clear()
        elif line.strip():
            positions.append(index)
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "pihole-google.txt"
    original = source.read_text()
    ordered = sort_categories(original)
    if ordered != original:
        if args.check:
            raise SystemExit("Unsorted domains in pihole-google.txt. Run `make sort`.")
        source.write_text(ordered)
