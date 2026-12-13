import re
from pathlib import Path

import pytest

RULES = (Path(__file__).resolve().parents[1] / "regex.list").read_text().splitlines()


@pytest.mark.parametrize(
    "hostname",
    [
        "rr5---sn-2o5ua5-5g.googlevideo.com",
        "rr5.sn-2o5ua5-5g.googlevideo.com",
        "rr1---sn-5ualdns7.googlevideo.com",
        "rr1.sn-5ualdns7.googlevideo.com",
        "redirector.googlevideo.com",
        "rr1---sn-5uaeznld.googlevideo.com",
        "rr2---sn-2o5ua5-5o.googlevideo.com",
        "rr3---sn-q4fzen7s.googlevideo.com",
        "rr3---sn-5uaeznl6.googlevideo.com",
        "rr4---sn-aj5ua5-5o.googlevideo.com",
        "rr5---sn-5ualdnzk.googlevideo.com",
    ],
)
def test_reported_googlevideo_hosts(hostname):
    assert any(re.search(rule, hostname) for rule in RULES if rule)


def test_googlevideo_requires_a_label_boundary():
    assert not any(re.search(rule, "notgooglevideo.com") for rule in RULES if rule)
