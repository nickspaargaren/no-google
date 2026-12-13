[![No G](https://raw.githubusercontent.com/nickspaargaren/no-google/master/images/GAFAMSPLATTEXTNOGgit.png)](https://github.com/nickspaargaren/no-google)

# Definition of GAFAM

GAFAM is an acronym for five multinational technology companies: **G**oogle, **A**mazon, **F**acebook(Meta), **A**pple, and **M**icrosoft. The term is also sometimes used to refer to them collectively as the "Big Five." Although some of these companies compete directly in certain sectors, they offer different products and services overall. They are grouped together because of their size and influence: they have significant economic, political, and social influence over the internet in the United States and Europe. They are also frequently criticized or subject to legal action over tax issues, abuse of dominant market positions, and failure to respect internet users' privacy.

# Purge Google from your network!

Reduce Google's tracking, data collection, and ad profiling with this blocklist!

Feel free to criticize our blocklist to make it better and better. Suggestions are welcome!


| Type | URL |
| -- | -- |
| Domains | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/google-domains` |
| Wildcard Domains | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/wildcards-domains` |
| AdGuard ^$important | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/pihole-google-adguard-important.txt` |
| AdGuard | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/pihole-google-adguard.txt` |
| DNSMasq | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/pihole-google-dnsmasq.conf` |
| Pi-hole | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/pihole-google.txt` |
| RPZ | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/pihole-google-rpz.txt` |
| Unbound | `https://raw.githubusercontent.com/nickspaargaren/no-google/refs/heads/master/pihole-google-unbound.conf` |


## How to use it on my Pi-hole?

Simply go into to your blocklist settings to add `Pi-hole` list above.

Or a selection of each domains :

```
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/youtubeparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/shortlinksparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/proxiesparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/productsparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/mailparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/generalparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/fontsparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/firebaseparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/doubleclickparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/domainsparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/dnsparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/androidparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/analyticsparsed
https://raw.githubusercontent.com/nickspaargaren/no-google/master/categories/fiberparsed
```

(Combining those with the main whole filter is useless and not recommended, however, feel free to combine the different smaller filters)

### :warning: Important regex filters not included in blocklist

```
.*[`^.`]l.google.com$
```

<sup>For example tygbrbooefk4.cache.l.google.com</sup>

```
.*[`^.`]googlevideo.com$
```

<sup>For example r14---sn-vgqs7ned.googlevideo.com</sup>

## Youtube Advertisements Regex

```
^r[0123456789]+((-{3})|(.))sn-.{8}.googlevideo.com$
```

NOTE: Youtube advertisements are pretty difficult to block trough DNS, as they mainly use a couple of domains for delivering advertisements, but they may also use those same domains for delivering other types of contents that you might not want to block.

## Regex filters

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

and then, executing it. It should add all of the above regex automatically.

## FAQ

<details>
  <summary>Can I use it with <a href="https://nextdns.io">NextDNS</a>?</summary>
  <p>Yep ! It is available in their selection of domains list, labeled as ¨No Google¨. NextDNS is using the wildcard-domains format, so you will have to manually whitelist some specific services, as it will block everything Google related.</p>
</details>

<details>
  <summary>Can I use it with my other ads/domains blocker program ?</summary>
  <p>Surely! If it does indeed support the host or domains type of filters. Import it manually, or <a href="https://subscribe.adblockplus.org/?location=https://raw.githubusercontent.com/nickspaargaren/no-google/master/google-domains&title=no-google">click on this link</a> if you are using a web browser extension.</p>
</details>

<details>
  <summary>Can I use it with anything other than Pi-hole?</summary>
  <p>Sure thing, the No Google list is declined into multiples formats types, as an host format, domains/urls format and a wildcard format.</p>
</details>

<details>
  <summary>Can I use it with DNS servers that support RPZ (Response Policy Zones)?</summary>
  <p>Yes! We provide an RPZ format that works with BIND, Knot, Unbound, and other DNS servers supporting Response Policy Zones. Simply use:</p>
  <pre>https://raw.githubusercontent.com/nickspaargaren/no-google/master/pihole-google-rpz.txt</pre>
  <p>Configure your DNS server to load this as an RPZ zone file. The format uses QNAME triggers with NXDOMAIN actions to block Google domains and all their subdomains.</p>
</details>

<details>
  <summary>Hum, do you got any mirrors of the list ?</summary>
  <p>Yes indeed, We have a GitLab host mirror of the repo available at this address : https://framagit.org/PoorPocketsMcNewHold/no-google
Note that the main filter is being worked here, so, updates and modifications on the Gitlab source will have to be updated manually.
Otherwise, if you do prefer to use Gitlab, feel free to use it, and even contribute to our list there instead!</p>
</details>

## Development

Run `make` to list all available commands.

### The converter program

#### Data conversion

The program `convert.py` will read `pihole-google.txt` as input file and convert its
content into different output formats. It can be invoked like

```shell
python3 convert.py pihole
python3 convert.py rpz
python3 convert.py unbound
python3 convert.py dnsmasq
```

In order to produce all different output formats, run

```shell
python3 convert.py all
```

#### JSON output

It also can output the data in JSON format:

```shell
python3 convert.py json
```

With this output, and the `jq` program, the data can be filtered and manipulated easily.
In the following section, you can find corresponding examples.

```shell
# Produce list of all category names
python3 convert.py json | jq -r 'keys | .[]'

# Produce list of domains for the `Doubleclick` category only
python3 convert.py json | jq -r '.Doubleclick | .[]'

# Produce list of domains for the `Analytics` and `Doubleclick` categories
python3 convert.py json | jq -r '(.Analytics,.Doubleclick) | .[]'
```

## Can I block the other letters of GAFAM ?

Of course, here’s some filterlists that should help you accomplish that.

**A**pple : https://github.com/c-edw/ios-telemetry, https://github.com/1r2/iosparanoid or https://raw.githubusercontent.com/hagezi/dns-blocklists/main/hosts/native.apple.txt

**F**acebook : https://raw.githubusercontent.com/jmdugan/blocklists/master/corporations/facebook/all, https://raw.githubusercontent.com/anudeepND/blacklist/master/facebook.txt or https://github.com/Bundy01/meta-blocklists

**A**mazon : https://github.com/nickspaargaren/no-amazon

**M**icrosoft : https://raw.githubusercontent.com/jmdugan/blocklists/master/corporations/microsoft/all

[![https://gafam.info](https://raw.githubusercontent.com/nickspaargaren/no-google/master/images/gafam-poster-en-color.png)](https://gafam.info)
