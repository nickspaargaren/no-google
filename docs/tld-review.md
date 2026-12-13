# Google-related TLD reviews

## `.gle` — [#357](https://github.com/nickspaargaren/no-google/issues/357)

**Keep the existing hostname rules.** [IANA](https://www.iana.org/domains/root/db/gle.html)
lists Charleston Road Registry Inc. as the manager and Google Inc. as the
administrative contact. Delegation alone does not establish who may register
names or whether every site should be blocked.

| List | Coverage |
| --- | --- |
| Exact hostnames | `forms.gle` and `goo.gle` in Domains; `www.forms.gle` in General |
| Wildcard and AdGuard | `forms.gle`, `goo.gle` and their subdomains |

Other `.gle` names are not covered by these rules. Review registration
restrictions and the submitted zone data under
[#391](https://github.com/nickspaargaren/no-google/issues/391) before considering
a suffix-wide rule. A bare `gle` entry would not cover subdomains in hosts files.
