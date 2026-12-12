# doh-wiki-servers

Public DNS-over-HTTPS resolvers
https://github.com/dohduuh/DNS-over-HTTPS

Adjust the `require_*` options in dnscrypt-proxy to filter that list
according to your needs.

To use that list, add this to the `[sources]` section of your
`dnscrypt-proxy.toml` configuration file:

    [sources.'doh-wiki-servers']
    urls = ['https://raw.githubusercontent.com/dohduuh/DNS-over-HTTPS/refs/heads/main/data/doh-servers.md']
    minisign_key = 'RWRB6dGlvqOeI2Dx9yiNxgpcl2HoKwGgiT4ro2jA+h0rIY4lP8Gg5MZK'
    cache_file = 'doh-wiki-servers.md'

--

## 4netguides-d3dde8637e31

4netguides.
block ads, support dot
DNSSEC validation.
DoH URL: https://ns2.4netguides.org/dns-query

sdns://AgEAAAAAAAAADTk0LjE2LjExNy4xMDegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SbnMyLjRuZXRndWlkZXMub3JnCi9kbnMtcXVlcnk

## a47-me-82f51eefeae4

a47.me.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.a47.me/dns-query

sdns://AgEAAAAAAAAADzE5NS4yMDEuMTMxLjE4M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpkbnMuYTQ3Lm1lCi9kbnMtcXVlcnk

## adfilter-9bc3c7affa7c

adfilter.
adblocking, aggregated statistics kept for 30 days. also support dot
DNSSEC validation.
DoH URL: https://per.adfilter.net/dns-query

sdns://AgEAAAAAAAAADTIwMy4yOS4yNDEuNzagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QcGVyLmFkZmlsdGVyLm5ldAovZG5zLXF1ZXJ5

## adfilter-29d89c5c9caa

adfilter.
adblocking, aggregated statistics kept for 30 days. also support dot
DNSSEC validation.
DoH URL: https://adl.adfilter.net/dns-query

sdns://AgEAAAAAAAAADzEwMy4yNDkuMjM4LjEyNKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhBhZGwuYWRmaWx0ZXIubmV0Ci9kbnMtcXVlcnk

## adfreedns-4bb18e437c73

adfreedns.
adblocking. also support dot & doq
DNSSEC validation.
DoH URL: https://adfreedns.top/dns-query

sdns://AgEAAAAAAAAACzg5LjU4LjMuMjUxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWFkZnJlZWRucy50b3AKL2Rucy1xdWVyeQ

## adguard-uncensored-610914c7252b

adguard uncensored.
dnssec enabled and tls 1.3. also support dot & doq
No logging, No filtering, DNSSEC validation.
DoH URL: https://unfiltered.adguard-dns.com/dns-query

sdns://AgcAAAAAAAAADTk0LjE0MC4xNC4xNDEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikadW5maWx0ZXJlZC5hZGd1YXJkLWRucy5jb20KL2Rucy1xdWVyeQ

## adguard-b00d491890ef

adguard.
default provides ad-blocking at dns level, while family protection adds adult site blocking. dnssec enabled and tls 1.3. also support dot & doq
No logging, DNSSEC validation.
DoH URL: https://dns.adguard-dns.com/dns-query

sdns://AgMAAAAAAAAADDk0LjE0MC4xNS4xNSCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KRNkbnMuYWRndWFyZC1kbnMuY29tCi9kbnMtcXVlcnk

## adguard-12c661ef8146

adguard.
default provides ad-blocking at dns level, while family protection adds adult site blocking. dnssec enabled and tls 1.3. also support dot & doq
No logging, DNSSEC validation.
DoH URL: https://family.adguard-dns.com/dns-query

sdns://AgMAAAAAAAAADDk0LjE0MC4xNS4xNiCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KRZmYW1pbHkuYWRndWFyZC1kbnMuY29tCi9kbnMtcXVlcnk

## alekberg-3319a16c2095

alekberg.
No additional information provided.
DNSSEC validation.
DoH URL: https://dnsnl.alekberg.net/dns-query

sdns://AgEAAAAAAAAADTc3LjExMi4yMTUuNjagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zbmwuYWxla2JlcmcubmV0Ci9kbnMtcXVlcnk

## alidns-f69124aa7682

alidns.
also support dot & doq
DNSSEC validation.
DoH URL: https://dns.alidns.com/dns-query

sdns://AgEAAAAAAAAACTIyMy42LjYuNiCY49XlNq8pWM0vfxT3BO9KJ20l4zzWXy5l9eTycnwTMA5kbnMuYWxpZG5zLmNvbQovZG5zLXF1ZXJ5

## andrews-arnold-5a7cf20d792e

andrews & arnold.
no logging (see dns disclaimer), also support dot
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.aa.net.uk/dns-query

sdns://AgcAAAAAAAAADTIxNy4xNjkuMjAuMjOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4NZG5zLmFhLm5ldC51awovZG5zLXF1ZXJ5

## angry-im-92b63ebac4c9

angry.im.
block ads, use cloudflare upstream, opennic
DNSSEC validation.
DoH URL: https://doh.angry.im/dns-query

sdns://AgEAAAAAAAAADTEwNC4yMS40MS4xOTQgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MMZG9oLmFuZ3J5LmltCi9kbnMtcXVlcnk

## anon-no-78dd5841eae9

anon.no.
block ads, use adguard browsing security web service, also support dot & doq
DNSSEC validation.
DoH URL: https://dns.anon.no/dns-query

sdns://AgEAAAAAAAAADzE4NS4yMzEuMTAwLjEwOKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkbnMuYW5vbi5ubwovZG5zLXF1ZXJ5

## applewebkit-dev-baa673f6e9a6

applewebkit.dev.
block ads, use cloudflare upstream, also support dot
DNSSEC validation.
DoH URL: https://dns.applewebkit.dev/dns-query

sdns://AgEAAAAAAAAADjE0Ni41Ni4xMTguMTEyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2Rucy5hcHBsZXdlYmtpdC5kZXYKL2Rucy1xdWVyeQ

## aquilenet-dns-bee246290bfa

aquilenet dns.
non profit isp diy in france. support ipv4+ipv6, dot, uncensored, unfiltered, encrypted, dnssec
No filtering, DNSSEC validation.
DoH URL: https://dns.aquilenet.fr/dns-query

sdns://AgUAAAAAAAAACzQ1LjY3LjgxLjIzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5hcXVpbGVuZXQuZnIKL2Rucy1xdWVyeQ

## arnor-org-fcd0b7c0fe75

arnor.org.
block ads, malware, phishing. support dot, doq & doh3. only logs filtered urls. redirects some urls for privacy. dnssec is enforced. (see dns disclaimer)
DNSSEC validation.
DoH URL: https://nsec.arnor.org/dns-query

sdns://AgEAAAAAAAAADjEwOC42MS4yMDguMTM5IEydboY_AxgW5rpxxxCKnA0JnDTBwlr3xNhUQUqdbFC3Dm5zZWMuYXJub3Iub3JnCi9kbnMtcXVlcnk

## asteri-moon-d04f8d9e03af

asteri moon.
adblocking, also support dot
DNSSEC validation.
DoH URL: https://dns.asterimoon.com/dns-query

sdns://AgEAAAAAAAAADjIwNC4yMTYuMTU0LjgwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEmRucy5hc3Rlcmltb29uLmNvbQovZG5zLXF1ZXJ5

## bazooki-infra-dev-04a7747e8b58

bazooki-infra.dev.
No additional information provided.
DNSSEC validation.
DoH URL: https://bazooki-infra.dev/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4yMDcuMTUzIG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zEWJhem9va2ktaW5mcmEuZGV2Ci9kbnMtcXVlcnk

## beatquantum-e67b9c1ee81f

beatquantum.
no logging, unfiltered, dnssec validated, uk. also support doh3, dot & doq. classical, hybrid (x25519mlkem768) and pure ml-kem key exchange
No logging, No filtering, DNSSEC validation.
DoH URL: https://beatquantum.com/dns-query

sdns://AgcAAAAAAAAADDIwNy4yLjEyMS4zNaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9iZWF0cXVhbnR1bS5jb20KL2Rucy1xdWVyeQ

## belnet-b5644b851b51

belnet.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.belnet.be/dns-query

sdns://AgEAAAAAAAAADjE5My4xOTAuMTgyLjUzIJC8jgsqvR1R5mHwRlhw4ZzrZ2yc7afUyCXBQWGOJFtODWRucy5iZWxuZXQuYmUKL2Rucy1xdWVyeQ

## ben-hocking-40e18c550385

ben hocking.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.bmwhocking.com/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS43NS43NiBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxJkbnMuYm13aG9ja2luZy5jb20KL2Rucy1xdWVyeQ

## bezmezhau-a108b00a59bd

bezmezhau.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.bezmezhau.com/dns-query

sdns://AgEAAAAAAAAADDE0My4yMC42NC41NaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhFkbnMuYmV6bWV6aGF1LmNvbQovZG5zLXF1ZXJ5

## bitservices-4044b8374cbd

bitservices.
adblocking, use cloudflare upstream, also support dot & doq
DNSSEC validation.
DoH URL: https://dns.bitservices.io/dns-query

sdns://AgEAAAAAAAAADTYzLjMyLjIxMi4xNzKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLmJpdHNlcnZpY2VzLmlvCi9kbnMtcXVlcnk

## blue-shield-umbrella-cdf753b7ba78

blue shield umbrella.
also support dot
DNSSEC validation.
DoH URL: https://rfree1.blue-shield.at/dns-query

sdns://AgEAAAAAAAAADTE4NS4yNDIuMTc3LjigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VcmZyZWUxLmJsdWUtc2hpZWxkLmF0Ci9kbnMtcXVlcnk

## blue-shield-umbrella-c1ff84ca8ba8

blue shield umbrella.
also support dot
DNSSEC validation.
DoH URL: https://rfree2.blue-shield.at/dns-query

sdns://AgEAAAAAAAAADTE4NS4yNDIuMTc3LjegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VcmZyZWUyLmJsdWUtc2hpZWxkLmF0Ci9kbnMtcXVlcnk

## brembeck-cloud-8bdadf1ec9f1

brembeck.cloud.
block ads & porn, use adguard browsing security and parental control web service
DNSSEC validation.
DoH URL: https://dns.brembeck.cloud/dns-query

sdns://AgEAAAAAAAAADjE1OS4xOTUuNjIuMTY2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEmRucy5icmVtYmVjay5jbG91ZAovZG5zLXF1ZXJ5

## busold-ws-59bf8aa03bd2

busold.ws.
block ads, also support dot
DNSSEC validation.
DoH URL: https://dns.busold.ws/dns-query

sdns://AgEAAAAAAAAADjkxLjEwNy4yMjMuMjMxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5idXNvbGQud3MKL2Rucy1xdWVyeQ

## canarypwn-1433ec57952c

