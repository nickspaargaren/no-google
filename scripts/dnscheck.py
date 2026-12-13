import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import dns.exception
import dns.resolver

SOURCE = Path(__file__).resolve().parents[1] / "pihole-google.txt"
NAMESERVERS = ("1.1.1.1", "9.9.9.10")  # Cloudflare and unfiltered Quad9


def confirmed_missing(domain):
    for address in NAMESERVERS:
        resolver = dns.resolver.Resolver(configure=False)
        resolver.nameservers = [address]
        try:
            resolver.resolve(domain, "NS", lifetime=4, search=False)
        except dns.resolver.NXDOMAIN:
            continue
        except dns.exception.DNSException:
            # No NS records, SERVFAIL and timeouts are not evidence of absence.
            return False
        return False
    return True


def check_list(source, history, today, report=None):
    previous = set()
    if history.exists():
        state = json.loads(history.read_text())
        last = date.fromisoformat(state["date"])
        # Allow scheduling delays, but never count a retry or a missed week.
        if 6 <= (today - last).days <= 8:
            previous = set(state["domains"])

    lines = source.read_text().splitlines(keepends=True)
    domains = [
        line.strip()
        for line in lines
        if line.strip() and not line.lstrip().startswith("#")
    ]
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = pool.map(confirmed_missing, domains)
        missing = {host for host, absent in zip(domains, results) if absent}

    retained = []
    removed = []
    category = "Uncategorized"
    for line in lines:
        domain = line.strip()
        if domain.startswith("#"):
            category = domain.lstrip("# ")
        elif domain in missing and domain in previous:
            removed.append((domain, category))
            continue
        retained.append(line)

    history.write_text(
        json.dumps({"date": today.isoformat(), "domains": sorted(missing)})
    )
    print(
        f"NXDOMAIN on both resolvers: {len(missing)}; confirmed removals: {len(removed)}"
    )
    if removed:
        source.write_text("".join(retained))
    if report:
        with report.open("w") as output:
            output.write(f"Proposed removals: **{len(removed)}**\n\n")
            if removed:
                output.write(
                    f"Both resolvers ({', '.join(NAMESERVERS)}) returned NXDOMAIN on {last} and {today}.\n\n"
                )
                output.write("| Domain | Category | DNS result (NS query) |\n")
                output.write("| --- | --- | --- |\n")
                for domain, category in removed:
                    output.write(f"| `{domain}` | {category} | NXDOMAIN |\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, help="Write a Markdown removal summary")
    parser.add_argument(
        "--history", type=Path, default=SOURCE.with_name(".dns-history.json")
    )
    args = parser.parse_args()
    check_list(SOURCE, args.history, date.today(), args.report)
