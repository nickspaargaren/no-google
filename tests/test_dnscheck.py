from datetime import date, timedelta
from unittest.mock import patch

import dns.message
import dns.rcode
import dns.resolver
import dns.rrset
import pytest

from scripts.dnscheck import check_list


@pytest.fixture
def weekly_check(tmp_path):
    source = tmp_path / "list"
    source.write_text("# General\n\n# Mail\nmail.example.com\n")
    report = tmp_path / "report"

    def run(day, second=dns.resolver.NXDOMAIN):
        addresses = []

        def resolve(resolver, domain, *args, **kwargs):
            if domain != "mail.example.com":
                return
            addresses.extend(resolver.nameservers)
            error = dns.resolver.NXDOMAIN if len(addresses) == 1 else second
            if error is dns.resolver.NXDOMAIN:
                raise missing_response(domain)
            if error:
                raise error

        with patch.object(dns.resolver.Resolver, "resolve", resolve):
            check_list(
                source,
                tmp_path / "history",
                date(2026, 1, 4) + timedelta(days=day),
                report,
            )
        assert addresses == ["1.1.1.1", "9.9.9.10"]
        return source.read_text(), report.read_text()

    return run


def missing_response(domain, target=None):
    query = dns.message.make_query(domain, "NS")
    name = query.question[0].name
    reply = dns.message.make_response(query)
    reply.set_rcode(dns.rcode.NXDOMAIN)
    if target:
        reply.answer.append(dns.rrset.from_text(name, 300, "IN", "CNAME", target))
    return dns.resolver.NXDOMAIN(qnames=[name], responses={name: reply})


def test_missing_cname_target_keeps_alias_and_resets_history(weekly_check):
    weekly_check(0)
    alias = missing_response("mail.example.com", "missing.example.com.")
    source, report = weekly_check(7, alias)
    assert "mail.example.com" in source
    assert "Proposed removals: **0**" in report
    assert "mail.example.com" in weekly_check(14)[0]


@pytest.mark.parametrize(
    "error",
    [
        dns.resolver.NXDOMAIN,
        dns.resolver.NoAnswer,
        dns.resolver.NoNameservers,
        dns.resolver.LifetimeTimeout,
    ],
)
def test_failed_preflight_stops_before_scan(tmp_path, error):
    source = tmp_path / "list"
    source.write_text("mail.example.com\n")
    history = tmp_path / "history"
    history.write_text('{"date":"2026-01-04","domains":["mail.example.com"]}')
    report = tmp_path / "report"
    calls = []

    def resolve(resolver, domain, record_type, **kwargs):
        call = (resolver.nameservers[0], domain, record_type)
        calls.append(call)
        if call == ("9.9.9.10", "www.youtube.com", "AAAA"):
            raise error

    with patch.object(dns.resolver.Resolver, "resolve", resolve):
        with pytest.raises(RuntimeError, match=r"9\.9\.9\.10 www\.youtube\.com AAAA"):
            check_list(source, history, date(2026, 1, 11), report)

    assert set(calls) == {
        (address, domain, record_type)
        for address in ("1.1.1.1", "9.9.9.10")
        for domain, record_type in (
            ("google.com", "NS"),
            ("www.google.com", "AAAA"),
            ("youtube.com", "NS"),
            ("www.youtube.com", "AAAA"),
        )
    }
    assert source.read_text() == "mail.example.com\n"
    assert history.read_text() == '{"date":"2026-01-04","domains":["mail.example.com"]}'
    assert not report.exists()


def test_two_weeks_required(weekly_check):
    assert "mail.example.com" in weekly_check(0)[0]
    source, report = weekly_check(7)
    assert source == "# General\n\n# Mail\n"
    assert "`mail.example.com` | Mail | NXDOMAIN" in report
    assert "2026-01-04 and 2026-01-11" in report


@pytest.mark.parametrize("day", [0, 1, 14])
def test_retry_or_missed_week_cannot_confirm(weekly_check, day):
    weekly_check(0)
    assert "mail.example.com" in weekly_check(day)[0]


@pytest.mark.parametrize(
    "second",
    [
        None,
        dns.resolver.NoAnswer,
        dns.resolver.NoNameservers,
        dns.resolver.LifetimeTimeout,
    ],
    ids=["success", "no-ns", "servfail", "timeout"],
)
def test_inconclusive_week_resets_confirmation(weekly_check, second):
    weekly_check(0)
    assert "mail.example.com" in weekly_check(7, second)[0]
    assert "mail.example.com" in weekly_check(14)[0]