canarypwn.
use cloudflare upstream
DNSSEC validation.
DoH URL: https://doh.aaaab3n.moe/dns-query-114514

sdns://AgEAAAAAAAAADTE3Mi42Ny4xMzEuNjEgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MPZG9oLmFhYWFiM24ubW9lES9kbnMtcXVlcnktMTE0NTE0

## caspervk-net-f31ef5753226

caspervk.net.
block ads, support dot
DNSSEC validation.
DoH URL: https://dns.caspervk.net/dns-query

sdns://AgEAAAAAAAAACjE1OS42OS40LjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QZG5zLmNhc3BlcnZrLm5ldAovZG5zLXF1ZXJ5

## cert-estonia-cf244594675d

cert estonia.
block phishing, malware, porn & gambling, support dot
DNSSEC validation.
DoH URL: https://dns.cert.ee/dns-query

sdns://AgEAAAAAAAAADTE5NS44MC4xMTkuOTkgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikLZG5zLmNlcnQuZWUKL2Rucy1xdWVyeQ

## chenu-ch-af577a36df97

chenu.ch.
adblocking, support dot
DNSSEC validation.
DoH URL: https://dns.chenu.ch/dns-query

sdns://AgEAAAAAAAAADTg5LjE2OC4zOS4xMDOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4MZG5zLmNoZW51LmNoCi9kbnMtcXVlcnk

## christer-war-n-6036b0308c65

christer warén.
support dot
DNSSEC validation.
DoH URL: https://dns.christerwaren.fi

sdns://AgEAAAAAAAAADTE2NC4xMzIuNy4yNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UZG5zLmNocmlzdGVyd2FyZW4uZmkBLw

## chunghwamc-11d9f371951e

chunghwamc.
block ads, use cloudflare upstream, support dot & doq
DNSSEC validation.
DoH URL: https://dns.chunghwamc.com/dns-query

sdns://AgEAAAAAAAAADDU5LjEyNy4wLjE4NCCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KRJkbnMuY2h1bmdod2FtYy5jb20KL2Rucy1xdWVyeQ

## cira-canadian-shield-family-6858e81051bf

cira canadian shield family.
supports dnssec, dot, keeps dns traffic inside canada. includes protected and private features and blocks pornographic content.
DNSSEC validation.
DoH URL: https://family.canadianshield.cira.ca/dns-query

sdns://AgEAAAAAAAAADjE0OS4xMTIuMTIxLjMwIMlfeyD2_NOf06B6LkQlJCO2NP2-NeHgRdlk3upiYRXLHWZhbWlseS5jYW5hZGlhbnNoaWVsZC5jaXJhLmNhCi9kbnMtcXVlcnk

## cira-canadian-shield-private-98e0f17b0b61

cira canadian shield private.
supports dnssec, dot, keeps dns traffic inside canada. dns resolution service that keeps your dns data private from third-parties.
No filtering, DNSSEC validation.
DoH URL: https://private.canadianshield.cira.ca/dns-query

sdns://AgUAAAAAAAAADjE0OS4xMTIuMTIxLjEwIMlfeyD2_NOf06B6LkQlJCO2NP2-NeHgRdlk3upiYRXLHnByaXZhdGUuY2FuYWRpYW5zaGllbGQuY2lyYS5jYQovZG5zLXF1ZXJ5

## cira-canadian-shield-protected-bdc77da24ca7

cira canadian shield protected.
supports dnssec, dot, keeps dns traffic inside canada. includes private features and adds malware and phishing blocking.
DNSSEC validation.
DoH URL: https://protected.canadianshield.cira.ca/dns-query

sdns://AgEAAAAAAAAADjE0OS4xMTIuMTIxLjIwIMlfeyD2_NOf06B6LkQlJCO2NP2-NeHgRdlk3upiYRXLIHByb3RlY3RlZC5jYW5hZGlhbnNoaWVsZC5jaXJhLmNhCi9kbnMtcXVlcnk

## cisco-umbrella-opendns-89857f00bd24

cisco umbrella (opendns).
dnssec, anycast
DNSSEC validation.
DoH URL: https://doh.opendns.com/dns-query

sdns://AgEAAAAAAAAADDE0Ni4xMTIuNDEuMiAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdg9kb2gub3BlbmRucy5jb20KL2Rucy1xdWVyeQ

## cisco-umbrella-opendns-09b9ff5762c0

cisco umbrella (opendns).
dnssec, anycast
DNSSEC validation.
DoH URL: https://doh.familyshield.opendns.com/dns-query

sdns://AgEAAAAAAAAADDE0Ni4xMTIuNDEuMyAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdhxkb2guZmFtaWx5c2hpZWxkLm9wZW5kbnMuY29tCi9kbnMtcXVlcnk

## cisco-umbrella-opendns-2c672b2ef7bc

cisco umbrella (opendns).
dnssec, anycast
DNSSEC validation.
DoH URL: https://doh.umbrella.com/dns-query

sdns://AgEAAAAAAAAADDE0Ni4xMTIuNDEuNSAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdhBkb2gudW1icmVsbGEuY29tCi9kbnMtcXVlcnk

## cleanbrowsing-cc619eca71be

cleanbrowsing.
anycast doh server with parental control (restricts access to adult content + enforces safe search), support dot
DNSSEC validation.
DoH URL: https://doh.cleanbrowsing.org/doh/family-filter/

sdns://AgEAAAAAAAAADzE4NS4yMjguMTY4LjE2OKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkb2guY2xlYW5icm93c2luZy5vcmcTL2RvaC9mYW1pbHktZmlsdGVyLw

## cleanbrowsing-206067726e83

cleanbrowsing.
anycast doh server with parental control (restricts access to adult content + enforces safe search), support dot
DNSSEC validation.
DoH URL: https://doh.cleanbrowsing.org/doh/adult-filter/

sdns://AgEAAAAAAAAADjE4NS4yMjguMTY4LjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWRvaC5jbGVhbmJyb3dzaW5nLm9yZxIvZG9oL2FkdWx0LWZpbHRlci8

## cleanbrowsing-fdb1b26222d8

cleanbrowsing.
anycast doh server with parental control (restricts access to adult content + enforces safe search), support dot
DNSSEC validation.
DoH URL: https://doh.cleanbrowsing.org/doh/security-filter/

sdns://AgEAAAAAAAAADzE4NS4yMjguMTY4LjE2OKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkb2guY2xlYW5icm93c2luZy5vcmcVL2RvaC9zZWN1cml0eS1maWx0ZXIv

## cleveradmin-297e7e744086

cleveradmin.
adblocking, also support dot & doq
DNSSEC validation.
DoH URL: https://dns1.techniverse.net/dns-query

sdns://AgEAAAAAAAAADzE4NS4yMjguMTM2LjE5MaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhRkbnMxLnRlY2huaXZlcnNlLm5ldAovZG5zLXF1ZXJ5

## cloudflare-4b148f5270d8

cloudflare.
supports both -04 and -13 content-types, also support dot
DNSSEC validation.
DoH URL: https://cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAADjEwNC4xNi4yNDkuMjQ5IA6nlK-P6hX4XP7rn7wfZUocsonR6CZ8SCt094BCVQUUEmNsb3VkZmxhcmUtZG5zLmNvbQovZG5zLXF1ZXJ5

## cloudflare-7e78fadac684

cloudflare.
supports both -04 and -13 content-types, also support dot
DNSSEC validation.
DoH URL: https://mozilla.cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAADDE2Mi4xNTkuNjEuNCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9Govcxptb3ppbGxhLmNsb3VkZmxhcmUtZG5zLmNvbQovZG5zLXF1ZXJ5

## cloudflare-5cf6e60d73e7

cloudflare.
supports both -04 and -13 content-types, also support dot
DNSSEC validation.
DoH URL: https://security.cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAABzEuMC4wLjIgzu7tgeBmqgfkpk3A2PJkJX_qUHoSls4jIPe6RPoOqGcbc2VjdXJpdHkuY2xvdWRmbGFyZS1kbnMuY29tCi9kbnMtcXVlcnk

## cloudflare-bad5856c7f17

cloudflare.
supports both -04 and -13 content-types, also support dot
DNSSEC validation.
DoH URL: https://family.cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAABzEuMC4wLjMgzu7tgeBmqgfkpk3A2PJkJX_qUHoSls4jIPe6RPoOqGcZZmFtaWx5LmNsb3VkZmxhcmUtZG5zLmNvbQovZG5zLXF1ZXJ5

## control-d-unfiltered-37ba190ba0bf

control d unfiltered.
controld is a fully customizable anycast dns service, support dot & doq
No filtering, DNSSEC validation.
DoH URL: https://freedns.controld.com/p0

sdns://AgUAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Aw

## control-d-42c8df0dcf2e

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/p1

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Ax

## control-d-1d81f96fbad0

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/p2

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Ay

## control-d-367da9f4eaca

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/p3

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Az

## control-d-6bfece67c6ef

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/family

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20HL2ZhbWlseQ

## control-d-9e1b8ae64359

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/uncensored

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20LL3VuY2Vuc29yZWQ

## control-d-89dabf540432

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-oisd

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20HL3gtb2lzZA

## control-d-323f6e534e44

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-oisd-basic

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtb2lzZC1iYXNpYw

## control-d-c8b077bb88e7

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-stevenblack

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20OL3gtc3RldmVuYmxhY2s

## control-d-c324b17f2369

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-devdan

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20JL3gtZGV2ZGFu

## control-d-e78d5e14fddc

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-1hosts-mini

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20OL3gtMWhvc3RzLW1pbmk

## control-d-5585d6c21072

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-1hosts-lite

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20OL3gtMWhvc3RzLWxpdGU

## control-d-c2c77f66fb97

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-1hosts-pro

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtMWhvc3RzLXBybw

## control-d-687de1f38e61

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-light

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20PL3gtaGFnZXppLWxpZ2h0

## control-d-fc54dea4995c

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-normal

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20QL3gtaGFnZXppLW5vcm1hbA

## control-d-d67ff8d45d1e

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-pro

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtaGFnZXppLXBybw

## control-d-5b5b870a980a

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-proplus

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20RL3gtaGFnZXppLXByb3BsdXM

## control-d-9ada2ea9f595

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-ultimate

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20SL3gtaGFnZXppLXVsdGltYXRl

## control-d-2316d0c3c011

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-tif

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtaGFnZXppLXRpZg

## control-d-4632c7fdc569

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-goodbyeads

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtZ29vZGJ5ZWFkcw

## control-d-0fb0bd3b4b6a

control d.
controld is a fully customizable anycast dns service that allows you to not only block annoyances like malware, tracking, ads, iot telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support dot & doq
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-adguard

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20KL3gtYWRndWFyZA

## conversoempire-f7334dd39b88

conversoempire.
converso public dns is presented as an encrypted, zero-log resolver with filtering built in.
No logging, DNSSEC validation.
DoH URL: https://dns.conversoempire.tech/dns-query

