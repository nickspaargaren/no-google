import re
from pathlib import Path

import pytest

from convert import DomainBlocklistConverter

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def converter(monkeypatch):
    monkeypatch.chdir(ROOT)
    converter = DomainBlocklistConverter()
    converter.read()
    return converter


def readme_table():
    text = (ROOT / DomainBlocklistConverter.README_FILE).read_text(encoding="utf-8")
    start = text.index(DomainBlocklistConverter.README_TABLE_START)
    start += len(DomainBlocklistConverter.README_TABLE_START)
    end = text.index(DomainBlocklistConverter.README_TABLE_END, start)
    return text[start:end]


def test_readme_table_matches_source_list(converter):
    assert readme_table() == "\n" + converter.category_table()


def test_readme_links_point_to_generated_files(converter, tmp_path):
    converter.CATEGORIES_PATH = str(tmp_path)
    converter.categories()
    generated = {f"categories/{path.name}" for path in tmp_path.iterdir()}
    generated.add(DomainBlocklistConverter.INPUT_FILE)

    links = re.findall(
        re.escape(DomainBlocklistConverter.RAW_URL) + r"/([^)]+)\)", readme_table()
    )
    assert len(links) == len(converter.data) + 1
    assert set(links) <= generated


def test_counts_skip_blank_lines(monkeypatch):
    monkeypatch.chdir(ROOT)
    converter = DomainBlocklistConverter()
    converter.data = {
        "Short Links": ["a.example", "", "b.example"],
        "Mail": ["c.example"],
    }
    assert converter.category_table().splitlines()[2:] == [
        f"| Short Links | 2 | [categories/shortlinksparsed]({converter.RAW_URL}/categories/shortlinksparsed) |",
        f"| Mail | 1 | [categories/mailparsed]({converter.RAW_URL}/categories/mailparsed) |",
        f"| **All categories** | **3** | [pihole-google.txt]({converter.RAW_URL}/pihole-google.txt) |",
    ]
