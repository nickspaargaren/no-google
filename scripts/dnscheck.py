import argparse
from pathlib import Path

import dns.resolver


def check_domain(domain):
    try:
        # Query for 'NS' records
        dns.resolver.resolve(domain, "NS")
        has_ns_record = True
    except dns.resolver.NXDOMAIN:
        has_ns_record = False
    except:
        has_ns_record = True

    return not has_ns_record


def main(report=None):
    removed = []
    retained = []
    category = "Uncategorized"

    with open("../pihole-google.txt") as f:
        for line in f:
            domain = line.strip()
            if domain.startswith("#"):
                category = domain.lstrip("# ")
            elif domain and check_domain(domain):
                print(f"NXDOMAIN: {domain}")
                removed.append((domain, category))
                continue
            retained.append(line)

    if report:
        with report.open("w") as output:
            output.write(f"Proposed removals: **{len(removed)}**\n\n")
            output.write("| Domain | Category | DNS result (NS query) |\n")
            output.write("| --- | --- | --- |\n")
            for domain, category in removed:
                output.write(f"| `{domain}` | {category} | NXDOMAIN |\n")

    # Write remaining domains back to the file
    with open("../pihole-google.txt", "w") as f:
        f.writelines(retained)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--report", type=Path, help="Write a Markdown removal summary")
    main(parser.parse_args().report)