sdns://AgMAAAAAAAAADjg5LjE2OC4xMDAuMTQ2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuF2Rucy5jb252ZXJzb2VtcGlyZS50ZWNoCi9kbnMtcXVlcnk

## cooldns-usa-e9901ec173e1

cooldns usa.
they filter ads, trackers and known malicious domains using the hagezi lists. we do not offer doh3 or doq. it does not block youtube ads and is not a vpn.
DNSSEC validation.
DoH URL: https://us.dns.cooldns.one/dns-query

sdns://AgEAAAAAAAAADjQzLjE2Ni4xNjUuMjQ4oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEnVzLmRucy5jb29sZG5zLm9uZQovZG5zLXF1ZXJ5

## cooldns-4be09aa11227

cooldns.
they filter ads, trackers and known malicious domains using the hagezi lists. we do not offer doh3 or doq. it does not block youtube ads and is not a vpn.
DNSSEC validation.
DoH URL: https://dns.cooldns.one/dns-query

sdns://AgEAAAAAAAAADjQzLjE1Ni4yNDYuMTAzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2Rucy5jb29sZG5zLm9uZQovZG5zLXF1ZXJ5

## cynthialabs-4440076d552f

cynthialabs.
adblocking
DNSSEC validation.
DoH URL: https://dns.cynthialabs.net/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS40LjIzNCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxNkbnMuY3ludGhpYWxhYnMubmV0Ci9kbnMtcXVlcnk

## cz-nic-0794bf2d38f4

cz.nic.
runs on knot resolver (doh2), supports dnssec, provided by .cz tld operator, support dot
DNSSEC validation.
DoH URL: https://odvr.nic.cz/dns-query

sdns://AgEAAAAAAAAADDE4NS40My4xMzUuMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtvZHZyLm5pYy5jegovZG5zLXF1ZXJ5

## d94-xyz-d9a1f57e7007

d94.xyz.
block ads, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.d94.xyz/dns-query

sdns://AgEAAAAAAAAADjE0NC4yNC4xNDMuMTQ0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuC2Rucy5kOTQueHl6Ci9kbnMtcXVlcnk

## datenquark-de-362274cc28d3

datenquark.de.
block ads, support dot
DNSSEC validation.
DoH URL: https://dns.datenquark.de/dns-query

sdns://AgEAAAAAAAAADjE1Mi41My4xMzAuMTA1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEWRucy5kYXRlbnF1YXJrLmRlCi9kbnMtcXVlcnk

## dev-umbrellagov-20e723042edf

dev-umbrellagov.
support dot
DNSSEC validation.
DoH URL: https://dns.dev-umbrellagov.com/dns-query

sdns://AgEAAAAAAAAADTE4LjI1NC45Ni4xNjcgHP-JjNavbigx81o3DRquVmqh3cpZEVDUa9bmskWQaXYXZG5zLmRldi11bWJyZWxsYWdvdi5jb20KL2Rucy1xdWVyeQ

## digitale-gesellschaft-0b65bff71ab6

digitale gesellschaft.
no query/ip logging, no filtering, qname minimization, tls 1.3, dnssec, dot; https://www.digitale-gesellschaft.ch/dns/
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.digitale-gesellschaft.ch/dns-query

sdns://AgcAAAAAAAAADTE4NS45NS4yMTguNDOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4cZG5zLmRpZ2l0YWxlLWdlc2VsbHNjaGFmdC5jaAovZG5zLXF1ZXJ5

## disconnect-app-0b71500eade7

disconnect.app.
use cloudflare upstream
DNSSEC validation.
DoH URL: https://doh.disconnect.app/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS42NS41MiBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxJkb2guZGlzY29ubmVjdC5hcHAKL2Rucy1xdWVyeQ

## dns-over-tor-16ef265267c1

dns over tor.
No additional information provided.
DNSSEC validation.
DoH URL: https://japan.dnsovertor.cc/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS4zLjIyMSBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxNqYXBhbi5kbnNvdmVydG9yLmNjCi9kbnMtcXVlcnk

## dns-over-tor-df94fc57a54d

dns over tor.
No additional information provided.
DNSSEC validation.
DoH URL: https://chuncheon.dnsovertor.cc/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS4zLjIyMSBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxdjaHVuY2hlb24uZG5zb3ZlcnRvci5jYwovZG5zLXF1ZXJ5

## dns-over-tor-8860bf2b5b98

dns over tor.
No additional information provided.
DNSSEC validation.
DoH URL: https://seoul.dnsovertor.cc/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4xNTMuMTU4IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zE3Nlb3VsLmRuc292ZXJ0b3IuY2MKL2Rucy1xdWVyeQ

## dns-digitalsize-net-0d1ef362db98

dns.digitalsize.net.
a public, non-tracking, non-filtering dns resolver with dnssec enabled, qname minimization and no edns client subnet. supports dot. hosted in germany.
No filtering, DNSSEC validation.
DoH URL: https://dns.digitalsize.net/dns-query

sdns://AgUAAAAAAAAADjk0LjEzMC4xMzUuMjAzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2Rucy5kaWdpdGFsc2l6ZS5uZXQKL2Rucy1xdWVyeQ

## dns-sb-b1b737736879

dns.sb.
dnssec & qname minimization enabled, no logging, also support dot
No logging, DNSSEC validation.
DoH URL: https://doh.dns.sb/dns-query

sdns://AgMAAAAAAAAADjEwNC4xMjguNjIuMTczIGpQYrDReNVW8WOxOxsPGUNdAliCkcx1WJ3-5usRyNXDCmRvaC5kbnMuc2IKL2Rucy1xdWVyeQ

## dns4all-33513ddcb094

dns4all.
non-logging, support dot & doq
No logging, DNSSEC validation.
DoH URL: https://doh.dns4all.eu/dns-query

sdns://AgMAAAAAAAAACTE5NC4wLjUuMyCQvI4LKr0dUeZh8EZYcOGc62dsnO2n1MglwUFhjiRbTg5kb2guZG5zNGFsbC5ldQovZG5zLXF1ZXJ5

## dns4eu-unfiltered-09f464ff06e3

dns4eu unfiltered.
co-funded by eu, run by consortium of companies in eu, anonymized and aggregated logging.
No filtering, DNSSEC validation.
DoH URL: https://unfiltered.joindns4.eu/dns-query

sdns://AgUAAAAAAAAADDg2LjU0LjExLjEwMKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhZ1bmZpbHRlcmVkLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4eu-7c8ca23a956d

dns4eu.
co-funded by eu, run by consortium of companies in eu, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://protective.joindns4.eu/dns-query

sdns://AgEAAAAAAAAADDg2LjU0LjExLjIwMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhZwcm90ZWN0aXZlLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4eu-494c0b2066e8

dns4eu.
co-funded by eu, run by consortium of companies in eu, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://child.joindns4.eu/dns-query

sdns://AgEAAAAAAAAADDg2LjU0LjExLjIxMqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhFjaGlsZC5qb2luZG5zNC5ldQovZG5zLXF1ZXJ5

## dns4eu-7d31d4bb108a

dns4eu.
co-funded by eu, run by consortium of companies in eu, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://noads.joindns4.eu/dns-query

sdns://AgEAAAAAAAAADDg2LjU0LjExLjIxM6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhFub2Fkcy5qb2luZG5zNC5ldQovZG5zLXF1ZXJ5

## dns4eu-269ce33ac037

dns4eu.
co-funded by eu, run by consortium of companies in eu, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://child-noads.joindns4.eu/dns-query

sdns://AgEAAAAAAAAACzg2LjU0LjExLjExoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuF2NoaWxkLW5vYWRzLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4me-b591eac41ed8

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://ca01.dns4me.net

sdns://AgEAAAAAAAAADTk5Ljc5LjE4Mi4xNzCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PY2EwMS5kbnM0bWUubmV0AS8

## dns4me-f81eb2fa324b

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://ca02.dns4me.net

sdns://AgEAAAAAAAAADTE2OS40OC4yNy4xNzmgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PY2EwMi5kbnM0bWUubmV0AS8

## dns4me-2e4a737ba37f

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://us01.dns4me.net

sdns://AgEAAAAAAAAADjU0LjE4Ny4xNDkuMjQwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3VzMDEuZG5zNG1lLm5ldAEv

## dns4me-ba24b36a2dce

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://us02.dns4me.net

sdns://AgEAAAAAAAAADjU0LjE3Mi4xMTAuMTgwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3VzMDIuZG5zNG1lLm5ldAEv

## dns4me-74c41802c1b4

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://sg01.dns4me.net

sdns://AgEAAAAAAAAADjU0LjE2OS4xMTMuMjMxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3NnMDEuZG5zNG1lLm5ldAEv

## dns4me-a88a880d5f30

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://sa01.dns4me.net

sdns://AgEAAAAAAAAADzE2MC4xMTkuMjUzLjIwOaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9zYTAxLmRuczRtZS5uZXQBLw

## dns4me-6b4a4abbc7fa

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://au01.dns4me.net

sdns://AgEAAAAAAAAACjU0Ljc5LjMuMTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PYXUwMS5kbnM0bWUubmV0AS8

## dns4me-216a081cb232

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://uk01.dns4me.net

sdns://AgEAAAAAAAAACzMuMTAuNjUuMTI0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3VrMDEuZG5zNG1lLm5ldAEv

## dns4me-02c01a442359

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://nz01.dns4me.net

sdns://AgEAAAAAAAAADTEwMy42LjIxMi4xMjOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PbnowMS5kbnM0bWUubmV0AS8

## dns4me-6f1e62066d0e

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://ie01.dns4me.net

sdns://AgEAAAAAAAAADTU0Ljc3LjEyNC4yMTOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PaWUwMS5kbnM0bWUubmV0AS8

## dns4me-500a982cc07d

dns4me.
also support dot
DNSSEC validation.
DoH URL: https://de01.dns4me.net

sdns://AgEAAAAAAAAACjUyLjI5LjIuMTegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PZGUwMS5kbnM0bWUubmV0AS8

## dnsdoh-b2a9f2308d48

dnsdoh.
a public resolver on 194.180.189.33. it filters ads, trackers, malware and phishing with four public blocklists, and answers over four encrypted transports.
DNSSEC validation.
DoH URL: https://dnsdoh.art/dns-query

sdns://AgEAAAAAAAAADjE5NC4xODAuMTg5LjMzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCmRuc2RvaC5hcnQKL2Rucy1xdWVyeQ

## dnsforge-de-959b8ab561c9

dnsforge.de.
no logging. support dnssec. hosted in germany, support dot & doq
No logging, DNSSEC validation.
DoH URL: https://dnsforge.de/dns-query

sdns://AgMAAAAAAAAADTkxLjk5LjE1NC4xNzWgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4LZG5zZm9yZ2UuZGUKL2Rucy1xdWVyeQ

## dnsforge-de-8a1c048722d8

