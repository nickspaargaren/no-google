import subprocess
import sys
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def output(tmp_path_factory):
    root = tmp_path_factory.mktemp("blocklists")
    (root / "categories").mkdir()
    (root / "pihole-google.txt").write_text(
        "# General\nexample.com\nsub.example.com\n\n# Short Links\ngo.example.co.uk\n"
    )
    converter = Path(__file__).resolve().parents[1] / "convert.py"
    subprocess.run([sys.executable, converter, "all"], cwd=root, check=True)
    return root


def rules(path):
    return [
        line
        for line in path.read_text().splitlines()
        if line and not line.startswith(("#", "!", ";"))
    ]


@pytest.mark.parametrize(
    "filename, template",
    [
        ("google-domains", "0.0.0.0 {}"),
        ("pihole-google-unbound.conf", 'local-zone: "{}" always_refuse'),
        ("pihole-google-dnsmasq.conf", "local=/{}/"),
    ],
)
def test_all_hostnames(output, filename, template):
    hosts = ["example.com", "sub.example.com", "go.example.co.uk"]
    assert rules(output / filename) == [template.format(host) for host in hosts]


@pytest.mark.parametrize("suffix, option", [("", ""), ("-important", "$important")])
def test_adguard_omits_redundant_subdomains(output, suffix, option):
    assert rules(output / f"pihole-google-adguard{suffix}.txt") == [
        f"||example.com^{option}",
        f"||go.example.co.uk^{option}",
    ]


def test_rpz_apex_and_wildcard_pairs(output):
    zone = rules(output / "pihole-google-rpz.txt")
    assert [line for line in zone if " CNAME " in line] == [
        "example.com CNAME .",
        "*.example.com CNAME .",
        "go.example.co.uk CNAME .",
        "*.go.example.co.uk CNAME .",
    ]


def test_wildcard_parents(output):
    assert rules(output / "wildcards-domains") == ["example.com", "example.co.uk"]


@pytest.mark.parametrize(
    "category, hosts",
    [
        ("general", ["example.com", "sub.example.com"]),
        ("shortlinks", ["go.example.co.uk"]),
    ],
)
def test_category_membership(output, category, hosts):
    categories = output / "categories"
    assert rules(categories / f"{category}parsed") == hosts
    assert rules(categories / f"{category}.txt") == [f"0.0.0.0 {h}" for h in hosts]
