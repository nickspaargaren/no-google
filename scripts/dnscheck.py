import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import dns.exception
import dns.resolver

SOURCE = Path(__file__).resolve().parents[1] / "pihole-google.txt"
NAMESERVERS = ("1.1.1.1", "9.9.9.10")  # Cloudflare and unfiltered Quad9


def query(address, domain, record_type):
    resolver = dns.resolver.Resolver(configure=False)
    resolver.nameservers = [address]
    resolver.resolve(domain, record_type, lifetime=4, search=False)


def check_resolvers():
    for address in NAMESERVERS:
        for zone in ("google.com", "youtube.com"):
            for name, record_type in ((zone, "NS"), (f"www.{zone}", "AAAA")):
                try:
                    query(address, name, record_type)
                except dns.exception.DNSException as error:
                    raise RuntimeError(
                        f"DNS preflight failed: {address} {name} {record_type}: {error}"
                    ) from error


def confirmed_missing(domain):
    for address in NAMESERVERS:
        try:
            query(address, domain, "NS")
        except dns.resolver.NXDOMAIN as error:
            # A CNAME in the answer means the target, not the alias, is missing.
            responses = error.responses()
            if not responses or any(reply.answer for reply in responses.values()):
                return False
            continue
        except dns.exception.DNSException:
            # No NS records, SERVFAIL and timeouts are not evidence of absence.
            return False
        return False
    return True


def check_list(source, history, today, report=None):
    check_resolvers()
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