dnsforge.de.
no logging. support dnssec. hosted in germany, support dot & doq
No logging, DNSSEC validation.
DoH URL: https://clean.dnsforge.de/dns-query

sdns://AgMAAAAAAAAADDQ5LjEyLjQzLjIwOKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhFjbGVhbi5kbnNmb3JnZS5kZQovZG5zLXF1ZXJ5

## dnsforge-de-15ad4bccdb2b

dnsforge.de.
no logging. support dnssec. hosted in germany, support dot & doq
No logging, DNSSEC validation.
DoH URL: https://hard.dnsforge.de/dns-query

sdns://AgMAAAAAAAAADjg4LjE5OC4xMjIuMTU0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGhhcmQuZG5zZm9yZ2UuZGUKL2Rucy1xdWVyeQ

## dnsguard-1b755744da34

dnsguard.
adblocking, support dot
DNSSEC validation.
DoH URL: https://dns.dnsguard.pub/dns-query

sdns://AgEAAAAAAAAADjYyLjE5Mi4xNTMuMjQzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5kbnNndWFyZC5wdWIKL2Rucy1xdWVyeQ

## dnshome-de-a90ba34205b4

dnshome.de.
supports doh/doh3 dot/doq and dnscrypt, no logging, no blocking
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.dnshome.de/dns-query

sdns://AgcAAAAAAAAADDQ1Ljg2LjEyNS41OKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kbnMuZG5zaG9tZS5kZQovZG5zLXF1ZXJ5

## dnslow-me-cb2a86906b16

dnslow.me.
a protective dns that blocks ads, malware, trackers, phishing and newly registered domains. randomly forward requests to different upstreams for enhanced privacy. support dot
DNSSEC validation.
DoH URL: https://dnslow.me/dns-query

sdns://AgEAAAAAAAAADTUyLjI0Ni4xODIuNTCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4JZG5zbG93Lm1lCi9kbnMtcXVlcnk

## dnspod-e8c83aa579d1

dnspod.
operated by tencent cloud, support dot
DNSSEC validation.
DoH URL: https://dns.pub/dns-query

sdns://AgEAAAAAAAAACjEuMTIuMTIuMTIg70X2EwKcn4OwP4Dk17B3ZSDCHDUuhtfKX2Yj56FgAr8HZG5zLnB1YgovZG5zLXF1ZXJ5

## doh-beauty-67009c9dac4f

doh.beauty.
No additional information provided.
DNSSEC validation.
DoH URL: https://doh.beauty

sdns://AgEAAAAAAAAADDM4LjI0NC4wLjE0NCD6FZeNKdZtjheTM0R4As184g4uTh98W5hVNgufwCLevgpkb2guYmVhdXR5AS8

## doh-best-31a377b09872

doh.best.
No additional information provided.
DNSSEC validation.
DoH URL: https://doh.best/dns-query

sdns://AgEAAAAAAAAADjM1LjIwNi4yNDAuMTExoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCGRvaC5iZXN0Ci9kbnMtcXVlcnk

## doh-buzz-ef656ad873de

doh.buzz.
No additional information provided.
DNSSEC validation.
DoH URL: https://doh.buzz/dns-query

sdns://AgEAAAAAAAAADDM4LjI0NC4wLjE0NCD6FZeNKdZtjheTM0R4As184g4uTh98W5hVNgufwCLevghkb2guYnV6egovZG5zLXF1ZXJ5

## doh-haus-4eeb48e077f7

doh.haus.
No additional information provided.
DNSSEC validation.
DoH URL: https://doh.haus/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4xNDIuMTk2IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zCGRvaC5oYXVzCi9kbnMtcXVlcnk

## doh-lv-9136f7ef871b

doh.lv.
No additional information provided.
DNSSEC validation.
DoH URL: https://doh.lv/dns-query

sdns://AgEAAAAAAAAADTkxLjE5OC4xNTYuMjAg-hWXjSnWbY4XkzNEeALNfOIOLk4ffFuYVTYLn8Ai3r4GZG9oLmx2Ci9kbnMtcXVlcnk

## domreg-lt-2f9804565e8e

domreg.lt.
block porn & gambling, support dot
DNSSEC validation.
DoH URL: https://doh.domreg.lt/dns-query

sdns://AgEAAAAAAAAADDkxLjIwNy4xNTUuMSCQvI4LKr0dUeZh8EZYcOGc62dsnO2n1MglwUFhjiRbTg1kb2guZG9tcmVnLmx0Ci9kbnMtcXVlcnk

## dremaxx-no-adult-e2bc73b62efc

dremaxx no-adult.
adult content blocking
DNSSEC validation.
DoH URL: https://family.dns.dremaxx.com/dns-query

sdns://AgEAAAAAAAAACjYyLjMuNTAuNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4WZmFtaWx5LmRucy5kcmVtYXh4LmNvbQovZG5zLXF1ZXJ5

## dremaxx-bbec782ba7eb

dremaxx.
non-filtering
No filtering, DNSSEC validation.
DoH URL: https://open.dns.dremaxx.com/dns-query

sdns://AgUAAAAAAAAADjE4NS4xMjEuMTY5LjQ3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFG9wZW4uZG5zLmRyZW1heHguY29tCi9kbnMtcXVlcnk

## dshubham-xyz-fd9b8cfb72eb

dshubham.xyz.
block ads, support dot & doq
DNSSEC validation.
DoH URL: https://agh.dshubham.xyz/dns-query

sdns://AgEAAAAAAAAADzE1NS4yNDguMjQwLjE3M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhBhZ2guZHNodWJoYW0ueHl6Ci9kbnMtcXVlcnk

## dukun-de-d925df810512

dukun.de.
support dot
DNSSEC validation.
DoH URL: https://dukun.de/dns-query

sdns://AgEAAAAAAAAADTE4OC42OC41MC4yMTWgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4IZHVrdW4uZGUKL2Rucy1xdWVyeQ

## dur-hre-de-0bdd1b79aadb

duröhre.de.
No additional information provided.
DNSSEC validation.
DoH URL: https://xn--durhre-yxa.de/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4xNTIuMTAyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEXhuLS1kdXJocmUteXhhLmRlCi9kbnMtcXVlcnk

## easy-hns-99a915b4c2db

easy hns.
support dot, also resolve handshake domains
DNSSEC validation.
DoH URL: https://dns.easyhns.com/dns-query

sdns://AgEAAAAAAAAACTUxLjI0LjcuMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9kbnMuZWFzeWhucy5jb20KL2Rucy1xdWVyeQ

## ekinao-fba97ca2f058

ekinao.
no logging, dnssec, no filter
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.ekinao.com/dns-query

sdns://AgcAAAAAAAAADTE2NC43MC4xMTQuNTGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLmVraW5hby5jb20KL2Rucy1xdWVyeQ

## elemental-software-20b8540514c0

elemental software.
support dot
DNSSEC validation.
DoH URL: https://dns.elemental.software/dns-query

sdns://AgEAAAAAAAAADDQ1LjMzLjYwLjExOaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhZkbnMuZWxlbWVudGFsLnNvZnR3YXJlCi9kbnMtcXVlcnk

## envs-net-6496d1b14dda

envs.net.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.envs.net/dns-query

sdns://AgEAAAAAAAAADjE1Ny4xODAuMTUuMjE0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDGRucy5lbnZzLm5ldAovZG5zLXF1ZXJ5

## faked-org-c81b19163390

faked.org.
block ads, support dot & doq
DNSSEC validation.
DoH URL: https://dns.faked.org/dns-query

sdns://AgEAAAAAAAAADjg3LjEyOC4xMTEuMTkwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5mYWtlZC5vcmcKL2Rucy1xdWVyeQ

## familiamv-net-092878f00941

familiamv.net.
adblocking, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dnsvps.familiamv.net/dns-query

sdns://AgEAAAAAAAAADTE0My40Ny41MS4yMTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UZG5zdnBzLmZhbWlsaWFtdi5uZXQKL2Rucy1xdWVyeQ

## fancyorg-at-d6280dd1bc5b

fancyorg.at.
block ads
DNSSEC validation.
DoH URL: https://dns.fancyorg.at/dns-query

sdns://AgEAAAAAAAAADjE4NS42OS4xNjEuMTIyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2Rucy5mYW5jeW9yZy5hdAovZG5zLXF1ZXJ5

## farshidhakimy-de-fe9ecc251d37

farshidhakimy.de.
block ads, use adguard browsing security web service, support dot
DNSSEC validation.
DoH URL: https://dns.farshidhakimy.de/dns-query

sdns://AgEAAAAAAAAADDg5LjU3LjQ1LjIwNqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhRkbnMuZmFyc2hpZGhha2lteS5kZQovZG5zLXF1ZXJ5

## fdn-french-data-network-5153d3bb8abf

fdn - french data network.
no log, no filter, dnssec, dot … (more informations in french)
No logging, No filtering, DNSSEC validation.
DoH URL: https://ns0.fdn.fr/dns-query

sdns://AgcAAAAAAAAADDgwLjY3LjE2OS4xMqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpuczAuZmRuLmZyCi9kbnMtcXVlcnk

## fdn-french-data-network-62d72f6f4240

fdn - french data network.
no log, no filter, dnssec, dot … (more informations in french)
No logging, No filtering, DNSSEC validation.
DoH URL: https://ns1.fdn.fr/dns-query

sdns://AgcAAAAAAAAADDgwLjY3LjE2OS40MKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpuczEuZmRuLmZyCi9kbnMtcXVlcnk

## feroz-6984c28a404b

feroz.
use cloudflare upstream
DNSSEC validation.
DoH URL: https://doh.li/dns-query

sdns://AgEAAAAAAAAADjE1OS42OS4xNTQuMjA3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuBmRvaC5saQovZG5zLXF1ZXJ5

## ffmuc-net-abb2f0ed67d6

ffmuc.net.
doh & dot server of freifunk münchen. no logging, no filter, dnssec, opennic, own recursion. more in our wiki
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh.ffmuc.net/dns-query

sdns://AgcAAAAAAAAADjE4NS4xNTAuOTkuMjU1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRvaC5mZm11Yy5uZXQKL2Rucy1xdWVyeQ

## floriantinney-de-e5f859afc4b5

floriantinney.de.
use adguard browsing security web service, support dot
DNSSEC validation.
DoH URL: https://dns.floriantinney.de/dns-query

sdns://AgEAAAAAAAAADTE5NC45Ny4xNTcuMjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UZG5zLmZsb3JpYW50aW5uZXkuZGUKL2Rucy1xdWVyeQ

## foundation-for-applied-privacy-80eb354a4144

foundation for applied privacy.
no query/ip logging, no filtering, qname minimization, no edns client subnet, tls 1.3, dnssec, rfc7706, rfc8198, dot
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh.applied-privacy.net/query

sdns://AgcAAAAAAAAADTE0Ni4yNTUuNTYuOTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4XZG9oLmFwcGxpZWQtcHJpdmFjeS5uZXQGL3F1ZXJ5

