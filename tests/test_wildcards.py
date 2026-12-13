import pytest

from convert import DomainBlocklistConverter


@pytest.mark.parametrize(
    "host, expected",
    [
        ("doubleclick.ne.jp", "doubleclick.ne.jp"),
        ("www.doubleclick.ne.jp", "doubleclick.ne.jp"),
        ("www.google.it.ao", "google.it.ao"),
        ("mail.google.co.uk", "google.co.uk"),
        ("google.qualtrics.com", "qualtrics.com"),
        ("gtp.izatcloud.net", "izatcloud.net"),
        ("host.example.invalid", "host.example.invalid"),
    ],
)
def test_wildcard_parent(host, expected):
    converter = DomainBlocklistConverter()
    assert converter._get_wildcard_domains([host]) == [expected]


def test_bare_public_suffixes_are_excluded():
    converter = DomainBlocklistConverter()
    assert converter._get_wildcard_domains(["ne.jp", "it.ao", "co.uk"]) == []
