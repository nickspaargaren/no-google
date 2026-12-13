"""Report concrete hostnames from Google's Drive and Sites firewall list."""

import re
from html import unescape
from pathlib import Path
from urllib.request import urlopen

SOURCE = (
    "https://knowledge.workspace.google.com/admin/drive/"
    "drive-and-sites-firewall-and-proxy-settings?hl=en"
)
BLOCKLIST = Path(__file__).resolve().parents[1] / "pihole-google.txt"


def published_hosts(page):
    # Match only host:port/protocol list items, not navigation links or wildcards.
    entries = re.findall(
        r"<li>\s*([a-z0-9.\[\]–-]+):\d+/https?\s*</li>", unescape(page).lower()
    )
    hosts = set()
    for entry in entries:
        # Google uses [0–9] for a single decimal digit.
        template = entry.replace("[0–9]", "[0-9]")
        for digit in "0123456789" if "[0-9]" in template else "0":
            host = template.replace("[0-9]", digit)
            if re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]+", host):
                hosts.add(host)
    if not hosts:
        raise ValueError("No Workspace hosts found; check the source page format")
    return hosts


def main():
    with urlopen(SOURCE, timeout=30) as response:
        hosts = published_hosts(response.read().decode("utf-8"))
    listed = {line.strip().lower() for line in BLOCKLIST.read_text().splitlines()}
    candidates = sorted(hosts - listed)
    print(f"## Google Workspace: {len(candidates)} candidates for review\n")
    print(f"Source: [Drive and Sites firewall settings]({SOURCE})\n")
    print(f"Compared {len(hosts)} concrete hosts with exact blocklist entries.\n")
    for host in candidates:
        print(f"- `{host}`")


if __name__ == "__main__":
    main()