## furrix-vix-1d5c3e25613a

furrix vix.
opennic compatible with support for dot and doh. small community project providing two name servers over ipv4/ipv6. hosted in kansas city, mo, us. used to be operated by marbled fennec networks.
DNSSEC validation.
DoH URL: https://dns.furrix.zone/dns-query

sdns://AgEAAAAAAAAADzE3My4yMDguMjEyLjIwNaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9kbnMuZnVycml4LnpvbmUKL2Rucy1xdWVyeQ

## futadns-757159b2df59

futadns.
block ads, support dot through dot.futa.gg
DNSSEC validation.
DoH URL: https://doh.futa.gg/dns-query

sdns://AgEAAAAAAAAADTEwNC4xOC4yMC4xMzUgalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMLZG9oLmZ1dGEuZ2cKL2Rucy1xdWVyeQ

## gamban-d34b565c6ec3

gamban.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.gamban.com/dns-query

sdns://AgEAAAAAAAAADDEwNC4xOC45LjE5M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kbnMuZ2FtYmFuLmNvbQovZG5zLXF1ZXJ5

## google-b8f334f0e0a1

google.
full rfc 8484 support, edns, dnssec, no filtering, support dot
No filtering, DNSSEC validation.
DoH URL: https://dns.google/dns-query

sdns://AgUAAAAAAAAABzguOC44LjggbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MKZG5zLmdvb2dsZQovZG5zLXF1ZXJ5

## google-28158749b4bc

google.
full rfc 8484 support, edns, dnssec, no filtering, support dot
No filtering, DNSSEC validation.
DoH URL: https://8888.google/dns-query

sdns://AgUAAAAAAAAABzguOC44LjggbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MLODg4OC5nb29nbGUKL2Rucy1xdWVyeQ

## google-b9082e6d7145

google.
full rfc 8484 support, edns, dnssec, no filtering, support dot
No filtering, DNSSEC validation.
DoH URL: https://8.8.8.8/dns-query

sdns://AgUAAAAAAAAABzguOC44LjggalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMHOC44LjguOAovZG5zLXF1ZXJ5

## guardio-a99ceb35e771

guardio.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.guard.io/dns-query

sdns://AgEAAAAAAAAADTM1LjI0NC4yMzUuODEgalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMMZG5zLmd1YXJkLmlvCi9kbnMtcXVlcnk

## hafnova-84b576fd6e5b

hafnova.
No additional information provided.
DNSSEC validation.
DoH URL: https://secure.hafnova.com/dns-query

sdns://AgEAAAAAAAAACzUuMTM1Ljk2LjM2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEnNlY3VyZS5oYWZub3ZhLmNvbQovZG5zLXF1ZXJ5

## hagezi-dns-5f57486c85b7

hagezi dns.
free, non-commercial eu public dns servers with security filtering
DNSSEC validation.
DoH URL: https://root.hagezi.org/dns-query

sdns://AgEAAAAAAAAADjE4OC4zNC4xNjEuMjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3Jvb3QuaGFnZXppLm9yZwovZG5zLXF1ZXJ5

## hagezi-dns-e7ea2d1445d9

hagezi dns.
free, non-commercial eu public dns servers with security filtering
DNSSEC validation.
DoH URL: https://wurzn.hagezi.org/dns-query

sdns://AgEAAAAAAAAADTE1OS42OS4xNTUuOTSgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4Qd3Vyem4uaGFnZXppLm9yZwovZG5zLXF1ZXJ5

## hagezi-dns-45698028d75f

hagezi dns.
free, non-commercial eu public dns servers with security filtering
DNSSEC validation.
DoH URL: https://juuri.hagezi.org/dns-query

sdns://AgEAAAAAAAAADTk1LjIxNy4xNjMuMTegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QanV1cmkuaGFnZXppLm9yZwovZG5zLXF1ZXJ5

## hagezi-dns-af881257963f

hagezi dns.
free, non-commercial eu public dns servers with security filtering
DNSSEC validation.
DoH URL: https://ctif.hagezi.org/dns-query

sdns://AgEAAAAAAAAADDE2Mi41NS41OC40MKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9jdGlmLmhhZ2V6aS5vcmcKL2Rucy1xdWVyeQ

## hakase-bde2086311f2

hakase.
block ads
DNSSEC validation.
DoH URL: https://dns.haka.se/dns-query

sdns://AgEAAAAAAAAADTY0LjExMC44Ni4xODggalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMLZG5zLmhha2Euc2UKL2Rucy1xdWVyeQ

## hostuxdns-standard-cc29932bfc5c

hostuxdns standard.
run by hostux. dnssec, no edns client-subnet, dns queries never written to disk, http/2 and http/3, also dot and doq, hosted in luxembourg.
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.hostux.net/dns-query

sdns://AgcAAAAAAAAADjQ2LjIyNi4xMDguMTczoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5ob3N0dXgubmV0Ci9kbnMtcXVlcnk

## hostuxdns-e44961aa59b6

hostuxdns.
run by hostux. dnssec, no edns client-subnet, dns queries never written to disk, http/2 and http/3, also dot and doq, custom profiles from 30 blocklists, hosted in luxembourg.
No logging, DNSSEC validation.
DoH URL: https://dns.hostux.net/ads

sdns://AgMAAAAAAAAADjQ2LjIyNi4xMDguMTczoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5ob3N0dXgubmV0BC9hZHM

## hostuxdns-c3fe9ca6b11d

hostuxdns.
run by hostux. dnssec, no edns client-subnet, dns queries never written to disk, http/2 and http/3, also dot and doq, custom profiles from 30 blocklists, hosted in luxembourg.
No logging, DNSSEC validation.
DoH URL: https://dns.hostux.net/family

sdns://AgMAAAAAAAAADTQ2LjIyNi4xMDkuODKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLmhvc3R1eC5uZXQHL2ZhbWlseQ

## hostuxdns-6fa63776a945

hostuxdns.
run by hostux. dnssec, no edns client-subnet, dns queries never written to disk, http/2 and http/3, also dot and doq, custom profiles from 30 blocklists, hosted in luxembourg.
No logging, DNSSEC validation.
DoH URL: https://dns.hostux.net/strict

sdns://AgMAAAAAAAAADTQ2LjIyNi4xMDkuODKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLmhvc3R1eC5uZXQHL3N0cmljdA

## huque-1e2e80d0a4d2

huque.
support dot
DNSSEC validation.
DoH URL: https://doth.huque.com/dns-query

sdns://AgEAAAAAAAAADDU0LjkwLjIzMi42OaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kb3RoLmh1cXVlLmNvbQovZG5zLXF1ZXJ5

## in-berlin-8d89063445f2

in-berlin.
support dot
DNSSEC validation.
DoH URL: https://dns1.in-berlin.de/dns-query

sdns://AgEAAAAAAAAADTE5Mi4xMDkuNDIuNDGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RZG5zMS5pbi1iZXJsaW4uZGUKL2Rucy1xdWVyeQ

## in-berlin-fafd4ee6a3fe

in-berlin.
support dot
DNSSEC validation.
DoH URL: https://dns2.in-berlin.de/dns-query

sdns://AgEAAAAAAAAADTE5Mi4xMDkuNDIuNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RZG5zMi5pbi1iZXJsaW4uZGUKL2Rucy1xdWVyeQ

## inforlogia-9792371bfbfe

inforlogia.
block ads, use cloudflare upstream, support dot & doq
DNSSEC validation.
DoH URL: https://dns.inforlogia.com/dns-query

sdns://AgEAAAAAAAAADTE1Mi43MC4yMTguNTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLmluZm9ybG9naWEuY29tCi9kbnMtcXVlcnk

## internet-initiative-japan-e720716ea24e

internet initiative japan.
planned to run until march 2027, support dot
DNSSEC validation.
DoH URL: https://public.dns.iij.jp/dns-query

sdns://AgEAAAAAAAAACjEwMy4yLjU3LjWgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RcHVibGljLmRucy5paWouanAKL2Rucy1xdWVyeQ

## kapite-in-93166c490ff1

kapite.in.
block ads & gambling, use cloudflare upstream with malware filtering and adguard browsing security web service, support dot & doq
DNSSEC validation.
DoH URL: https://dns.kapite.in/dns-query

sdns://AgEAAAAAAAAADjE1Mi41My4xMzAuMjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5rYXBpdGUuaW4KL2Rucy1xdWVyeQ

## kernel-error-16f71f065076

kernel error.
dnssec-validating, support dot & doq, privacy-policy
DNSSEC validation.
DoH URL: https://dns.kernel-error.de/dns-query

sdns://AgEAAAAAAAAADjM3LjEyMC4xODMuMjIwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2Rucy5rZXJuZWwtZXJyb3IuZGUKL2Rucy1xdWVyeQ

## kescher-12b81056e506

kescher.
dnssec-validating, support dot & doq
DNSSEC validation.
DoH URL: https://dns.kescher.at/dns-query

sdns://AgEAAAAAAAAADjQ1LjEyOS4xODEuMTY0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5rZXNjaGVyLmF0Ci9kbnMtcXVlcnk

## koala-8100f02880aa

koala.
adblocking, support dot
DNSSEC validation.
DoH URL: https://dns.koala.us.to/dns-query

sdns://AgEAAAAAAAAADjE2OC4xMzguMTk4LjE0IPoVl40p1m2OF5MzRHgCzXziDi5OH3xbmFU2C5_AIt6-D2Rucy5rb2FsYS51cy50bwovZG5zLXF1ZXJ5

## kosan-ce11c98dc1d7

kosan.
block ads
DNSSEC validation.
DoH URL: https://dns.kosan.moe/dns-query

sdns://AgEAAAAAAAAADTEwNC4yMS40My4xODggbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MNZG5zLmtvc2FuLm1vZQovZG5zLXF1ZXJ5

## krctech-dev-f774c640657e

krctech.dev.
block ads, use cloudflare upstream, support dot & doq
DNSSEC validation.
DoH URL: https://adblock.krctech.dev/dns-query

sdns://AgEAAAAAAAAACzEzOS45OS40NC4zoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2FkYmxvY2sua3JjdGVjaC5kZXYKL2Rucy1xdWVyeQ

## l337-site-cbdffc99ae07

l337.site.
block ads, support dot & doq
DNSSEC validation.
DoH URL: https://dns.l337.site/dns-query

sdns://AgEAAAAAAAAADjE4NS4xOTUuNjkuMTI2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5sMzM3LnNpdGUKL2Rucy1xdWVyeQ

## la-contre-voie-e4809db745c1

la contre-voie.
supports dnssec and ipv6, not logging queries' content, uses unbound. commits for net neutrality, hosted in france.
No logging, DNSSEC validation.
DoH URL: https://doh.lacontrevoie.fr/dns-query

sdns://AgMAAAAAAAAADDE3OC4xMDUuMTYuNqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhNkb2gubGFjb250cmV2b2llLmZyCi9kbnMtcXVlcnk

