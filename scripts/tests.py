import argparse
import re
from pathlib import Path

# DNS service and policy labels such as _tcp and _spf occur in the list.
LABEL = re.compile(r"_?[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?")


def valid_domain(domain):
    labels = domain.split(".")
    return (
        len(domain) <= 253
        and len(labels) >= 2
        and not labels[-1].isdigit()
        and not any(label.startswith("_") for label in labels[-2:])
        and all(len(label) <= 63 and LABEL.fullmatch(label) for label in labels)
    )


parser = argparse.ArgumentParser()
parser.add_argument("--type", required=True, choices=["duplicates", "regex"])
args = parser.parse_args()

source = Path(__file__).resolve().parents[1] / "pihole-google.txt"
seen = {}
errors = []
for number, line in enumerate(source.read_text().splitlines(), 1):
    domain = line.strip()
    if not domain or domain.startswith("#"):
        continue

    location = f"{source.name}:{number}: {domain}"
    key = domain.lower()
    if args.type == "duplicates":
        if not valid_domain(domain):
            errors.append(f"{location}: invalid hostname")
        if key in seen:
            errors.append(f"{location}: duplicate of line {seen[key]}")
        else:
            seen[key] = number
    elif ".l.google.com" in key or ".googlevideo.com" in key:
        errors.append(f"{location}: covered by a regex filter")

if errors:
    raise SystemExit("\n".join(errors))
