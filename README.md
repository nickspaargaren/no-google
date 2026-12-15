[![No G](https://raw.githubusercontent.com/nickspaargaren/no-google/master/images/GAFAMSPLATTEXTNOGgit.png)](https://github.com/nickspaargaren/no-google)


# Definition of GAFAM

GAFAM is an acronym for five multinational technology companies: **G**oogle, **A**mazon, **F**acebook(Meta), **A**pple, and **M**icrosoft. The term is also sometimes used to refer to them collectively as the "Big Five." Although some of these companies compete directly in certain sectors, they offer different products and services overall. They are grouped together because of their size and influence: they have significant economic, political, and social influence over the internet in the United States and Europe. They are also frequently criticized or subject to legal action over tax issues, abuse of dominant market positions, and failure to respect internet users' privacy.


# Purge Google from your network!

Reduce Google's tracking, data collection, and ad profiling with this blocklist!

Feel free to criticize our blocklist to improve it. Suggestions are welcome!

## DNS blocklists

| Format | Direct download |
| --- | --- |
| Pi-hole (plain domains) | [pihole-google.txt](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google.txt) |
| Hosts file | [google-domains](https://raw.githubusercontent.com/nickspaargaren/no-google/master/google-domains) |
| Wildcard domains | [wildcards-domains](https://raw.githubusercontent.com/nickspaargaren/no-google/master/wildcards-domains) |
| AdGuard | [pihole-google-adguard.txt](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-adguard.txt) |
| AdGuard (`$important`) | [pihole-google-adguard-important.txt](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-adguard-important.txt) |
| dnsmasq | [pihole-google-dnsmasq.conf](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-dnsmasq.conf) |
| RPZ | [pihole-google-rpz.txt](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-rpz.txt) |
| Unbound | [pihole-google-unbound.conf](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-unbound.conf) |

## How do I use it with Pi-hole?

Add this URL to your Pi-hole blocklist settings:

```
https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google.txt
```

To block only selected categories, add the URL of one or more of these lists instead:

<!-- category-table:start -->
| Category | Domains | Pi-hole list |
| --- | ---: | --- |
| Analytics | 438 | [categories/analyticsparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/analyticsparsed) |
| Android | 98 | [categories/androidparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/androidparsed) |
| Area120 | 9 | [categories/area120parsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/area120parsed) |
| DNS | 213 | [categories/dnsparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/dnsparsed) |
| Domains | 1132 | [categories/domainsparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/domainsparsed) |
| Doubleclick | 221 | [categories/doubleclickparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/doubleclickparsed) |
| Fiber | 9 | [categories/fiberparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/fiberparsed) |
| Firebase | 662 | [categories/firebaseparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/firebaseparsed) |
| Fonts | 2 | [categories/fontsparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/fontsparsed) |
| General | 1868 | [categories/generalparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/generalparsed) |
| Mail | 139 | [categories/mailparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/mailparsed) |
| Pagelink | 500 | [categories/pagelinkparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/pagelinkparsed) |
| Products | 66 | [categories/productsparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/productsparsed) |
| Proxies | 231 | [categories/proxiesparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/proxiesparsed) |
| Short Links | 9 | [categories/shortlinksparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/shortlinksparsed) |
| Youtube | 614 | [categories/youtubeparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/youtubeparsed) |
| Fitbit | 473 | [categories/fitbitparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/fitbitparsed) |
| Nest | 107 | [categories/nestparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/nestparsed) |
| Jibemobile | 5 | [categories/jibemobileparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/jibemobileparsed) |
| Tenor | 6 | [categories/tenorparsed](https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/tenorparsed) |
| **All categories** | **6802** | [pihole-google.txt](https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google.txt) |
<!-- category-table:end -->

### :warning: Important regex filters not included in blocklist

```
# e.g. tygbrbooefk4.cache.l.google.com
.*[`^.`]l.google.com$

# e.g. r14---sn-vgqs7ned.googlevideo.com
.*[`^.`]googlevideo.com$

# Youtube Advertisements Regex
^r[0123456789]+((-{3})|(.))sn-.{8}.googlevideo.com$
```

📖 Youtube advertisements are pretty difficult to block trough DNS, as they mainly use a couple of domains for delivering advertisements, but they may also use those same domains for delivering other types of contents that you might not want to block.

### Regex filters

```
(.*\.|^)((think)?with)?google($|((adservices|apis|mail|static|syndication|tagmanager|tagservices|usercontent|zip|-analytics)($|\..+)))
(.*\.|^)g(gpht|mail|static|v(t[12])?)($|\..+)
(.*\.|^)chrom(e(experiments)?|ium)($|\..+)
(.*\.|^)ampproject($|\..+)
(.*\.|^)doubleclick($|\..+)
(.*\.|^)firebaseio($|\..+)
(.*\.|^)googlevideo($|\..+)
(.*\.|^)waze($|\..+)
(.*\.|^)y(outube|timg)($|\..+)
```

You can also easily use the modified [pihole regex installer script](https://github.com/mmotti/pihole-regex) by [@mmoti](https://github.com/mmotti) by executing this terminal command from your raspberry Pi Pi-hole server.

```
curl -sSl https://raw.githubusercontent.com/nickspaargaren/no-google/master/install.py | python3
```

Then execute it. It should add all of the above regex automatically.

## FAQ

<details>
  <summary>Can I use it with <a href="https://nextdns.io">NextDNS</a>?</summary>
  <p>Yep! It is available in NextDNS’ list of domains, labeled "No Google." NextDNS uses wildcard-domain filters, so you may need to manually allow specific services; otherwise, it will block <i>everything</i> related to Google.</p>
</details>

<details>
  <summary>Can I use it with my other ad/domain-blocking program?</summary>
  <p>Sure! If it supports host-file or domain-based filters, you can import the list manually. Alternatively, <a href="https://subscribe.adblockplus.org/?location=https://raw.githubusercontent.com/nickspaargaren/no-google/master/google-domains&title=no-google">click this link</a> if you're using a browser extension.</p>
</details>

<details>
  <summary>Can I use it with anything other than Pi-hole?</summary>
  <p>Sure! The No Google list is available in multiple formats, including hosts-file, domain, and wildcard formats.</p>
</details>

<details>
  <summary>Can I use it with DNS servers that support RPZ (Response Policy Zones)?</summary>
  <p>Yes! We provide an RPZ format that works with BIND, Knot, Unbound, and other DNS servers that support Response Policy Zones. Simply use:</p>
  <pre>https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-rpz.txt</pre>
  <p>Configure your DNS server to load this as an RPZ zone file. The format uses QNAME triggers with NXDOMAIN actions to block Google domains and all their subdomains.</p>
</details>

<details>
  <summary>Hmm, are there any mirrors of the list?</summary>
  <p>Yes. We have a GitLab-hosted mirror of the repository available at <a href="https://framagit.org/PoorPocketsMcNewHold/no-google">this address</a>. The main filter is maintained here, so updates and modifications to the GitLab mirror must be applied manually. If you prefer to use GitLab, feel free to use the mirror and contribute to the list there.</p>
</details>


## Development

Run `make` to list the available commands.

#### Data conversion

The `convert.py` program reads `pihole-google.txt` as input and converts its contents into different output formats. 
Run it using one of the following commands:

```shell
python3 convert.py pihole
python3 convert.py rpz
python3 convert.py unbound
python3 convert.py dnsmasq
```

To produce all available output formats, run:

```shell
python3 convert.py all
```

#### JSON output

The program can also output the data in JSON format:

```shell
python3 convert.py json
```

You can then use the `jq` program to filter and manipulate the data. The following examples show how:

```shell
# List all category names
python3 convert.py json | jq -r 'keys | .[]'

# List domains in the `Doubleclick` category
python3 convert.py json | jq -r '.Doubleclick | .[]'

# List domains in the `Analytics` and `Doubleclick` categories
python3 convert.py json | jq -r '(.Analytics,.Doubleclick) | .[]'
```


## Can I block the other GAFAM companies?

Of course, here’s some filterlists that should help you accomplish that.

**A**pple : https://github.com/c-edw/ios-telemetry, https://github.com/1r2/iosparanoid or https://raw.githubusercontent.com/hagezi/dns-blocklists/main/hosts/native.apple.txt

**F**acebook : https://raw.githubusercontent.com/jmdugan/blocklists/master/corporations/facebook/all, https://raw.githubusercontent.com/anudeepND/blacklist/master/facebook.txt or https://github.com/Bundy01/meta-blocklists

**A**mazon : https://github.com/nickspaargaren/no-amazon

**M**icrosoft : https://raw.githubusercontent.com/jmdugan/blocklists/master/corporations/microsoft/all

And perhaps - [**C**loudflare](https://0xacab.org/dCF/deCloudflare) too: https://archive.org/details/cloudflare_domains/

[![https://gafam.info](https://raw.githubusercontent.com/nickspaargaren/no-google/master/images/gafam-poster-en-color.png)](https://gafam.info)