## ledns-2d6486a5ef00

ledns.
support dot & doq
DNSSEC validation.
DoH URL: https://ledns.eu/dns-query

sdns://AgEAAAAAAAAACzUxLjc1Ljk2LjgyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCGxlZG5zLmV1Ci9kbnMtcXVlcnk

## liberador-net-a9cdd359ff7a

liberador.net.
support dot
DNSSEC validation.
DoH URL: https://dns.liberador.net

sdns://AgEAAAAAAAAADTUxLjkxLjE5Mi4yNTGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RZG5zLmxpYmVyYWRvci5uZXQBLw

## libredns-non-filtering-d45e5485ac29

libredns non-filtering.
non-logging, opennic, support dot
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh.libredns.gr/dns-query

sdns://AgcAAAAAAAAADjExNi4yMDIuMTc2LjI2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2RvaC5saWJyZWRucy5ncgovZG5zLXF1ZXJ5

## libredns-8f722cba5fed

libredns.
non-logging, opennic, support dot
No logging, DNSSEC validation.
DoH URL: https://doh.libredns.gr/noads

sdns://AgMAAAAAAAAADjExNi4yMDIuMTc2LjI2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2RvaC5saWJyZWRucy5ncgYvbm9hZHM

## loadlow-me-a9d49f3283dd

loadlow.me.
No additional information provided.
DNSSEC validation.
DoH URL: https://loadlow.me/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS42NS41OCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9Govcwpsb2FkbG93Lm1lCi9kbnMtcXVlcnk

## lobbygod-3f021d01938f

lobbygod.
support dot
DNSSEC validation.
DoH URL: https://dns.lobbygod.com/dns-query

sdns://AgEAAAAAAAAADTE1LjE5Ny4yMzguNjCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QZG5zLmxvYmJ5Z29kLmNvbQovZG5zLXF1ZXJ5

## luma-medien-ad1c3e84a317

luma medien.
block ads, use adguard browsing security web service, support dot & doq
DNSSEC validation.
DoH URL: https://dns.luma-medien.com/dns-query

sdns://AgEAAAAAAAAADDg4Ljk5LjE0Mi44N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhNkbnMubHVtYS1tZWRpZW4uY29tCi9kbnMtcXVlcnk

## marasov-id-88190dba8838

marasov.id.
block ads, use cloudflare upstream
DNSSEC validation.
DoH URL: https://dns.marasov.id/dns-query

sdns://AgEAAAAAAAAADjIxNi4xMDguMjM0LjQ4oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5tYXJhc292LmlkCi9kbnMtcXVlcnk

## masters-of-cloud-498ba28a8c33

masters of cloud.
opennic, support dot
DNSSEC validation.
DoH URL: https://masters-of-cloud.de/dns-query

sdns://AgEAAAAAAAAADTE1Mi41My4xMTkuNzagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4TbWFzdGVycy1vZi1jbG91ZC5kZQovZG5zLXF1ZXJ5

## mateo-ovh-05f8fcbae204

mateo.ovh.
block ads & porn, use cloudflare upstream, adguard browsing security web service, support dot & doq
DNSSEC validation.
DoH URL: https://dns.mateo.ovh/dns-query

sdns://AgEAAAAAAAAADjIxNy4xNTQuOTkuMTAxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5tYXRlby5vdmgKL2Rucy1xdWVyeQ

## mayx-c0414ed4af1d

mayx.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.mayx.eu.org/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4yMTcuMTE5oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2Rucy5tYXl4LmV1Lm9yZwovZG5zLXF1ZXJ5

## meddy94-de-578793ec9a1f

meddy94.de.
adblocking, support dot
DNSSEC validation.
DoH URL: https://adguard.meddy94.de/dns-query

sdns://AgEAAAAAAAAADTEzMC42MS4yNC4xNjCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SYWRndWFyZC5tZWRkeTk0LmRlCi9kbnMtcXVlcnk

## mmmalia-com-18657e083aa3

mmmalia.com.
block ads & porn, use adguard parental control web service
DNSSEC validation.
DoH URL: https://doh.mmmalia.com/dns-query

sdns://AgEAAAAAAAAADTg4LjExMi4zNC4yMDGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PZG9oLm1tbWFsaWEuY29tCi9kbnMtcXVlcnk

## mydns-network-uncensored-c1046319ca8d

mydns.network uncensored.
public doh server powered by cloudflare workers. uniquely disguises your queries by relaying queries your behalf to upstream doh servers with no ip address information.
No filtering, DNSSEC validation.
DoH URL: https://freedom.mydns.network/dns-query

sdns://AgUAAAAAAAAADjE3Mi42NS4xNTYuMjMyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWZyZWVkb20ubXlkbnMubmV0d29yawovZG5zLXF1ZXJ5

## mydns-network-ccbe6836e749

mydns.network.
public doh server powered by cloudflare workers. uniquely disguises your queries by relaying queries your behalf to upstream doh servers with no ip address information. open source, deploy your own instance at any time! also support dot
DNSSEC validation.
DoH URL: https://paranoia.mydns.network/dns-query

sdns://AgEAAAAAAAAADjE3Mi42NS4xMzIuMjU0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFnBhcmFub2lhLm15ZG5zLm5ldHdvcmsKL2Rucy1xdWVyeQ

## mydns-network-1e6cfc126569

mydns.network.
public doh server powered by cloudflare workers. uniquely disguises your queries by relaying queries your behalf to upstream doh servers with no ip address information. open source, deploy your own instance at any time! also support dot
DNSSEC validation.
DoH URL: https://adblock.mydns.network/dns-query

sdns://AgEAAAAAAAAADjE3Mi42NS4xMzUuMTg3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWFkYmxvY2subXlkbnMubmV0d29yawovZG5zLXF1ZXJ5

## mydns-network-8ce80d78176e

mydns.network.
public doh server powered by cloudflare workers. uniquely disguises your queries by relaying queries your behalf to upstream doh servers with no ip address information. open source, deploy your own instance at any time! also support dot
DNSSEC validation.
DoH URL: https://family.mydns.network/dns-query

sdns://AgEAAAAAAAAADjE3Mi42NS4xMzMuMTcyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFGZhbWlseS5teWRucy5uZXR3b3JrCi9kbnMtcXVlcnk

## mzj-technology-86a13ab367d6

mzj technology.
support dot
DNSSEC validation.
DoH URL: https://dns.mzjtechnology.com/dns-query

sdns://AgEAAAAAAAAADDQ1Ljc5LjE3LjEwM6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkbnMubXpqdGVjaG5vbG9neS5jb20KL2Rucy1xdWVyeQ

## nashkan-net-2ad178c47461

nashkan.net.
block ads, use cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ae-fuj-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADTk1LjE3NC42OC4yNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWUtZnVqLXctcC0xLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## nashkan-net-c6cb3dbb510f

nashkan.net.
block ads, use cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ae-fuj-w-p-2.nashkan.net/dns-query

sdns://AgEAAAAAAAAADTk1LjE3NC42OC4xNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWUtZnVqLXctcC0yLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## nashkan-net-e0225f48d999

nashkan.net.
block ads, use cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ae-fuj-w-p-3.nashkan.net/dns-query

sdns://AgEAAAAAAAAADDk1LjE3NC42OC43M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhhhZS1mdWotdy1wLTMubmFzaGthbi5uZXQKL2Rucy1xdWVyeQ

## nashkan-net-5a03658173fa

nashkan.net.
block ads, use cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ro-buc-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADjE5My4xNDIuNTguMTc5oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuGHJvLWJ1Yy13LXAtMS5uYXNoa2FuLm5ldAovZG5zLXF1ZXJ5

## neeb-it-e75013182dc5

neeb.it.
block ads, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.neeb.it/dns-query

sdns://AgEAAAAAAAAADjE4NS4xNTYuMjA1LjIwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuC2Rucy5uZWViLml0Ci9kbnMtcXVlcnk

## nextdns-b560bbaafa10

nextdns.
the first cloud-based private dns service that gives you full control over what is allowed and what is blocked on the internet. 300,000 domain resolution per month is free with non-filtering afterward until the end of the month. granular dashboard, each account can create multiple configurations, which can be used for multiple devices with prefixes to track activities on the dashboard. create a config id, support dot & doq
No filtering, DNSSEC validation.
DoH URL: https://dns.nextdns.io

sdns://AgUAAAAAAAAADTE5OS4xMTkuNjUuOTQgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikOZG5zLm5leHRkbnMuaW8BLw

## nick-slowinski-841f72a97af5

nick slowinski.
block ads
DNSSEC validation.
DoH URL: https://dns.nick-slowinski.de/dns-query

sdns://AgEAAAAAAAAADTEyOC4xNDAuODkuNzOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VZG5zLm5pY2stc2xvd2luc2tpLmRlCi9kbnMtcXVlcnk

## nicolas-dorriere-204bf9cc81f5

nicolas dorriere.
dilution upstreams adguard home - dilution 10 upstreams - load-balancing mode - self-hosted in france - adblock (5 lists) - dnssec - no filter - no logging - cache - dns request ~90ms
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh-dilution-to-upstreams-adguardhome.nicolas-dorriere.fr/dns-query

sdns://AgcAAAAAAAAADTkwLjQ2LjIwNi4yNDigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy45ZG9oLWRpbHV0aW9uLXRvLXVwc3RyZWFtcy1hZGd1YXJkaG9tZS5uaWNvbGFzLWRvcnJpZXJlLmZyCi9kbnMtcXVlcnk

## njalla-ef392e77d3a8

njalla.
non logging, based in sweden
No logging, DNSSEC validation.
DoH URL: https://dns.njal.la/dns-query

sdns://AgMAAAAAAAAADDk1LjIxNS4xOS41M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkbnMubmphbC5sYQovZG5zLXF1ZXJ5

## novg-net-10500085154b

novg.net.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.novg.net/dns-query

sdns://AgEAAAAAAAAADTUxLjE1OC4xNDcuOTKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4MZG5zLm5vdmcubmV0Ci9kbnMtcXVlcnk

## null31-57a150af69c2

null31.
based in brazil / doh-server (nginx - unbound) / dot-server (unbound) / dnssec / qname minimization / uncensored / no logging, no ecs, hosted on oracle cloud vps by null31, support dot
No logging, No filtering, DNSSEC validation.
DoH URL: https://ibuki.cgnat.net/dns-query

sdns://AgcAAAAAAAAADjE0NC4yMi4yNDcuMjE5oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2lidWtpLmNnbmF0Lm5ldAovZG5zLXF1ZXJ5

## omada-982beff41641

omada.
adblocking, also support dot
DNSSEC validation.
DoH URL: https://dns.omada.cafe/dns-query

sdns://AgEAAAAAAAAADTEwNC4yMDQuNjkuODSgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLm9tYWRhLmNhZmUKL2Rucy1xdWVyeQ

## openbld-net-c7a9121b7809

openbld.net.
block ads, malicious. support dot, doh - http/2, tlsv1.3. without dns leaks. use own upstreams and update services.
DNSSEC validation.
DoH URL: https://ada.openbld.net/dns-query

sdns://AgEAAAAAAAAADzEwNC4xNjcuMTk5LjEzNSCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KQ9hZGEub3BlbmJsZC5uZXQKL2Rucy1xdWVyeQ

## openloop-6a78ae29fcfd

openloop.
block ads, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://ag.apollohct.com/dns-query

sdns://AgEAAAAAAAAADTE0MC44My42My4xMDigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QYWcuYXBvbGxvaGN0LmNvbQovZG5zLXF1ZXJ5

## paesadns-95415b112e14

paesadns.
adblocking, non-logging, use cloudflare upstream with malware filtering
No logging, DNSSEC validation.
DoH URL: https://dns.paesa.es/dns-query

sdns://AgMAAAAAAAAADDEwNC4yMS4zMi4zNSBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcwxkbnMucGFlc2EuZXMKL2Rucy1xdWVyeQ

## paulo-160af8aa7c17

paulo.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.paulo.nom.za/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS43My4zMCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxBkbnMucGF1bG8ubm9tLnphCi9kbnMtcXVlcnk

## pavol-decky-17f62bf00d4a

pavol decky.
block ads, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.decky.eu/dns-query

sdns://AgEAAAAAAAAADjExNi4yMDIuOTguMTc3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDGRucy5kZWNreS5ldQovZG5zLXF1ZXJ5

## plan9-dns-d4314c2e18a0

plan9-dns.
No additional information provided.
DNSSEC validation.
DoH URL: https://kronos.plan9-dns.com/dns-query

sdns://AgEAAAAAAAAADTIwNy4yNDYuODcuOTYgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUa3Jvbm9zLnBsYW45LWRucy5jb20KL2Rucy1xdWVyeQ

## plan9-dns-3ed0f38368f3

plan9-dns.
No additional information provided.
DNSSEC validation.
DoH URL: https://helios.plan9-dns.com/dns-query

sdns://AgEAAAAAAAAADjIxNi4yMzguODAuMjE5IJs0-sPjbn4rH-5IR6c3ZiLUziyHN4wuotRgRyPdP_YpFGhlbGlvcy5wbGFuOS1kbnMuY29tCi9kbnMtcXVlcnk

## plumedns-18ffbb9e9577

plumedns.
block ads, use cloudflare upstream, support dot & doq
DNSSEC validation.
DoH URL: https://privacy.plumedns.com/dns-query

sdns://AgEAAAAAAAAADTEyOC4xNDAuMTUuNzCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UcHJpdmFjeS5wbHVtZWRucy5jb20KL2Rucy1xdWVyeQ

## practically-unhackable-58c5522553b3

practically unhackable.
also support dot
DNSSEC validation.
DoH URL: https://dns.practicallyunhackable.com/dns-query

sdns://AgEAAAAAAAAADjEyOC4yNTQuMjA2LjI1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuHWRucy5wcmFjdGljYWxseXVuaGFja2FibGUuY29tCi9kbnMtcXVlcnk

## publicarray-dns-seby-io-0a4c60c85fed

publicarray dns.seby.io.
australian server that runs @m13253's go implementation, opennic, unbound with dnssec, no ecs, and no logs. support dot
No logging, DNSSEC validation.
DoH URL: https://doh.seby.io/dns-query

sdns://AgMAAAAAAAAADDQ1Ljc2LjExMy4zMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkb2guc2VieS5pbwovZG5zLXF1ZXJ5

## quad9-no-filter-66e7c3ce9c8a

quad9 no filter.
9.9.9.10 - no malware blocking, no dnssec validation
No filtering, DNSSEC validation.
DoH URL: https://dns10.quad9.net/dns-query

sdns://AgUAAAAAAAAACDkuOS45LjEwILAZIHRLu3bJqwU-AeB7fgUORz0g95976kNfr-Q8nSQvD2RuczEwLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quad9-ccd6c9ebc887

quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - malware blocking, dnssec validation 9.9.9.11 - malware blocking, dnssec validation, ecs enabled 9.9.9.12 - no malware blocking, no dnssec validation, ecs enabled, support dot
DNSSEC validation.
DoH URL: https://dns.quad9.net/dns-query

sdns://AgEAAAAAAAAABzkuOS45LjkgsBkgdEu7dsmrBT4B4Ht-BQ5HPSD3n3vqQ1-v5DydJC8NZG5zLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quad9-32dede6a9cd5

quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - malware blocking, dnssec validation 9.9.9.11 - malware blocking, dnssec validation, ecs enabled 9.9.9.12 - no malware blocking, no dnssec validation, ecs enabled, support dot
DNSSEC validation.
DoH URL: https://dns9.quad9.net/dns-query

sdns://AgEAAAAAAAAABzkuOS45LjkgsBkgdEu7dsmrBT4B4Ht-BQ5HPSD3n3vqQ1-v5DydJC8OZG5zOS5xdWFkOS5uZXQKL2Rucy1xdWVyeQ

## quad9-1710c13b6199

quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - malware blocking, dnssec validation 9.9.9.11 - malware blocking, dnssec validation, ecs enabled 9.9.9.12 - no malware blocking, no dnssec validation, ecs enabled, support dot
DNSSEC validation.
DoH URL: https://dns11.quad9.net/dns-query

sdns://AgEAAAAAAAAACDkuOS45LjExILAZIHRLu3bJqwU-AeB7fgUORz0g95976kNfr-Q8nSQvD2RuczExLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quad9-c75d6a2e8364

quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - malware blocking, dnssec validation 9.9.9.11 - malware blocking, dnssec validation, ecs enabled 9.9.9.12 - no malware blocking, no dnssec validation, ecs enabled, support dot
DNSSEC validation.
DoH URL: https://dns12.quad9.net/dns-query

sdns://AgEAAAAAAAAACDkuOS45LjEyILAZIHRLu3bJqwU-AeB7fgUORz0g95976kNfr-Q8nSQvD2RuczEyLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quiet-rocks-7b6e24069943

quiet rocks.
block ads, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.quiet.rocks/dns-query

sdns://AgEAAAAAAAAADDIwNy4xMjcuOTMuM6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9kbnMucXVpZXQucm9ja3MKL2Rucy1xdWVyeQ

## qwer-dns-13a5d81c62dd

qwer dns.
block ads, use cloudflare upstream, support dot on port 853 and doq on port 784
DNSSEC validation.
DoH URL: https://dog.dns.qwer.pw/dns-query

sdns://AgEAAAAAAAAADTE0Ni41Ni4xNzYuMzkgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikPZG9nLmRucy5xd2VyLnB3Ci9kbnMtcXVlcnk

## qwer-dns-47f7f45339be

qwer dns.
block ads, use cloudflare upstream, support dot on port 853 and doq on port 784
DNSSEC validation.
DoH URL: https://tiger.dns.qwer.pw/dns-query

sdns://AgEAAAAAAAAADjEzMi4xNDUuODMuMTIwIJs0-sPjbn4rH-5IR6c3ZiLUziyHN4wuotRgRyPdP_YpEXRpZ2VyLmRucy5xd2VyLnB3Ci9kbnMtcXVlcnk

## redhosting-com-ar-f1e63a91c4f4

redhosting.com.ar.
block ads & gambling, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.redhosting.com.ar/dns-query

sdns://AgEAAAAAAAAADTMxLjk3LjI0OS4xNzigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VZG5zLnJlZGhvc3RpbmcuY29tLmFyCi9kbnMtcXVlcnk

## regiopolis-cloud-bd35b4ebae16

regiopolis.cloud.
No additional information provided.
DNSSEC validation.
DoH URL: https://regiopolis.cloud/dns-query

sdns://AgEAAAAAAAAADTE3Mi42Ny4xNzIuMTIgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MQcmVnaW9wb2xpcy5jbG91ZAovZG5zLXF1ZXJ5

## restena-92441a45de3f

restena.
dnssec validation, support dot
DNSSEC validation.
DoH URL: https://dnspub.restena.lu/dns-query

sdns://AgEAAAAAAAAACzE1OC42NC4xLjI5IFu-VnwzuH-_lDuVxbNpQAXPH2I1byMEB2hd7keNdtjLEWRuc3B1Yi5yZXN0ZW5hLmx1Ci9kbnMtcXVlcnk

## retakecs-51b1796a2454

retakecs.
adblocking, use adguard browsing security web service, support dot & doq
DNSSEC validation.
DoH URL: https://dns.retakecs.com/dns-query

sdns://AgEAAAAAAAAADjE0NC4yMi4xMzEuMTkzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5yZXRha2Vjcy5jb20KL2Rucy1xdWVyeQ

## rethinkdns-82ec6d963e1d

rethinkdns.
an open-source stub resolver running in 200+ locations world-wide on cloudfare's network. fast, secure, private, transparent, configurable dns resolver. no ecs. implements cname cloaking. no-logs. code. configure custom blocklists with doh and dot option
DNSSEC validation.
DoH URL: https://sky.rethinkdns.com/dns-query

sdns://AgEAAAAAAAAADDEwNC4yNi4xNS4zMCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxJza3kucmV0aGlua2Rucy5jb20KL2Rucy1xdWVyeQ

## rethinkdns-f7b11973066b

rethinkdns.
an open-source stub resolver running in 200+ locations world-wide on cloudfare's network. fast, secure, private, transparent, configurable dns resolver. no ecs. implements cname cloaking. no-logs. code. configure custom blocklists with doh and dot option
DNSSEC validation.
DoH URL: https://sky.rethinkdns.com/1:iaagaa==

sdns://AgEAAAAAAAAADDEwNC4yNi4xNS4zMCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxJza3kucmV0aGlua2Rucy5jb20LLzE6aWFhZ2FhPT0

## robingroppe-de-220a4e4d42b2

robingroppe.de.
malware blocking, dnssec validation, support dot
DNSSEC validation.
DoH URL: https://dns.rbn.gr/dns-query

sdns://AgEAAAAAAAAADjE4NS4yNDUuOTcuMTUwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCmRucy5yYm4uZ3IKL2Rucy1xdWVyeQ

## roedel-cloud-e4f7ce44808f

roedel.cloud.
block ads, support dot & doq
DNSSEC validation.
DoH URL: https://dns.roedel.cloud/dns-query

sdns://AgEAAAAAAAAADjExNi4yMDMuMTM1LjcxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5yb2VkZWwuY2xvdWQKL2Rucy1xdWVyeQ

## safeserve-42e5f94c748b

safeserve.
operated by namecheap, support dot
DNSSEC validation.
DoH URL: https://safeservedns.com/dns-query

sdns://AgEAAAAAAAAADTE5OC41NC4xMTcuMTEg-hWXjSnWbY4XkzNEeALNfOIOLk4ffFuYVTYLn8Ai3r4Qc2FmZXNlcnZlZG5zLmNvbQovZG5zLXF1ZXJ5

## shoupperuser-com-62dcdc3c7c92

shoupperuser.com.
ad & porn blocking, use adguard browsing security and parental control web service, support dot
DNSSEC validation.
DoH URL: https://adguard.shoupperuser.com/dns-query

sdns://AgEAAAAAAAAADTUwLjExNi41OS4yNTGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWRndWFyZC5zaG91cHBlcnVzZXIuY29tCi9kbnMtcXVlcnk

## silen-org-32323a56f2f6

silen.org.
block ads
DNSSEC validation.
DoH URL: https://dns.silen.org/dns-query

sdns://AgEAAAAAAAAADTE3Mi42Ny4xMzcuMTggbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MNZG5zLnNpbGVuLm9yZwovZG5zLXF1ZXJ5

## simplylinux-ch-f10c36fd59a7

simplylinux.ch.
support dot & doq
DNSSEC validation.
DoH URL: https://dns.simplylinux.ch/dns-query

sdns://AgEAAAAAAAAADTE0NS4yMzkuODcuODCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLnNpbXBseWxpbnV4LmNoCi9kbnMtcXVlcnk

## skrep-eu-1dcbdac3c45b

skrep.eu.
opennic, block ads, support dot & doq
DNSSEC validation.
DoH URL: https://dns.skrep.eu/dns-query

sdns://AgEAAAAAAAAACDUuMi43Mi43oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDGRucy5za3JlcC5ldQovZG5zLXF1ZXJ5

## slinkyman-net-2e9d601c68bb

slinkyman.net.
adblocking, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.slinkyman.net/dns-query

sdns://AgEAAAAAAAAADTIwMy4yOS4yNDAuNTIg-hWXjSnWbY4XkzNEeALNfOIOLk4ffFuYVTYLn8Ai3r4RZG5zLnNsaW5reW1hbi5uZXQKL2Rucy1xdWVyeQ

## smartguard-ed0e0f66981a

smartguard.
customizable policy and filtering, support dot
DNSSEC validation.
DoH URL: https://dns.smartguard.io/dns-query

sdns://AgEAAAAAAAAADjQ2LjE2NS4yNTIuMTQ3IPoVl40p1m2OF5MzRHgCzXziDi5OH3xbmFU2C5_AIt6-EWRucy5zbWFydGd1YXJkLmlvCi9kbnMtcXVlcnk

## startup-stack-13154d695cb7

startup stack.
support dot
DNSSEC validation.
DoH URL: https://dns.startupstack.tech/dns-query

sdns://AgEAAAAAAAAADDQ1Ljc5LjEwMi42N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkbnMuc3RhcnR1cHN0YWNrLnRlY2gKL2Rucy1xdWVyeQ

## stirringphoto-com-2865dd06ccb5

stirringphoto.com.
support dot
DNSSEC validation.
DoH URL: https://dns.stirringphoto.com/dns-query

sdns://AgEAAAAAAAAADjY2LjE3NS4yMjMuMTQzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWRucy5zdGlycmluZ3Bob3RvLmNvbQovZG5zLXF1ZXJ5

## sunet-dns-99ad5f82f55e

sunet dns.
support dot
DNSSEC validation.
DoH URL: https://resolver.sunet.se/dns-query

sdns://AgEAAAAAAAAACzg5LjMyLjMyLjMyIJC8jgsqvR1R5mHwRlhw4ZzrZ2yc7afUyCXBQWGOJFtOEXJlc29sdmVyLnN1bmV0LnNlCi9kbnMtcXVlcnk

## switch-9c539428f79c

switch.
block porn & gambling, support dot
DNSSEC validation.
DoH URL: https://dns.switch.ch/dns-query

sdns://AgEAAAAAAAAADTEzMC41OS4zMS4yNTEgsBkgdEu7dsmrBT4B4Ht-BQ5HPSD3n3vqQ1-v5DydJC8NZG5zLnN3aXRjaC5jaAovZG5zLXF1ZXJ5

## sz-dns-3bf3e3e5c99f

sz dns.
block ads, support dot & doq
DNSSEC validation.
DoH URL: https://doh.sz-dns.com/dns-query

sdns://AgEAAAAAAAAADDEyOS44MC4zOS42MKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kb2guc3otZG5zLmNvbQovZG5zLXF1ZXJ5

## telekom-deutschland-98253ef1db88

telekom deutschland.
support dot
DNSSEC validation.
DoH URL: https://dns.telekom.de/dns-query

sdns://AgEAAAAAAAAACjIxNy4wLjQzLjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLnRlbGVrb20uZGUKL2Rucy1xdWVyeQ

## thegreatazizi-all-e96337c6b950

thegreatazizi all.
full mixed resolver pool.
DNSSEC validation.
DoH URL: https://dns.theazizi.ir/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4yMDAuMTM0IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zD2Rucy50aGVheml6aS5pcgovZG5zLXF1ZXJ5

## tiarap-91045084d97c

tiarap.
block ads, tracking, malware, scam and phising domains. no logging, dns0x20, no ecs, dnssec validation
No logging, DNSSEC validation.
DoH URL: https://doh.tiar.app/dns-query

sdns://AgMAAAAAAAAADjE3NC4xMzguMjkuMTc1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDGRvaC50aWFyLmFwcAovZG5zLXF1ZXJ5

## tipsycoffee-3d010a55edba

tipsycoffee.
block ads & gambling, support dot
DNSSEC validation.
DoH URL: https://dns.tipsy.coffee/dns-query

sdns://AgEAAAAAAAAADTExOC4xNjMuMTcwLjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QZG5zLnRpcHN5LmNvZmZlZQovZG5zLXF1ZXJ5

## tls-data-de-a781088ec131

tls-data.de.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.tls-data.de/dns-query

sdns://AgEAAAAAAAAACzkxLjIxNy44Ni40IBrPi6JQP1s56U4iBfjmhU5__KWmOWmiuaPmkg5c4sEwD2Rucy50bHMtZGF0YS5kZQovZG5zLXF1ZXJ5

## uncensoreddns-9ab18b5f623e

uncensoreddns.
support dot & doq
DNSSEC validation.
DoH URL: https://anycast.uncensoreddns.org/dns-query

sdns://AgEAAAAAAAAADjkxLjIzOS4xMDAuMTAwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuGWFueWNhc3QudW5jZW5zb3JlZGRucy5vcmcKL2Rucy1xdWVyeQ

## unruly-citizen-4071ad049f10

unruly citizen.
support dot & doq
No logging, No filtering, DNSSEC validation.
DoH URL: https://xyz01-srv.unrulycitizen.com/dns-query

sdns://AgcAAAAAAAAADTE0MC44Mi40MS4yNDOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4beHl6MDEtc3J2LnVucnVseWNpdGl6ZW4uY29tCi9kbnMtcXVlcnk

## unx-io-987e19e62c9c

unx.io.
block ads, use cloudflare upstream, support dot
DNSSEC validation.
DoH URL: https://dns.unx.io/dns-query

sdns://AgEAAAAAAAAADzIwNi4xODkuMjQwLjE1N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpkbnMudW54LmlvCi9kbnMtcXVlcnk

## usable-privacy-04f47a38f9c0

usable privacy.
block ads, support dot
DNSSEC validation.
DoH URL: https://adfree.usableprivacy.net/dns-query

sdns://AgEAAAAAAAAADTc4LjQ3LjE2My4xNDGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWRmcmVlLnVzYWJsZXByaXZhY3kubmV0Ci9kbnMtcXVlcnk

## v-recipes-unfiltered-b3193003da7e

v.recipes unfiltered.
all variants benefit from anycast network, per-request pacing, and some more optimizations (doh3, caching, etc.). see the real-time dns metrics and performance data for information such as cache hit rate, requests over time, and more. check the page directly for other information such as notes and technical details.
No filtering, DNSSEC validation.
DoH URL: https://v.recipes/dns-query

sdns://AgUAAAAAAAAACzEwNC4yNi41LjY3IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zCXYucmVjaXBlcwovZG5zLXF1ZXJ5

## v-recipes-4fad62193a67

v.recipes.
all variants benefit from anycast network, per-request pacing, and some more optimizations (doh3, caching, etc.). see the real-time dns metrics and performance data for information such as cache hit rate, requests over time, and more. check the page directly for other information such as notes and technical details.
DNSSEC validation.
DoH URL: https://v.recipes/dns-adblock

sdns://AgEAAAAAAAAACzEwNC4yNi41LjY3IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zCXYucmVjaXBlcwwvZG5zLWFkYmxvY2s

## v-recipes-a44e7804afab

v.recipes.
all variants benefit from anycast network, per-request pacing, and some more optimizations (doh3, caching, etc.). see the real-time dns metrics and performance data for information such as cache hit rate, requests over time, and more. check the page directly for other information such as notes and technical details.
DNSSEC validation.
DoH URL: https://v.recipes/dns-ecs

sdns://AgEAAAAAAAAACzEwNC4yNi41LjY3IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zCXYucmVjaXBlcwgvZG5zLWVjcw

## vaioswolke-xyz-eb10c427d581

vaioswolke.xyz.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.vaioswolke.xyz/dns-query

sdns://AgEAAAAAAAAADzEzNS4xODEuMTQ0LjE1N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhJkbnMudmFpb3N3b2xrZS54eXoKL2Rucy1xdWVyeQ

## w3c-tag-5d766b94508c

w3c tag.
support dot
DNSSEC validation.
DoH URL: https://dns.w3ctag.org/dns-query

sdns://AgEAAAAAAAAADjE3Mi4yMzIuNTAuMTE2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy53M2N0YWcub3JnCi9kbnMtcXVlcnk

## waringer-atg-de-9a6727516366

waringer-atg.de.
No additional information provided.
DNSSEC validation.
DoH URL: https://abel.waringer-atg.de/dns-query

sdns://AgEAAAAAAAAADjE4NS4xODMuMTU5LjM0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFGFiZWwud2FyaW5nZXItYXRnLmRlCi9kbnMtcXVlcnk

## wikimedia-dns-90b4e4713ea5

wikimedia dns.
no filtering, no ecs except for wikimedia-run servers, qname minimization enabled, dnssec validation enforced. requests are served by the nearest wikimedia data center, support dot
No filtering, DNSSEC validation.
DoH URL: https://wikimedia-dns.org/dns-query

sdns://AgUAAAAAAAAADjE4NS43MS4xMzguMTM4oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEXdpa2ltZWRpYS1kbnMub3JnCi9kbnMtcXVlcnk

## zdn-ro-030e96064c8b

zdn.ro.
block ads, use cloudflare upstream and adguard browsing security web service, support dot & doq
DNSSEC validation.
DoH URL: https://zdn.ro/dns-query

sdns://AgEAAAAAAAAADDg5LjQzLjE3NC4xMKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgZ6ZG4ucm8KL2Rucy1xdWVyeQ
