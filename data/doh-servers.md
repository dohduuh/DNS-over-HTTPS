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

## adfilter-9bc3c7affa7c

AdFilter.
Adblocking, aggregated statistics kept for 30 days. Also support DoT
DNSSEC validation.
DoH URL: https://per.adfilter.net/dns-query

sdns://AgEAAAAAAAAADTIwMy4yOS4yNDEuNzagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QcGVyLmFkZmlsdGVyLm5ldAovZG5zLXF1ZXJ5

## adfilter-29d89c5c9caa

AdFilter.
Adblocking, aggregated statistics kept for 30 days. Also support DoT
DNSSEC validation.
DoH URL: https://adl.adfilter.net/dns-query

sdns://AgEAAAAAAAAADzEwMy4yNDkuMjM4LjEyNKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhBhZGwuYWRmaWx0ZXIubmV0Ci9kbnMtcXVlcnk

## adfreedns-4bb18e437c73

Adfreedns.
Adblocking. Also support DoT & DoQ
DNSSEC validation.
DoH URL: https://adfreedns.top/dns-query

sdns://AgEAAAAAAAAACzg5LjU4LjMuMjUxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWFkZnJlZWRucy50b3AKL2Rucy1xdWVyeQ

## adguard-b00d491890ef

AdGuard.
Default provides ad-blocking at DNS level, while Family protection adds adult site blocking. DNSSEC enabled and TLS 1.3. Also support DoT & DoQ
No logging, DNSSEC validation.
DoH URL: https://dns.adguard-dns.com/dns-query

sdns://AgMAAAAAAAAADDk0LjE0MC4xNC4xNCCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KRNkbnMuYWRndWFyZC1kbnMuY29tCi9kbnMtcXVlcnk

## adguard-12c661ef8146

AdGuard.
Default provides ad-blocking at DNS level, while Family protection adds adult site blocking. DNSSEC enabled and TLS 1.3. Also support DoT & DoQ
No logging, DNSSEC validation.
DoH URL: https://family.adguard-dns.com/dns-query

sdns://AgMAAAAAAAAADDk0LjE0MC4xNS4xNiCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KRZmYW1pbHkuYWRndWFyZC1kbnMuY29tCi9kbnMtcXVlcnk

## adguard-uncensored-610914c7252b

AdGuard Uncensored.
DNSSEC enabled and TLS 1.3. Also support DoT & DoQ
No logging, No filtering, DNSSEC validation.
DoH URL: https://unfiltered.adguard-dns.com/dns-query

sdns://AgcAAAAAAAAADTk0LjE0MC4xNC4xNDEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikadW5maWx0ZXJlZC5hZGd1YXJkLWRucy5jb20KL2Rucy1xdWVyeQ

## alidns-f69124aa7682

AliDNS.
Also support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.alidns.com/dns-query

sdns://AgEAAAAAAAAACTIyMy42LjYuNiCY49XlNq8pWM0vfxT3BO9KJ20l4zzWXy5l9eTycnwTMA5kbnMuYWxpZG5zLmNvbQovZG5zLXF1ZXJ5

## andrews-arnold-5a7cf20d792e

Andrews & Arnold.
no logging (see DNS Disclaimer), also support DoT
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.aa.net.uk/dns-query

sdns://AgcAAAAAAAAADTIxNy4xNjkuMjAuMjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4NZG5zLmFhLm5ldC51awovZG5zLXF1ZXJ5

## angry-im-92b63ebac4c9

Angry.im.
Block ads, use Cloudflare upstream, OpenNIC
DNSSEC validation.
DoH URL: https://doh.angry.im/dns-query

sdns://AgEAAAAAAAAADTEwNC4yMS40MS4xOTQgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MMZG9oLmFuZ3J5LmltCi9kbnMtcXVlcnk

## anon-no-78dd5841eae9

anon.no.
Block ads, use AdGuard browsing security web service, also support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.anon.no/dns-query

sdns://AgEAAAAAAAAADDY1LjEwOC41NC4xN6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkbnMuYW5vbi5ubwovZG5zLXF1ZXJ5

## applewebkit-dev-baa673f6e9a6

applewebkit.dev.
Block ads, use Cloudflare upstream, also support DoT
DNSSEC validation.
DoH URL: https://dns.applewebkit.dev/dns-query

sdns://AgEAAAAAAAAADjE0Ni41Ni4xMTguMTEyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2Rucy5hcHBsZXdlYmtpdC5kZXYKL2Rucy1xdWVyeQ

## aquilenet-dns-bee246290bfa

Aquilenet DNS.
Non profit ISP DIY in France. Support IPv4+IPv6, DoT, uncensored, unfiltered, encrypted, DNSSEC
No filtering, DNSSEC validation.
DoH URL: https://dns.aquilenet.fr/dns-query

sdns://AgUAAAAAAAAACzQ1LjY3LjgxLjIzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5hcXVpbGVuZXQuZnIKL2Rucy1xdWVyeQ

## alekberg-3319a16c2095

alekberg.
No additional information provided.
DNSSEC validation.
DoH URL: https://dnsnl.alekberg.net/dns-query

sdns://AgEAAAAAAAAADTc3LjExMi4yMTUuNjagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zbmwuYWxla2JlcmcubmV0Ci9kbnMtcXVlcnk

## arnor-org-fcd0b7c0fe75

arnor.org.
Block ads, malware, phishing. support DoT, DoQ & DoH3. Only logs filtered URLs. Redirects some URLs for privacy. DNSSEC is enforced. (see DNS Disclaimer)
DNSSEC validation.
DoH URL: https://nsec.arnor.org/dns-query

sdns://AgEAAAAAAAAACzIxNy42OS40LjI5IEydboY_AxgW5rpxxxCKnA0JnDTBwlr3xNhUQUqdbFC3Dm5zZWMuYXJub3Iub3JnCi9kbnMtcXVlcnk

## asteri-moon-d04f8d9e03af

Asteri Moon.
Adblocking, also support DoT
DNSSEC validation.
DoH URL: https://dns.asterimoon.com/dns-query

sdns://AgEAAAAAAAAADjIwNC4yMTYuMTU0LjgwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEmRucy5hc3Rlcmltb29uLmNvbQovZG5zLXF1ZXJ5

## a47-me-82f51eefeae4

a47.me.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.a47.me/dns-query

sdns://AgEAAAAAAAAADzE5NS4yMDEuMTMxLjE4M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpkbnMuYTQ3Lm1lCi9kbnMtcXVlcnk

## bazooki-infra-dev-04a7747e8b58

bazooki-infra.dev.
No additional information provided.
DNSSEC validation.
DoH URL: https://bazooki-infra.dev/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS45My44MCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxFiYXpvb2tpLWluZnJhLmRldgovZG5zLXF1ZXJ5

## beatquantum-e67b9c1ee81f

BeatQuantum.
No logging, unfiltered, DNSSEC validated, UK. Also support DoH3, DoT & DoQ. Classical, hybrid (X25519MLKEM768) and pure ML-KEM key exchange
No logging, No filtering, DNSSEC validation.
DoH URL: https://beatquantum.com/dns-query

sdns://AgcAAAAAAAAADDIwNy4yLjEyMS4zNaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9iZWF0cXVhbnR1bS5jb20KL2Rucy1xdWVyeQ

## belnet-b5644b851b51

Belnet.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.belnet.be/dns-query

sdns://AgEAAAAAAAAADjE5My4xOTAuMTgyLjUzIJC8jgsqvR1R5mHwRlhw4ZzrZ2yc7afUyCXBQWGOJFtODWRucy5iZWxuZXQuYmUKL2Rucy1xdWVyeQ

## ben-hocking-40e18c550385

Ben Hocking.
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

BITServices.
Adblocking, use Cloudflare upstream, also support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.bitservices.io/dns-query

sdns://AgEAAAAAAAAADTE4LjIwMC43MC4yMjCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLmJpdHNlcnZpY2VzLmlvCi9kbnMtcXVlcnk

## blue-shield-umbrella-cdf753b7ba78

Blue Shield Umbrella.
Also support DoT
DNSSEC validation.
DoH URL: https://rfree1.blue-shield.at/dns-query

sdns://AgEAAAAAAAAADTE4NS4yNDIuMTc3LjigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VcmZyZWUxLmJsdWUtc2hpZWxkLmF0Ci9kbnMtcXVlcnk

## blue-shield-umbrella-c1ff84ca8ba8

Blue Shield Umbrella.
Also support DoT
DNSSEC validation.
DoH URL: https://rfree2.blue-shield.at/dns-query

sdns://AgEAAAAAAAAADTE4NS4yNDIuMTc3LjegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VcmZyZWUyLmJsdWUtc2hpZWxkLmF0Ci9kbnMtcXVlcnk

## brembeck-cloud-8bdadf1ec9f1

brembeck.cloud.
Block ads & porn, use AdGuard browsing security and parental control web service
DNSSEC validation.
DoH URL: https://dns.brembeck.cloud/dns-query

sdns://AgEAAAAAAAAADjE1OS4xOTUuNjIuMTY2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEmRucy5icmVtYmVjay5jbG91ZAovZG5zLXF1ZXJ5

## busold-ws-59bf8aa03bd2

busold.ws.
Block ads, also support DoT
DNSSEC validation.
DoH URL: https://dns.busold.ws/dns-query

sdns://AgEAAAAAAAAADjkxLjEwNy4yMjMuMjMxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5idXNvbGQud3MKL2Rucy1xdWVyeQ

## canarypwn-1433ec57952c

Canarypwn.
Use Cloudflare upstream
DNSSEC validation.
DoH URL: https://doh.aaaab3n.moe/dns-query-114514

sdns://AgEAAAAAAAAADDEwNC4yMS4xMC41MyBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9Govcw9kb2guYWFhYWIzbi5tb2URL2Rucy1xdWVyeS0xMTQ1MTQ

## caspervk-net-f31ef5753226

caspervk.net.
Block ads, support DoT
DNSSEC validation.
DoH URL: https://dns.caspervk.net/dns-query

sdns://AgEAAAAAAAAACjE1OS42OS40LjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QZG5zLmNhc3BlcnZrLm5ldAovZG5zLXF1ZXJ5

## cert-estonia-cf244594675d

CERT Estonia.
Block phishing, malware, porn & gambling, support DoT
DNSSEC validation.
DoH URL: https://dns.cert.ee/dns-query

sdns://AgEAAAAAAAAADTE5NS44MC4xMTkuOTkgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikLZG5zLmNlcnQuZWUKL2Rucy1xdWVyeQ

## chenu-ch-af577a36df97

chenu.ch.
Adblocking, support DoT
DNSSEC validation.
DoH URL: https://dns.chenu.ch/dns-query

sdns://AgEAAAAAAAAADTg5LjE2OC4zOS4xMDOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4MZG5zLmNoZW51LmNoCi9kbnMtcXVlcnk

## christer-war-n-6036b0308c65

Christer Warén.
Support DoT
DNSSEC validation.
DoH URL: https://dns.christerwaren.fi

sdns://AgEAAAAAAAAADTE2NC4xMzIuNy4yNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UZG5zLmNocmlzdGVyd2FyZW4uZmkBLw

## chunghwamc-11d9f371951e

ChunghwaMC.
Block ads, use Cloudflare upstream, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.chunghwamc.com/dns-query

sdns://AgEAAAAAAAAADDU5LjEyNy4wLjE4NCCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KRJkbnMuY2h1bmdod2FtYy5jb20KL2Rucy1xdWVyeQ

## cira-canadian-shield-private-98e0f17b0b61

CIRA Canadian Shield Private.
Supports DNSSEC, DoT, keeps DNS traffic inside Canada. DNS resolution service that keeps your DNS data private from third-parties.
No filtering, DNSSEC validation.
DoH URL: https://private.canadianshield.cira.ca/dns-query

sdns://AgUAAAAAAAAADjE0OS4xMTIuMTIxLjEwIMlfeyD2_NOf06B6LkQlJCO2NP2-NeHgRdlk3upiYRXLHnByaXZhdGUuY2FuYWRpYW5zaGllbGQuY2lyYS5jYQovZG5zLXF1ZXJ5

## cira-canadian-shield-protected-bdc77da24ca7

CIRA Canadian Shield Protected.
Supports DNSSEC, DoT, keeps DNS traffic inside Canada. Includes Private features and adds malware and phishing blocking.
DNSSEC validation.
DoH URL: https://protected.canadianshield.cira.ca/dns-query

sdns://AgEAAAAAAAAADjE0OS4xMTIuMTIxLjIwIMlfeyD2_NOf06B6LkQlJCO2NP2-NeHgRdlk3upiYRXLIHByb3RlY3RlZC5jYW5hZGlhbnNoaWVsZC5jaXJhLmNhCi9kbnMtcXVlcnk

## cira-canadian-shield-family-6858e81051bf

CIRA Canadian Shield Family.
Supports DNSSEC, DoT, keeps DNS traffic inside Canada. Includes Protected and Private features and blocks pornographic content.
DNSSEC validation.
DoH URL: https://family.canadianshield.cira.ca/dns-query

sdns://AgEAAAAAAAAADjE0OS4xMTIuMTIxLjMwIMlfeyD2_NOf06B6LkQlJCO2NP2-NeHgRdlk3upiYRXLHWZhbWlseS5jYW5hZGlhbnNoaWVsZC5jaXJhLmNhCi9kbnMtcXVlcnk

## cisco-umbrella-opendns-89857f00bd24

Cisco Umbrella (OpenDNS).
DNSSEC, Anycast
DNSSEC validation.
DoH URL: https://doh.opendns.com/dns-query

sdns://AgEAAAAAAAAADDE0Ni4xMTIuNDEuMiAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdg9kb2gub3BlbmRucy5jb20KL2Rucy1xdWVyeQ

## cisco-umbrella-opendns-09b9ff5762c0

Cisco Umbrella (OpenDNS).
DNSSEC, Anycast
DNSSEC validation.
DoH URL: https://doh.familyshield.opendns.com/dns-query

sdns://AgEAAAAAAAAADDE0Ni4xMTIuNDEuMyAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdhxkb2guZmFtaWx5c2hpZWxkLm9wZW5kbnMuY29tCi9kbnMtcXVlcnk

## cisco-umbrella-opendns-2c672b2ef7bc

Cisco Umbrella (OpenDNS).
DNSSEC, Anycast
DNSSEC validation.
DoH URL: https://doh.umbrella.com/dns-query

sdns://AgEAAAAAAAAADDE0Ni4xMTIuNDEuNSAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdhBkb2gudW1icmVsbGEuY29tCi9kbnMtcXVlcnk

## cleanbrowsing-cc619eca71be

CleanBrowsing.
anycast DoH server with parental control (restricts access to adult content + enforces safe search), support DoT
DNSSEC validation.
DoH URL: https://doh.cleanbrowsing.org/doh/family-filter/

sdns://AgEAAAAAAAAADzE4NS4yMjguMTY4LjE2OKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkb2guY2xlYW5icm93c2luZy5vcmcTL2RvaC9mYW1pbHktZmlsdGVyLw

## cleanbrowsing-206067726e83

CleanBrowsing.
anycast DoH server with parental control (restricts access to adult content + enforces safe search), support DoT
DNSSEC validation.
DoH URL: https://doh.cleanbrowsing.org/doh/adult-filter/

sdns://AgEAAAAAAAAADjE4NS4yMjguMTY4LjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWRvaC5jbGVhbmJyb3dzaW5nLm9yZxIvZG9oL2FkdWx0LWZpbHRlci8

## cleanbrowsing-fdb1b26222d8

CleanBrowsing.
anycast DoH server with parental control (restricts access to adult content + enforces safe search), support DoT
DNSSEC validation.
DoH URL: https://doh.cleanbrowsing.org/doh/security-filter/

sdns://AgEAAAAAAAAADjE4NS4yMjguMTY4LjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWRvaC5jbGVhbmJyb3dzaW5nLm9yZxUvZG9oL3NlY3VyaXR5LWZpbHRlci8

## cleveradmin-297e7e744086

CleverAdmin.
Adblocking, also support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns1.techniverse.net/dns-query

sdns://AgEAAAAAAAAADzE4NS4yMjguMTM2LjE5MaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhRkbnMxLnRlY2huaXZlcnNlLm5ldAovZG5zLXF1ZXJ5

## cloudflare-4b148f5270d8

Cloudflare.
Supports both -04 and -13 content-types, also support DoT
DNSSEC validation.
DoH URL: https://cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAADjEwNC4xNi4yNDguMjQ5IA6nlK-P6hX4XP7rn7wfZUocsonR6CZ8SCt094BCVQUUEmNsb3VkZmxhcmUtZG5zLmNvbQovZG5zLXF1ZXJ5

## cloudflare-7e78fadac684

Cloudflare.
Supports both -04 and -13 content-types, also support DoT
DNSSEC validation.
DoH URL: https://mozilla.cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAADDE2Mi4xNTkuNjEuNCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9Govcxptb3ppbGxhLmNsb3VkZmxhcmUtZG5zLmNvbQovZG5zLXF1ZXJ5

## cloudflare-5cf6e60d73e7

Cloudflare.
Supports both -04 and -13 content-types, also support DoT
DNSSEC validation.
DoH URL: https://security.cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAABzEuMC4wLjIgzu7tgeBmqgfkpk3A2PJkJX_qUHoSls4jIPe6RPoOqGcbc2VjdXJpdHkuY2xvdWRmbGFyZS1kbnMuY29tCi9kbnMtcXVlcnk

## cloudflare-bad5856c7f17

Cloudflare.
Supports both -04 and -13 content-types, also support DoT
DNSSEC validation.
DoH URL: https://family.cloudflare-dns.com/dns-query

sdns://AgEAAAAAAAAABzEuMS4xLjMgzu7tgeBmqgfkpk3A2PJkJX_qUHoSls4jIPe6RPoOqGcZZmFtaWx5LmNsb3VkZmxhcmUtZG5zLmNvbQovZG5zLXF1ZXJ5

## control-d-unfiltered-37ba190ba0bf

Control D Unfiltered.
ControlD is a fully customizable anycast DNS service, support DoT & DoQ
No filtering, DNSSEC validation.
DoH URL: https://freedns.controld.com/p0

sdns://AgUAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Aw

## control-d-42c8df0dcf2e

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/p1

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Ax

## control-d-1d81f96fbad0

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/p2

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Ay

## control-d-367da9f4eaca

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/p3

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20DL3Az

## control-d-6bfece67c6ef

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/family

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20HL2ZhbWlseQ

## control-d-9e1b8ae64359

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/uncensored

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20LL3VuY2Vuc29yZWQ

## control-d-89dabf540432

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-oisd

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20HL3gtb2lzZA

## control-d-323f6e534e44

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-oisd-basic

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtb2lzZC1iYXNpYw

## control-d-c8b077bb88e7

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-stevenblack

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20OL3gtc3RldmVuYmxhY2s

## control-d-c324b17f2369

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-devdan

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20JL3gtZGV2ZGFu

## control-d-e78d5e14fddc

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-1hosts-mini

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20OL3gtMWhvc3RzLW1pbmk

## control-d-5585d6c21072

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-1hosts-lite

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20OL3gtMWhvc3RzLWxpdGU

## control-d-c2c77f66fb97

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-1hosts-pro

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtMWhvc3RzLXBybw

## control-d-687de1f38e61

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-light

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20PL3gtaGFnZXppLWxpZ2h0

## control-d-fc54dea4995c

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-normal

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20QL3gtaGFnZXppLW5vcm1hbA

## control-d-d67ff8d45d1e

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-pro

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtaGFnZXppLXBybw

## control-d-5b5b870a980a

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-proplus

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20RL3gtaGFnZXppLXByb3BsdXM

## control-d-9ada2ea9f595

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-ultimate

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20SL3gtaGFnZXppLXVsdGltYXRl

## control-d-2316d0c3c011

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-hagezi-tif

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtaGFnZXppLXRpZg

## control-d-4632c7fdc569

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-goodbyeads

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20NL3gtZ29vZGJ5ZWFkcw

## control-d-0fb0bd3b4b6a

Control D.
ControlD is a fully customizable anycast DNS service that allows you to not only block annoyances like malware, tracking, ads, IoT telemetry, and more but also unblock over 180 services through a network of proxies in over 100 cities, support DoT & DoQ
DNSSEC validation.
DoH URL: https://freedns.controld.com/x-adguard

sdns://AgEAAAAAAAAACjc2Ljc2LjIuMTEgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikUZnJlZWRucy5jb250cm9sZC5jb20KL3gtYWRndWFyZA

## conversoempire-f7334dd39b88

conversoempire.
Converso Public DNS is presented as an encrypted, zero-log resolver with filtering built in.
No logging, DNSSEC validation.
DoH URL: https://dns.conversoempire.tech/dns-query

sdns://AgMAAAAAAAAADjg5LjE2OC4xMDAuMTQ2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuF2Rucy5jb252ZXJzb2VtcGlyZS50ZWNoCi9kbnMtcXVlcnk

## cooldns-4be09aa11227

cooldns.
They filter ads, trackers and known malicious domains using the HaGeZi lists. We do not offer DoH3 or DoQ. It does not block YouTube ads and is not a VPN.
DNSSEC validation.
DoH URL: https://dns.cooldns.one/dns-query

sdns://AgEAAAAAAAAADjQzLjE1Ni4yNDYuMTAzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2Rucy5jb29sZG5zLm9uZQovZG5zLXF1ZXJ5

## cooldns-usa-e9901ec173e1

cooldns USA.
They filter ads, trackers and known malicious domains using the HaGeZi lists. We do not offer DoH3 or DoQ. It does not block YouTube ads and is not a VPN.
DNSSEC validation.
DoH URL: https://us.dns.cooldns.one/dns-query

sdns://AgEAAAAAAAAADjQzLjE2Ni4xNjUuMjQ4oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEnVzLmRucy5jb29sZG5zLm9uZQovZG5zLXF1ZXJ5

## cynthialabs-4440076d552f

CynthiaLabs.
Adblocking
DNSSEC validation.
DoH URL: https://dns.cynthialabs.net/dns-query

sdns://AgEAAAAAAAAADTE3Mi42Ny4xNTQuNjEgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MTZG5zLmN5bnRoaWFsYWJzLm5ldAovZG5zLXF1ZXJ5

## cz-nic-0794bf2d38f4

CZ.NIC.
Runs on Knot Resolver (doh2), supports DNSSEC, provided by .cz TLD operator, support DoT
DNSSEC validation.
DoH URL: https://odvr.nic.cz/dns-query

sdns://AgEAAAAAAAAACzE5My4xNy40Ny4xoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuC29kdnIubmljLmN6Ci9kbnMtcXVlcnk

## datenquark-de-362274cc28d3

datenquark.de.
Block ads, support DoT
DNSSEC validation.
DoH URL: https://dns.datenquark.de/dns-query

sdns://AgEAAAAAAAAADjE1Mi41My4xMzAuMTA1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEWRucy5kYXRlbnF1YXJrLmRlCi9kbnMtcXVlcnk

## dev-umbrellagov-20e723042edf

dev-umbrellagov.
Support DoT
DNSSEC validation.
DoH URL: https://dns.dev-umbrellagov.com/dns-query

sdns://AgEAAAAAAAAADDE4LjI1Mi4xNTYuMSAc_4mM1q9uKDHzWjcNGq5WaqHdylkRUNRr1uayRZBpdhdkbnMuZGV2LXVtYnJlbGxhZ292LmNvbQovZG5zLXF1ZXJ5

## digitale-gesellschaft-0b65bff71ab6

Digitale Gesellschaft.
No query/IP logging, no filtering, QNAME minimization, TLS 1.3, DNSSEC, DoT; https://www.digitale-gesellschaft.ch/dns/
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.digitale-gesellschaft.ch/dns-query

sdns://AgcAAAAAAAAADTE4NS45NS4yMTguNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4cZG5zLmRpZ2l0YWxlLWdlc2VsbHNjaGFmdC5jaAovZG5zLXF1ZXJ5

## disconnect-app-0b71500eade7

Disconnect.app.
Use Cloudflare upstream
DNSSEC validation.
DoH URL: https://doh.disconnect.app/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4xNDAuMTcxIG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zEmRvaC5kaXNjb25uZWN0LmFwcAovZG5zLXF1ZXJ5

## dns-digitalsize-net-0d1ef362db98

dns.digitalsize.net.
A public, non-tracking, non-filtering DNS resolver with DNSSEC enabled, QNAME minimization and no EDNS client subnet. Supports DoT. Hosted in Germany.
No filtering, DNSSEC validation.
DoH URL: https://dns.digitalsize.net/dns-query

sdns://AgUAAAAAAAAADjk0LjEzMC4xMzUuMjAzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2Rucy5kaWdpdGFsc2l6ZS5uZXQKL2Rucy1xdWVyeQ

## dnsguard-1b755744da34

DNSGuard.
Adblocking, support DoT
DNSSEC validation.
DoH URL: https://dns.dnsguard.pub/dns-query

sdns://AgEAAAAAAAAADjYyLjE5Mi4xNTMuMjQyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5kbnNndWFyZC5wdWIKL2Rucy1xdWVyeQ

## dns-sb-b1b737736879

DNS.SB.
DNSSEC & QNAME minimization enabled, no logging, also support DoT
No logging, DNSSEC validation.
DoH URL: https://doh.dns.sb/dns-query

sdns://AgMAAAAAAAAADjEwNC4xMjguNjIuMTczIGpQYrDReNVW8WOxOxsPGUNdAliCkcx1WJ3-5usRyNXDCmRvaC5kbnMuc2IKL2Rucy1xdWVyeQ

## dns4all-33513ddcb094

DNS4all.
Non-logging, support DoT & DoQ
No logging, DNSSEC validation.
DoH URL: https://doh.dns4all.eu/dns-query

sdns://AgMAAAAAAAAACTE5NC4wLjUuMyCQvI4LKr0dUeZh8EZYcOGc62dsnO2n1MglwUFhjiRbTg5kb2guZG5zNGFsbC5ldQovZG5zLXF1ZXJ5

## dns4eu-7c8ca23a956d

DNS4EU.
Co-funded by EU, run by consortium of companies in EU, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://protective.joindns4.eu/dns-query

sdns://AgEAAAAAAAAADDg2LjU0LjExLjIwMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhZwcm90ZWN0aXZlLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4eu-494c0b2066e8

DNS4EU.
Co-funded by EU, run by consortium of companies in EU, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://child.joindns4.eu/dns-query

sdns://AgEAAAAAAAAACzg2LjU0LjExLjEyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEWNoaWxkLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4eu-7d31d4bb108a

DNS4EU.
Co-funded by EU, run by consortium of companies in EU, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://noads.joindns4.eu/dns-query

sdns://AgEAAAAAAAAACzg2LjU0LjExLjEzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEW5vYWRzLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4eu-269ce33ac037

DNS4EU.
Co-funded by EU, run by consortium of companies in EU, anonymized and aggregated logging.
DNSSEC validation.
DoH URL: https://child-noads.joindns4.eu/dns-query

sdns://AgEAAAAAAAAADDg2LjU0LjExLjIxMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhdjaGlsZC1ub2Fkcy5qb2luZG5zNC5ldQovZG5zLXF1ZXJ5

## dns4eu-unfiltered-09f464ff06e3

DNS4EU Unfiltered.
Co-funded by EU, run by consortium of companies in EU, anonymized and aggregated logging.
No filtering, DNSSEC validation.
DoH URL: https://unfiltered.joindns4.eu/dns-query

sdns://AgUAAAAAAAAADDg2LjU0LjExLjEwMKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhZ1bmZpbHRlcmVkLmpvaW5kbnM0LmV1Ci9kbnMtcXVlcnk

## dns4me-b591eac41ed8

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://ca01.dns4me.net

sdns://AgEAAAAAAAAADTk5Ljc5LjE4Mi4xNzCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PY2EwMS5kbnM0bWUubmV0AS8

## dns4me-f81eb2fa324b

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://ca02.dns4me.net

sdns://AgEAAAAAAAAADTE2OS40OC4yNy4xNzmgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PY2EwMi5kbnM0bWUubmV0AS8

## dns4me-2e4a737ba37f

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://us01.dns4me.net

sdns://AgEAAAAAAAAADjU0LjE4Ny4xNDkuMjQwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3VzMDEuZG5zNG1lLm5ldAEv

## dns4me-ba24b36a2dce

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://us02.dns4me.net

sdns://AgEAAAAAAAAADjU0LjE3Mi4xMTAuMTgwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3VzMDIuZG5zNG1lLm5ldAEv

## dns4me-74c41802c1b4

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://sg01.dns4me.net

sdns://AgEAAAAAAAAADjU0LjE2OS4xMTMuMjMxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3NnMDEuZG5zNG1lLm5ldAEv

## dns4me-a88a880d5f30

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://sa01.dns4me.net

sdns://AgEAAAAAAAAADzE2MC4xMTkuMjUzLjIwOaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9zYTAxLmRuczRtZS5uZXQBLw

## dns4me-6b4a4abbc7fa

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://au01.dns4me.net

sdns://AgEAAAAAAAAACjU0Ljc5LjMuMTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PYXUwMS5kbnM0bWUubmV0AS8

## dns4me-216a081cb232

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://uk01.dns4me.net

sdns://AgEAAAAAAAAACzMuMTAuNjUuMTI0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3VrMDEuZG5zNG1lLm5ldAEv

## dns4me-02c01a442359

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://nz01.dns4me.net

sdns://AgEAAAAAAAAADTEwMy42LjIxMi4xMjOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PbnowMS5kbnM0bWUubmV0AS8

## dns4me-6f1e62066d0e

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://ie01.dns4me.net

sdns://AgEAAAAAAAAADTU0Ljc3LjEyNC4yMTOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PaWUwMS5kbnM0bWUubmV0AS8

## dns4me-500a982cc07d

dns4me.
Also support DoT
DNSSEC validation.
DoH URL: https://de01.dns4me.net

sdns://AgEAAAAAAAAACjUyLjI5LjIuMTegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PZGUwMS5kbnM0bWUubmV0AS8

## dnsforge-de-959b8ab561c9

dnsforge.de.
No logging. Support DNSSEC. Hosted in Germany, support DoT & DoQ
No logging, DNSSEC validation.
DoH URL: https://dnsforge.de/dns-query

sdns://AgMAAAAAAAAADDQ5LjEyLjY3LjEyMqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkbnNmb3JnZS5kZQovZG5zLXF1ZXJ5

## dnsforge-de-8a1c048722d8

dnsforge.de.
No logging. Support DNSSEC. Hosted in Germany, support DoT & DoQ
No logging, DNSSEC validation.
DoH URL: https://clean.dnsforge.de/dns-query

sdns://AgMAAAAAAAAADDQ5LjEyLjQzLjIwOKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhFjbGVhbi5kbnNmb3JnZS5kZQovZG5zLXF1ZXJ5

## dnsforge-de-15ad4bccdb2b

dnsforge.de.
No logging. Support DNSSEC. Hosted in Germany, support DoT & DoQ
No logging, DNSSEC validation.
DoH URL: https://hard.dnsforge.de/dns-query

sdns://AgMAAAAAAAAADjg4LjE5OC4xMjIuMTU0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGhhcmQuZG5zZm9yZ2UuZGUKL2Rucy1xdWVyeQ

## dnshome-de-a90ba34205b4

dnsHome.de.
Supports DoH/DoH3 DoT/DoQ and DNSCrypt, No logging, No blocking
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.dnshome.de/dns-query

sdns://AgcAAAAAAAAADDQ1Ljg2LjEyNS41OaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kbnMuZG5zaG9tZS5kZQovZG5zLXF1ZXJ5

## dnslow-me-cb2a86906b16

dnslow.me.
A protective DNS that blocks Ads, Malware, Trackers, Phishing and Newly Registered Domains. Randomly forward requests to different upstreams for enhanced privacy. Support DoT
DNSSEC validation.
DoH URL: https://dnslow.me/dns-query

sdns://AgEAAAAAAAAADTUyLjI0Ni4xODIuNTCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4JZG5zbG93Lm1lCi9kbnMtcXVlcnk

## dns-over-tor-16ef265267c1

DNS over Tor.
No additional information provided.
DNSSEC validation.
DoH URL: https://japan.dnsovertor.cc/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4xNTMuMTU4IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zE2phcGFuLmRuc292ZXJ0b3IuY2MKL2Rucy1xdWVyeQ

## dns-over-tor-df94fc57a54d

DNS over Tor.
No additional information provided.
DNSSEC validation.
DoH URL: https://chuncheon.dnsovertor.cc/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS4zLjIyMSBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxdjaHVuY2hlb24uZG5zb3ZlcnRvci5jYwovZG5zLXF1ZXJ5

## dns-over-tor-8860bf2b5b98

DNS over Tor.
No additional information provided.
DNSSEC validation.
DoH URL: https://seoul.dnsovertor.cc/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS4zLjIyMSBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxNzZW91bC5kbnNvdmVydG9yLmNjCi9kbnMtcXVlcnk

## dnsdoh-b2a9f2308d48

DNSDOH.
A public resolver on 194.180.189.33. It filters ads, trackers, malware and phishing with four public blocklists, and answers over four encrypted transports.
DNSSEC validation.
DoH URL: https://dnsdoh.art/dns-query

sdns://AgEAAAAAAAAADjE5NC4xODAuMTg5LjMzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCmRuc2RvaC5hcnQKL2Rucy1xdWVyeQ

## dnspod-e8c83aa579d1

DNSPod.
Operated by Tencent Cloud, support DoT
DNSSEC validation.
DoH URL: https://dns.pub/dns-query

sdns://AgEAAAAAAAAADDEyMC41My41My41MyDvRfYTApyfg7A_gOTXsHdlIMIcNS6G18pfZiPnoWACvwdkbnMucHViCi9kbnMtcXVlcnk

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
Block porn & gambling, support DoT
DNSSEC validation.
DoH URL: https://doh.domreg.lt/dns-query

sdns://AgEAAAAAAAAADDkxLjIwNy4xNTUuMSCQvI4LKr0dUeZh8EZYcOGc62dsnO2n1MglwUFhjiRbTg1kb2guZG9tcmVnLmx0Ci9kbnMtcXVlcnk

## dremaxx-bbec782ba7eb

dremaxx.
Non-filtering
No filtering, DNSSEC validation.
DoH URL: https://open.dns.dremaxx.com/dns-query

sdns://AgUAAAAAAAAADjE4NS4xMjEuMTY5LjQ3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFG9wZW4uZG5zLmRyZW1heHguY29tCi9kbnMtcXVlcnk

## dremaxx-no-adult-e2bc73b62efc

dremaxx No-Adult.
Adult content blocking
DNSSEC validation.
DoH URL: https://family.dns.dremaxx.com/dns-query

sdns://AgEAAAAAAAAADjE4NS4xMjEuMTY5LjQ1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFmZhbWlseS5kbnMuZHJlbWF4eC5jb20KL2Rucy1xdWVyeQ

## dshubham-xyz-fd9b8cfb72eb

dshubham.xyz.
Block ads, support DoT & DoQ
DNSSEC validation.
DoH URL: https://agh.dshubham.xyz/dns-query

sdns://AgEAAAAAAAAADzE1NS4yNDguMjQwLjE3M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhBhZ2guZHNodWJoYW0ueHl6Ci9kbnMtcXVlcnk

## dukun-de-d925df810512

Dukun.de.
Support DoT
DNSSEC validation.
DoH URL: https://dukun.de/dns-query

sdns://AgEAAAAAAAAADTE4OC42OC41MC4yMTWgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4IZHVrdW4uZGUKL2Rucy1xdWVyeQ

## dur-hre-de-0bdd1b79aadb

duröhre.de.
No additional information provided.
DNSSEC validation.
DoH URL: https://xn--durhre-yxa.de/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS4xLjIyNaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhF4bi0tZHVyaHJlLXl4YS5kZQovZG5zLXF1ZXJ5

## d94-xyz-d9a1f57e7007

d94.xyz.
Block ads, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://dns.d94.xyz/dns-query

sdns://AgEAAAAAAAAADjE0NC4yNC4xNDMuMTQ0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuC2Rucy5kOTQueHl6Ci9kbnMtcXVlcnk

## easy-hns-99a915b4c2db

Easy HNS.
Support DoT, also resolve Handshake domains
DNSSEC validation.
DoH URL: https://dns.easyhns.com/dns-query

sdns://AgEAAAAAAAAACTUxLjI0LjcuMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9kbnMuZWFzeWhucy5jb20KL2Rucy1xdWVyeQ

## ekinao-fba97ca2f058

Ekinao.
No logging, DNSSEC, no filter
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.ekinao.com/dns-query

sdns://AgcAAAAAAAAADTE2NC43MC4xMTQuNTGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLmVraW5hby5jb20KL2Rucy1xdWVyeQ

## elemental-software-20b8540514c0

Elemental Software.
Support DoT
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
Block ads, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.faked.org/dns-query

sdns://AgEAAAAAAAAADjg3LjEyOC4xMTEuMTkwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5mYWtlZC5vcmcKL2Rucy1xdWVyeQ

## familiamv-net-092878f00941

familiamv.net.
Adblocking, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://dnsvps.familiamv.net/dns-query

sdns://AgEAAAAAAAAADTE0My40Ny41MS4yMTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UZG5zdnBzLmZhbWlsaWFtdi5uZXQKL2Rucy1xdWVyeQ

## fancyorg-at-d6280dd1bc5b

fancyorg.at.
Block ads
DNSSEC validation.
DoH URL: https://dns.fancyorg.at/dns-query

sdns://AgEAAAAAAAAADjE4NS42OS4xNjEuMTIyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2Rucy5mYW5jeW9yZy5hdAovZG5zLXF1ZXJ5

## farshidhakimy-de-fe9ecc251d37

farshidhakimy.de.
Block ads, use AdGuard browsing security web service, support DoT
DNSSEC validation.
DoH URL: https://dns.farshidhakimy.de/dns-query

sdns://AgEAAAAAAAAADDg5LjU3LjQ1LjIwNqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhRkbnMuZmFyc2hpZGhha2lteS5kZQovZG5zLXF1ZXJ5

## fdn-french-data-network-5153d3bb8abf

FDN - French Data Network.
No log, no filter, DNSSEC, DoT … (more informations in French)
No logging, No filtering, DNSSEC validation.
DoH URL: https://ns0.fdn.fr/dns-query

sdns://AgcAAAAAAAAADDgwLjY3LjE2OS4xMqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpuczAuZmRuLmZyCi9kbnMtcXVlcnk

## fdn-french-data-network-62d72f6f4240

FDN - French Data Network.
No log, no filter, DNSSEC, DoT … (more informations in French)
No logging, No filtering, DNSSEC validation.
DoH URL: https://ns1.fdn.fr/dns-query

sdns://AgcAAAAAAAAADDgwLjY3LjE2OS40MKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpuczEuZmRuLmZyCi9kbnMtcXVlcnk

## feroz-6984c28a404b

Feroz.
Use Cloudflare upstream
DNSSEC validation.
DoH URL: https://doh.li/dns-query

sdns://AgEAAAAAAAAADjE1OS42OS4xNTQuMjA3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuBmRvaC5saQovZG5zLXF1ZXJ5

## ffmuc-net-abb2f0ed67d6

ffmuc.net.
DoH & DoT Server of Freifunk München. No logging, no filter, DNSSEC, OpenNIC, own recursion. More in our wiki
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh.ffmuc.net/dns-query

sdns://AgcAAAAAAAAADjE4NS4xNTAuOTkuMjU1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRvaC5mZm11Yy5uZXQKL2Rucy1xdWVyeQ

## floriantinney-de-e5f859afc4b5

floriantinney.de.
Use AdGuard browsing security web service, support DoT
DNSSEC validation.
DoH URL: https://dns.floriantinney.de/dns-query

sdns://AgEAAAAAAAAADTE5NC45Ny4xNTcuMjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UZG5zLmZsb3JpYW50aW5uZXkuZGUKL2Rucy1xdWVyeQ

## foundation-for-applied-privacy-80eb354a4144

Foundation for Applied Privacy.
No query/IP logging, no filtering, QNAME minimization, no EDNS client subnet, TLS 1.3, DNSSEC, RFC7706, RFC8198, DoT
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh.applied-privacy.net/query

sdns://AgcAAAAAAAAADTE0Ni4yNTUuNTYuOTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4XZG9oLmFwcGxpZWQtcHJpdmFjeS5uZXQGL3F1ZXJ5

## furrix-vix-1d5c3e25613a

FurrIX vIX.
OpenNIC compatible with support for DoT and DoH. Small community project providing two name servers over IPv4/IPv6. Hosted in Kansas City, MO, US. Used to be operated by Marbled Fennec Networks.
DNSSEC validation.
DoH URL: https://dns.furrix.zone/dns-query

sdns://AgEAAAAAAAAADzE3My4yMDguMjEyLjIwNaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9kbnMuZnVycml4LnpvbmUKL2Rucy1xdWVyeQ

## futadns-757159b2df59

FutaDNS.
Block ads, support DoT through dot.futa.gg
DNSSEC validation.
DoH URL: https://doh.futa.gg/dns-query

sdns://AgEAAAAAAAAADTEwNC4xOC4yMC4xMzUgalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMLZG9oLmZ1dGEuZ2cKL2Rucy1xdWVyeQ

## gamban-d34b565c6ec3

Gamban.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.gamban.com/dns-query

sdns://AgEAAAAAAAAADDEwNC4xOC45LjE5M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kbnMuZ2FtYmFuLmNvbQovZG5zLXF1ZXJ5

## google-b8f334f0e0a1

Google.
Full RFC 8484 support, EDNS, DNSSEC, no filtering, support DoT
No filtering, DNSSEC validation.
DoH URL: https://dns.google/dns-query

sdns://AgUAAAAAAAAABzguOC40LjQgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MKZG5zLmdvb2dsZQovZG5zLXF1ZXJ5

## google-28158749b4bc

Google.
Full RFC 8484 support, EDNS, DNSSEC, no filtering, support DoT
No filtering, DNSSEC validation.
DoH URL: https://8888.google/dns-query

sdns://AgUAAAAAAAAABzguOC40LjQgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MLODg4OC5nb29nbGUKL2Rucy1xdWVyeQ

## google-b9082e6d7145

Google.
Full RFC 8484 support, EDNS, DNSSEC, no filtering, support DoT
No filtering, DNSSEC validation.
DoH URL: https://8.8.8.8/dns-query

sdns://AgUAAAAAAAAABzguOC44LjggalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMHOC44LjguOAovZG5zLXF1ZXJ5

## guardio-a99ceb35e771

Guardio.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.guard.io/dns-query

sdns://AgEAAAAAAAAADTM1LjI0NC4yMzUuODEgalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMMZG5zLmd1YXJkLmlvCi9kbnMtcXVlcnk

## hafnova-84b576fd6e5b

Hafnova.
No additional information provided.
DNSSEC validation.
DoH URL: https://secure.hafnova.com/dns-query

sdns://AgEAAAAAAAAACzUuMTM1Ljk2LjM1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEnNlY3VyZS5oYWZub3ZhLmNvbQovZG5zLXF1ZXJ5

## hagezi-dns-5f57486c85b7

HaGeZi DNS.
Free, non-commercial EU public DNS servers with security filtering
DNSSEC validation.
DoH URL: https://root.hagezi.org/dns-query

sdns://AgEAAAAAAAAADjE4OC4zNC4xNjEuMjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD3Jvb3QuaGFnZXppLm9yZwovZG5zLXF1ZXJ5

## hagezi-dns-e7ea2d1445d9

HaGeZi DNS.
Free, non-commercial EU public DNS servers with security filtering
DNSSEC validation.
DoH URL: https://wurzn.hagezi.org/dns-query

sdns://AgEAAAAAAAAADTE1OS42OS4xNTUuOTSgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4Qd3Vyem4uaGFnZXppLm9yZwovZG5zLXF1ZXJ5

## hagezi-dns-45698028d75f

HaGeZi DNS.
Free, non-commercial EU public DNS servers with security filtering
DNSSEC validation.
DoH URL: https://juuri.hagezi.org/dns-query

sdns://AgEAAAAAAAAADTk1LjIxNy4xNjMuMTegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QanV1cmkuaGFnZXppLm9yZwovZG5zLXF1ZXJ5

## hagezi-dns-af881257963f

HaGeZi DNS.
Free, non-commercial EU public DNS servers with security filtering
DNSSEC validation.
DoH URL: https://ctif.hagezi.org/dns-query

sdns://AgEAAAAAAAAADDE2Mi41NS41OC40MKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9jdGlmLmhhZ2V6aS5vcmcKL2Rucy1xdWVyeQ

## hakase-bde2086311f2

Hakase.
Block ads
DNSSEC validation.
DoH URL: https://dns.haka.se/dns-query

sdns://AgEAAAAAAAAADTY0LjExMC44Ni4xODggalBisNF41VbxY7E7Gw8ZQ10CWIKRzHVYnf7m6xHI1cMLZG5zLmhha2Euc2UKL2Rucy1xdWVyeQ

## hostuxdns-e44961aa59b6

HostuxDNS.
Run by Hostux. DNSSEC, no EDNS Client-Subnet, DNS queries never written to disk, HTTP/2 and HTTP/3, also DoT and DoQ, custom profiles from 30 blocklists, hosted in Luxembourg.
No logging, DNSSEC validation.
DoH URL: https://dns.hostux.net/ads

sdns://AgMAAAAAAAAADjQ2LjIyNi4xMDguMTczoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5ob3N0dXgubmV0BC9hZHM

## hostuxdns-c3fe9ca6b11d

HostuxDNS.
Run by Hostux. DNSSEC, no EDNS Client-Subnet, DNS queries never written to disk, HTTP/2 and HTTP/3, also DoT and DoQ, custom profiles from 30 blocklists, hosted in Luxembourg.
No logging, DNSSEC validation.
DoH URL: https://dns.hostux.net/family

sdns://AgMAAAAAAAAADTQ2LjIyNi4xMDkuODKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLmhvc3R1eC5uZXQHL2ZhbWlseQ

## hostuxdns-6fa63776a945

HostuxDNS.
Run by Hostux. DNSSEC, no EDNS Client-Subnet, DNS queries never written to disk, HTTP/2 and HTTP/3, also DoT and DoQ, custom profiles from 30 blocklists, hosted in Luxembourg.
No logging, DNSSEC validation.
DoH URL: https://dns.hostux.net/strict

sdns://AgMAAAAAAAAADjQ2LjIyNi4xMDguMTczoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5ob3N0dXgubmV0By9zdHJpY3Q

## hostuxdns-standard-cc29932bfc5c

HostuxDNS Standard.
Run by Hostux. DNSSEC, no EDNS Client-Subnet, DNS queries never written to disk, HTTP/2 and HTTP/3, also DoT and DoQ, hosted in Luxembourg.
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.hostux.net/dns-query

sdns://AgcAAAAAAAAADjQ2LjIyNi4xMDguMTczoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5ob3N0dXgubmV0Ci9kbnMtcXVlcnk

## huque-1e2e80d0a4d2

Huque.
Support DoT
DNSSEC validation.
DoH URL: https://doth.huque.com/dns-query

sdns://AgEAAAAAAAAADDU0LjkwLjIzMi42OaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kb3RoLmh1cXVlLmNvbQovZG5zLXF1ZXJ5

## in-berlin-8d89063445f2

In-Berlin.
Support DoT
DNSSEC validation.
DoH URL: https://dns1.in-berlin.de/dns-query

sdns://AgEAAAAAAAAADTE5Mi4xMDkuNDIuNDGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RZG5zMS5pbi1iZXJsaW4uZGUKL2Rucy1xdWVyeQ

## in-berlin-fafd4ee6a3fe

In-Berlin.
Support DoT
DNSSEC validation.
DoH URL: https://dns2.in-berlin.de/dns-query

sdns://AgEAAAAAAAAADTE5Mi4xMDkuNDIuNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RZG5zMi5pbi1iZXJsaW4uZGUKL2Rucy1xdWVyeQ

## inforlogia-9792371bfbfe

Inforlogia.
Block ads, use Cloudflare upstream, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.inforlogia.com/dns-query

sdns://AgEAAAAAAAAADTE1Mi43MC4yMTguNTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLmluZm9ybG9naWEuY29tCi9kbnMtcXVlcnk

## internet-initiative-japan-e720716ea24e

Internet Initiative Japan.
Planned to run until March 2027, support DoT
DNSSEC validation.
DoH URL: https://public.dns.iij.jp/dns-query

sdns://AgEAAAAAAAAACjEwMy4yLjU3LjagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RcHVibGljLmRucy5paWouanAKL2Rucy1xdWVyeQ

## kapite-in-93166c490ff1

kapite.in.
Block ads & gambling, use Cloudflare upstream with malware filtering and AdGuard browsing security web service, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.kapite.in/dns-query

sdns://AgEAAAAAAAAADjE1Mi41My4xMzAuMjEwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5rYXBpdGUuaW4KL2Rucy1xdWVyeQ

## kernel-error-16f71f065076

Kernel Error.
DNSSEC-validating, support DoT & DoQ, Privacy-Policy
DNSSEC validation.
DoH URL: https://dns.kernel-error.de/dns-query

sdns://AgEAAAAAAAAADjM3LjEyMC4xODMuMjIwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2Rucy5rZXJuZWwtZXJyb3IuZGUKL2Rucy1xdWVyeQ

## kescher-12b81056e506

kescher.
DNSSEC-validating, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.kescher.at/dns-query

sdns://AgEAAAAAAAAADjQ1LjEyOS4xODEuMTY0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5rZXNjaGVyLmF0Ci9kbnMtcXVlcnk

## koala-8100f02880aa

Koala.
Adblocking, support DoT
DNSSEC validation.
DoH URL: https://dns.koala.us.to/dns-query

sdns://AgEAAAAAAAAADjE2OC4xMzguMTk4LjE0IPoVl40p1m2OF5MzRHgCzXziDi5OH3xbmFU2C5_AIt6-D2Rucy5rb2FsYS51cy50bwovZG5zLXF1ZXJ5

## kosan-ce11c98dc1d7

Kosan.
Block ads
DNSSEC validation.
DoH URL: https://dns.kosan.moe/dns-query

sdns://AgEAAAAAAAAADTE3Mi42Ny4xODQuNzYgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MNZG5zLmtvc2FuLm1vZQovZG5zLXF1ZXJ5

## krctech-dev-f774c640657e

krctech.dev.
Block ads, use Cloudflare upstream, support DoT & DoQ
DNSSEC validation.
DoH URL: https://adblock.krctech.dev/dns-query

sdns://AgEAAAAAAAAACzEzOS45OS40NC4zoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuE2FkYmxvY2sua3JjdGVjaC5kZXYKL2Rucy1xdWVyeQ

## la-contre-voie-e4809db745c1

La Contre-Voie.
Supports DNSSEC and IPv6, not logging queries' content, uses unbound. Commits for net neutrality, hosted in France.
No logging, DNSSEC validation.
DoH URL: https://doh.lacontrevoie.fr/dns-query

sdns://AgMAAAAAAAAADDE3OC4xMDUuMTYuNqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhNkb2gubGFjb250cmV2b2llLmZyCi9kbnMtcXVlcnk

## ledns-2d6486a5ef00

ledns.
Support DoT & DoQ
DNSSEC validation.
DoH URL: https://ledns.eu/dns-query

sdns://AgEAAAAAAAAACzUxLjc1Ljk2LjgyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCGxlZG5zLmV1Ci9kbnMtcXVlcnk

## liberador-net-a9cdd359ff7a

Liberador.net.
Support DoT
DNSSEC validation.
DoH URL: https://dns.liberador.net

sdns://AgEAAAAAAAAADTUxLjkxLjE5Mi4yNTGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4RZG5zLmxpYmVyYWRvci5uZXQBLw

## libredns-8f722cba5fed

LibreDNS.
Non-logging, OpenNIC, support DoT
No logging, DNSSEC validation.
DoH URL: https://doh.libredns.gr/noads

sdns://AgMAAAAAAAAADjExNi4yMDIuMTc2LjI2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2RvaC5saWJyZWRucy5ncgYvbm9hZHM

## libredns-non-filtering-d45e5485ac29

LibreDNS Non-filtering.
Non-logging, OpenNIC, support DoT
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh.libredns.gr/dns-query

sdns://AgcAAAAAAAAADjExNi4yMDIuMTc2LjI2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2RvaC5saWJyZWRucy5ncgovZG5zLXF1ZXJ5

## loadlow-me-a9d49f3283dd

loadlow.me.
No additional information provided.
DNSSEC validation.
DoH URL: https://loadlow.me/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4xODguMjQ0IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zCmxvYWRsb3cubWUKL2Rucy1xdWVyeQ

## lobbygod-3f021d01938f

LobbyGod.
Support DoT
DNSSEC validation.
DoH URL: https://dns.lobbygod.com/dns-query

sdns://AgEAAAAAAAAADTE1LjE5Ny4yMzguNjCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QZG5zLmxvYmJ5Z29kLmNvbQovZG5zLXF1ZXJ5

## luma-medien-ad1c3e84a317

LuMa Medien.
Block ads, use AdGuard browsing security web service, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.luma-medien.com/dns-query

sdns://AgEAAAAAAAAADDg4Ljk5LjE0Mi44N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhNkbnMubHVtYS1tZWRpZW4uY29tCi9kbnMtcXVlcnk

## l337-site-cbdffc99ae07

l337.site.
Block ads, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.l337.site/dns-query

sdns://AgEAAAAAAAAADjE4NS4xOTUuNjkuMTI2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5sMzM3LnNpdGUKL2Rucy1xdWVyeQ

## marasov-id-88190dba8838

marasov.id.
Block ads, use Cloudflare upstream
DNSSEC validation.
DoH URL: https://dns.marasov.id/dns-query

sdns://AgEAAAAAAAAADjIxNi4xMDguMjM0LjQ4oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy5tYXJhc292LmlkCi9kbnMtcXVlcnk

## masters-of-cloud-498ba28a8c33

Masters of Cloud.
OpenNIC, support DoT
DNSSEC validation.
DoH URL: https://masters-of-cloud.de/dns-query

sdns://AgEAAAAAAAAADTE1Mi41My4xMTkuNzagjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4TbWFzdGVycy1vZi1jbG91ZC5kZQovZG5zLXF1ZXJ5

## mateo-ovh-05f8fcbae204

mateo.ovh.
Block ads & porn, use Cloudflare upstream, AdGuard browsing security web service, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.mateo.ovh/dns-query

sdns://AgEAAAAAAAAADjIxNy4xNTQuOTkuMTAxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDWRucy5tYXRlby5vdmgKL2Rucy1xdWVyeQ

## mayx-c0414ed4af1d

Mayx.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.mayx.eu.org/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4yMTcuMTE5oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2Rucy5tYXl4LmV1Lm9yZwovZG5zLXF1ZXJ5

## meddy94-de-578793ec9a1f

meddy94.de.
Adblocking, support DoT
DNSSEC validation.
DoH URL: https://adguard.meddy94.de/dns-query

sdns://AgEAAAAAAAAADTEzMC42MS4yNC4xNjCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SYWRndWFyZC5tZWRkeTk0LmRlCi9kbnMtcXVlcnk

## mmmalia-com-18657e083aa3

mmmalia.com.
Block ads & porn, use AdGuard parental control web service
DNSSEC validation.
DoH URL: https://doh.mmmalia.com/dns-query

sdns://AgEAAAAAAAAADTg4LjExMi4zNC4yMDGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4PZG9oLm1tbWFsaWEuY29tCi9kbnMtcXVlcnk

## mydns-network-ccbe6836e749

mydns.network.
Public DoH server powered by Cloudflare Workers. Uniquely disguises your queries by relaying queries your behalf to upstream DoH servers with no IP address information. Open source, deploy your own instance at any time! Also support DoT
DNSSEC validation.
DoH URL: https://paranoia.mydns.network/dns-query

sdns://AgEAAAAAAAAADjE3Mi42NS4xMzIuMjU0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFnBhcmFub2lhLm15ZG5zLm5ldHdvcmsKL2Rucy1xdWVyeQ

## mydns-network-1e6cfc126569

mydns.network.
Public DoH server powered by Cloudflare Workers. Uniquely disguises your queries by relaying queries your behalf to upstream DoH servers with no IP address information. Open source, deploy your own instance at any time! Also support DoT
DNSSEC validation.
DoH URL: https://adblock.mydns.network/dns-query

sdns://AgEAAAAAAAAADjE3Mi42NS4xMzUuMTg3oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWFkYmxvY2subXlkbnMubmV0d29yawovZG5zLXF1ZXJ5

## mydns-network-8ce80d78176e

mydns.network.
Public DoH server powered by Cloudflare Workers. Uniquely disguises your queries by relaying queries your behalf to upstream DoH servers with no IP address information. Open source, deploy your own instance at any time! Also support DoT
DNSSEC validation.
DoH URL: https://family.mydns.network/dns-query

sdns://AgEAAAAAAAAADjE3Mi42NS4xMzMuMTcyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFGZhbWlseS5teWRucy5uZXR3b3JrCi9kbnMtcXVlcnk

## mydns-network-uncensored-c1046319ca8d

mydns.network Uncensored.
Public DoH server powered by Cloudflare Workers. Uniquely disguises your queries by relaying queries your behalf to upstream DoH servers with no IP address information.
No filtering, DNSSEC validation.
DoH URL: https://freedom.mydns.network/dns-query

sdns://AgUAAAAAAAAADjE3Mi42NS4xNTYuMjMyoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWZyZWVkb20ubXlkbnMubmV0d29yawovZG5zLXF1ZXJ5

## mzj-technology-86a13ab367d6

MZJ Technology.
Support DoT
DNSSEC validation.
DoH URL: https://dns.mzjtechnology.com/dns-query

sdns://AgEAAAAAAAAADDQ1Ljc5LjE3LjEwM6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkbnMubXpqdGVjaG5vbG9neS5jb20KL2Rucy1xdWVyeQ

## nashkan-net-2ad178c47461

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ae-fuj-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADTk1LjE3NC42OC4yNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWUtZnVqLXctcC0xLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## nashkan-net-c6cb3dbb510f

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ae-fuj-w-p-2.nashkan.net/dns-query

sdns://AgEAAAAAAAAADTk1LjE3NC42OC4xNDKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWUtZnVqLXctcC0yLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## nashkan-net-e0225f48d999

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ae-fuj-w-p-3.nashkan.net/dns-query

sdns://AgEAAAAAAAAADDk1LjE3NC42OC43M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhhhZS1mdWotdy1wLTMubmFzaGthbi5uZXQKL2Rucy1xdWVyeQ

## nashkan-net-93a8729c968a

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://au-syd-w-f-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADDEwMy43My42NS4zM6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhhhdS1zeWQtdy1mLTEubmFzaGthbi5uZXQKL2Rucy1xdWVyeQ

## nashkan-net-2ae86aea431d

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://gb-lon-w-p-2.nashkan.net/dns-query

sdns://AgEAAAAAAAAADDQ1LjkxLjkzLjIxOKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhhnYi1sb24tdy1wLTIubmFzaGthbi5uZXQKL2Rucy1xdWVyeQ

## nashkan-net-5a03658173fa

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://ro-buc-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADjE5My4xNDIuNTguMTc5oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuGHJvLWJ1Yy13LXAtMS5uYXNoa2FuLm5ldAovZG5zLXF1ZXJ5

## nashkan-net-d2d225d86586

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://sg-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADjEwNC4yMzQuMTY3LjY2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFHNnLXctcC0xLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## nashkan-net-d133bced0970

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://us-chi-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADTEzNC4xOTUuODguMTOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YdXMtY2hpLXctcC0xLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## nashkan-net-4896cd10cfe5

nashkan.net.
Block ads, use Cloudflare upstream with malware filtering
DNSSEC validation.
DoH URL: https://us-nyc-w-p-1.nashkan.net/dns-query

sdns://AgEAAAAAAAAADTEwOS4yMDUuNjEuOTigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YdXMtbnljLXctcC0xLm5hc2hrYW4ubmV0Ci9kbnMtcXVlcnk

## neeb-it-e75013182dc5

neeb.it.
Block ads, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://dns.neeb.it/dns-query

sdns://AgEAAAAAAAAADTM3LjIyMS4xOTQuOTWgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4LZG5zLm5lZWIuaXQKL2Rucy1xdWVyeQ

## nextdns-b560bbaafa10

NextDNS.
The first cloud-based private DNS service that gives you full control over what is allowed and what is blocked on the Internet. 300,000 domain resolution per month is free with non-filtering afterward until the end of the month. Granular dashboard, Each account can create multiple configurations, which can be used for multiple devices with prefixes to track activities on the dashboard. Create a config ID, support DoT & DoQ
No filtering, DNSSEC validation.
DoH URL: https://dns.nextdns.io

sdns://AgUAAAAAAAAADTE5OS4xMTkuNjUuOTQgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikOZG5zLm5leHRkbnMuaW8BLw

## nick-slowinski-841f72a97af5

Nick Slowinski.
Block ads
DNSSEC validation.
DoH URL: https://dns.nick-slowinski.de/dns-query

sdns://AgEAAAAAAAAADTEyOC4xNDAuODkuNzOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4VZG5zLm5pY2stc2xvd2luc2tpLmRlCi9kbnMtcXVlcnk

## nicolas-dorriere-204bf9cc81f5

Nicolas Dorriere.
Dilution Upstreams adguard home - dilution 10 upstreams - load-balancing mode - self-hosted in France - adblock (5 lists) - DNSSEC - no filter - no logging - cache - dns request ~90ms
No logging, No filtering, DNSSEC validation.
DoH URL: https://doh-dilution-to-upstreams-adguardhome.nicolas-dorriere.fr/dns-query

sdns://AgcAAAAAAAAADTkwLjQ2LjIwNi4yNDigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy45ZG9oLWRpbHV0aW9uLXRvLXVwc3RyZWFtcy1hZGd1YXJkaG9tZS5uaWNvbGFzLWRvcnJpZXJlLmZyCi9kbnMtcXVlcnk

## niyawe-cc29f21b9400

NiYaWe.
Support DoT through dot.niyawe.de
DNSSEC validation.
DoH URL: https://doh.niyawe.de/dns-query

sdns://AgEAAAAAAAAADzIxMy4yMzkuMjIxLjE3M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg1kb2gubml5YXdlLmRlCi9kbnMtcXVlcnk

## njalla-ef392e77d3a8

Njalla.
Non logging, based in Sweden
No logging, DNSSEC validation.
DoH URL: https://dns.njal.la/dns-query

sdns://AgMAAAAAAAAADDk1LjIxNS4xOS41M6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkbnMubmphbC5sYQovZG5zLXF1ZXJ5

## novg-net-10500085154b

novg.net.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.novg.net/dns-query

sdns://AgEAAAAAAAAADTUxLjE1OS42Ny4xMjmgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4MZG5zLm5vdmcubmV0Ci9kbnMtcXVlcnk

## null31-57a150af69c2

null31.
Based in Brazil / doh-server (nginx - unbound) / dot-server (unbound) / DNSSEC / QNAME minimization / Uncensored / no logging, no ECS, hosted on Oracle Cloud VPS by null31, support DoT
No logging, No filtering, DNSSEC validation.
DoH URL: https://ibuki.cgnat.net/dns-query

sdns://AgcAAAAAAAAADjE0NC4yMi4yNDcuMjE5oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuD2lidWtpLmNnbmF0Lm5ldAovZG5zLXF1ZXJ5

## omada-982beff41641

Omada.
Adblocking, also support DoT
DNSSEC validation.
DoH URL: https://dns.omada.cafe/dns-query

sdns://AgEAAAAAAAAADTEwNC4yMDQuNjkuODSgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG5zLm9tYWRhLmNhZmUKL2Rucy1xdWVyeQ

## openbld-net-c7a9121b7809

OpenBLD.net.
Block ads, malicious. Support DoT, DoH - HTTP/2, TLSv1.3. Without DNS leaks. Use own upstreams and update services.
DNSSEC validation.
DoH URL: https://ada.openbld.net/dns-query

sdns://AgEAAAAAAAAADzEwNC4xNjcuMTk5LjEzNSCbNPrD425-Kx_uSEenN2Yi1M4shzeMLqLUYEcj3T_2KQ9hZGEub3BlbmJsZC5uZXQKL2Rucy1xdWVyeQ

## openloop-6a78ae29fcfd

OpenLoop.
Block ads, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://ag.apollohct.com/dns-query

sdns://AgEAAAAAAAAADTE0MC44My42My4xMDigjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QYWcuYXBvbGxvaGN0LmNvbQovZG5zLXF1ZXJ5

## paesadns-95415b112e14

PaesaDNS.
Adblocking, non-logging, use Cloudflare upstream with malware filtering
No logging, DNSSEC validation.
DoH URL: https://dns.paesa.es/dns-query

sdns://AgMAAAAAAAAADjE3Mi42Ny4xODIuMTU0IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zDGRucy5wYWVzYS5lcwovZG5zLXF1ZXJ5

## paulo-160af8aa7c17

Paulo.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.paulo.nom.za/dns-query

sdns://AgEAAAAAAAAADDEwNC4yMS43My4zMCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxBkbnMucGF1bG8ubm9tLnphCi9kbnMtcXVlcnk

## pavol-decky-17f62bf00d4a

Pavol Decky.
Block ads, use Cloudflare upstream, support DoT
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

PlumeDNS.
Block ads, use Cloudflare upstream, support DoT & DoQ
DNSSEC validation.
DoH URL: https://privacy.plumedns.com/dns-query

sdns://AgEAAAAAAAAADTEyOC4xNDAuMTUuNzCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4UcHJpdmFjeS5wbHVtZWRucy5jb20KL2Rucy1xdWVyeQ

## practically-unhackable-58c5522553b3

Practically Unhackable.
Also support DoT
DNSSEC validation.
DoH URL: https://dns.practicallyunhackable.com/dns-query

sdns://AgEAAAAAAAAADjEyOC4yNTQuMjA2LjI1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuHWRucy5wcmFjdGljYWxseXVuaGFja2FibGUuY29tCi9kbnMtcXVlcnk

## publicarray-dns-seby-io-0a4c60c85fed

publicarray dns.seby.io.
Australian server that runs @m13253's Go implementation, OpenNIC, Unbound with DNSSEC, No ECS, and No logs. Support DoT
No logging, DNSSEC validation.
DoH URL: https://doh.seby.io/dns-query

sdns://AgMAAAAAAAAADDQ1Ljc2LjExMy4zMaCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgtkb2guc2VieS5pbwovZG5zLXF1ZXJ5

## quad9-ccd6c9ebc887

Quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - Malware blocking, DNSSEC validation 9.9.9.11 - Malware blocking, DNSSEC validation, ECS enabled 9.9.9.12 - No malware blocking, no DNSSEC validation, ECS enabled, support DoT
DNSSEC validation.
DoH URL: https://dns.quad9.net/dns-query

sdns://AgEAAAAAAAAABzkuOS45LjkgsBkgdEu7dsmrBT4B4Ht-BQ5HPSD3n3vqQ1-v5DydJC8NZG5zLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quad9-32dede6a9cd5

Quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - Malware blocking, DNSSEC validation 9.9.9.11 - Malware blocking, DNSSEC validation, ECS enabled 9.9.9.12 - No malware blocking, no DNSSEC validation, ECS enabled, support DoT
DNSSEC validation.
DoH URL: https://dns9.quad9.net/dns-query

sdns://AgEAAAAAAAAABzkuOS45LjkgsBkgdEu7dsmrBT4B4Ht-BQ5HPSD3n3vqQ1-v5DydJC8OZG5zOS5xdWFkOS5uZXQKL2Rucy1xdWVyeQ

## quad9-1710c13b6199

Quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - Malware blocking, DNSSEC validation 9.9.9.11 - Malware blocking, DNSSEC validation, ECS enabled 9.9.9.12 - No malware blocking, no DNSSEC validation, ECS enabled, support DoT
DNSSEC validation.
DoH URL: https://dns11.quad9.net/dns-query

sdns://AgEAAAAAAAAACDkuOS45LjExILAZIHRLu3bJqwU-AeB7fgUORz0g95976kNfr-Q8nSQvD2RuczExLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quad9-c75d6a2e8364

Quad9.
dns9.quad9.net is another alias for dns.quad9.net, see: https://quad9.net/news/blog/doh-with-quad9-dns-servers 9.9.9.9 - Malware blocking, DNSSEC validation 9.9.9.11 - Malware blocking, DNSSEC validation, ECS enabled 9.9.9.12 - No malware blocking, no DNSSEC validation, ECS enabled, support DoT
DNSSEC validation.
DoH URL: https://dns12.quad9.net/dns-query

sdns://AgEAAAAAAAAACDkuOS45LjEyILAZIHRLu3bJqwU-AeB7fgUORz0g95976kNfr-Q8nSQvD2RuczEyLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quad9-no-filter-66e7c3ce9c8a

Quad9 No Filter.
9.9.9.10 - No malware blocking, no DNSSEC validation
No filtering, DNSSEC validation.
DoH URL: https://dns10.quad9.net/dns-query

sdns://AgUAAAAAAAAACDkuOS45LjEwILAZIHRLu3bJqwU-AeB7fgUORz0g95976kNfr-Q8nSQvD2RuczEwLnF1YWQ5Lm5ldAovZG5zLXF1ZXJ5

## quiet-rocks-7b6e24069943

Quiet Rocks.
Block ads, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://dns.quiet.rocks/dns-query

sdns://AgEAAAAAAAAADDIwNy4xMjcuOTMuM6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg9kbnMucXVpZXQucm9ja3MKL2Rucy1xdWVyeQ

## qwer-dns-13a5d81c62dd

QWER DNS.
Block ads, use Cloudflare upstream, support DoT on port 853 and DoQ on port 784
DNSSEC validation.
DoH URL: https://dog.dns.qwer.pw/dns-query

sdns://AgEAAAAAAAAADTE0Ni41Ni4xNzYuMzkgmzT6w-Nufisf7khHpzdmItTOLIc3jC6i1GBHI90_9ikPZG9nLmRucy5xd2VyLnB3Ci9kbnMtcXVlcnk

## qwer-dns-47f7f45339be

QWER DNS.
Block ads, use Cloudflare upstream, support DoT on port 853 and DoQ on port 784
DNSSEC validation.
DoH URL: https://tiger.dns.qwer.pw/dns-query

sdns://AgEAAAAAAAAADjEzMi4xNDUuODMuMTIwIJs0-sPjbn4rH-5IR6c3ZiLUziyHN4wuotRgRyPdP_YpEXRpZ2VyLmRucy5xd2VyLnB3Ci9kbnMtcXVlcnk

## redhosting-com-ar-f1e63a91c4f4

redhosting.com.ar.
Block ads & gambling, use Cloudflare upstream, support DoT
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

Restena.
DNSSEC validation, support DoT
DNSSEC validation.
DoH URL: https://dnspub.restena.lu/dns-query

sdns://AgEAAAAAAAAACzE1OC42NC4xLjI5IFu-VnwzuH-_lDuVxbNpQAXPH2I1byMEB2hd7keNdtjLEWRuc3B1Yi5yZXN0ZW5hLmx1Ci9kbnMtcXVlcnk

## retakecs-51b1796a2454

RetakeCS.
Adblocking, use AdGuard browsing security web service, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.retakecs.com/dns-query

sdns://AgEAAAAAAAAADjE0NC4yMi4xMzEuMTkzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5yZXRha2Vjcy5jb20KL2Rucy1xdWVyeQ

## rethinkdns-82ec6d963e1d

RethinkDNS.
An open-source stub resolver running in 200+ locations world-wide on Cloudfare's network. Fast, secure, private, transparent, configurable DNS resolver. No ECS. Implements CNAME Cloaking. No-logs. code. Configure custom blocklists with DoH and DoT option
DNSSEC validation.
DoH URL: https://sky.rethinkdns.com/dns-query

sdns://AgEAAAAAAAAADDEwNC4yNi4xNS4zMCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxJza3kucmV0aGlua2Rucy5jb20KL2Rucy1xdWVyeQ

## rethinkdns-25e8ab303e71

RethinkDNS.
An open-source stub resolver running in 200+ locations world-wide on Cloudfare's network. Fast, secure, private, transparent, configurable DNS resolver. No ECS. Implements CNAME Cloaking. No-logs. code. Configure custom blocklists with DoH and DoT option
DNSSEC validation.
DoH URL: https://sky.rethinkdns.com/1:IAAgAA==

sdns://AgEAAAAAAAAADDEwNC4yNi4xNC4zMCBuYqDv1goE2T8vhktURCcXpmbAOMjHBUavYxnk9GovcxJza3kucmV0aGlua2Rucy5jb20LLzE6SUFBZ0FBPT0

## robingroppe-de-220a4e4d42b2

RobinGroppe.de.
Malware blocking, DNSSEC validation, support DoT
DNSSEC validation.
DoH URL: https://dns.rbn.gr/dns-query

sdns://AgEAAAAAAAAADjE4NS4yNDUuOTcuMTUwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuCmRucy5yYm4uZ3IKL2Rucy1xdWVyeQ

## roedel-cloud-e4f7ce44808f

roedel.cloud.
Block ads, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.roedel.cloud/dns-query

sdns://AgEAAAAAAAAADjExNi4yMDMuMTM1LjcxoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEGRucy5yb2VkZWwuY2xvdWQKL2Rucy1xdWVyeQ

## safeserve-42e5f94c748b

SafeServe.
Operated by Namecheap, support DoT
DNSSEC validation.
DoH URL: https://safeservedns.com/dns-query

sdns://AgEAAAAAAAAADTE5OC41NC4xMTcuMTAg-hWXjSnWbY4XkzNEeALNfOIOLk4ffFuYVTYLn8Ai3r4Qc2FmZXNlcnZlZG5zLmNvbQovZG5zLXF1ZXJ5

## shoupperuser-com-62dcdc3c7c92

shoupperuser.com.
Ad & porn blocking, use AdGuard browsing security and parental control web service, support DoT
DNSSEC validation.
DoH URL: https://adguard.shoupperuser.com/dns-query

sdns://AgEAAAAAAAAADTUwLjExNi41OS4yNTGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWRndWFyZC5zaG91cHBlcnVzZXIuY29tCi9kbnMtcXVlcnk

## silen-org-32323a56f2f6

silen.org.
Block ads
DNSSEC validation.
DoH URL: https://dns.silen.org/dns-query

sdns://AgEAAAAAAAAADTEwNC4yMS42Mi4xNTggbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MNZG5zLnNpbGVuLm9yZwovZG5zLXF1ZXJ5

## simplylinux-ch-f10c36fd59a7

simplylinux.ch.
support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.simplylinux.ch/dns-query

sdns://AgEAAAAAAAAADTE0NS4yMzkuODcuODCgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLnNpbXBseWxpbnV4LmNoCi9kbnMtcXVlcnk

## skrep-eu-1dcbdac3c45b

skrep.eu.
OpenNIC, block ads, support DoT & DoQ
DNSSEC validation.
DoH URL: https://dns.skrep.eu/dns-query

sdns://AgEAAAAAAAAACDUuMi43Mi43oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDGRucy5za3JlcC5ldQovZG5zLXF1ZXJ5

## slinkyman-net-2e9d601c68bb

Slinkyman.net.
Adblocking, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://dns.slinkyman.net/dns-query

sdns://AgEAAAAAAAAADTIwMy4yOS4yNDAuNTIg-hWXjSnWbY4XkzNEeALNfOIOLk4ffFuYVTYLn8Ai3r4RZG5zLnNsaW5reW1hbi5uZXQKL2Rucy1xdWVyeQ

## smartguard-ed0e0f66981a

SmartGuard.
Customizable policy and filtering, support DoT
DNSSEC validation.
DoH URL: https://dns.smartguard.io/dns-query

sdns://AgEAAAAAAAAADjQ2LjE2NS4yNTIuMTQ3IPoVl40p1m2OF5MzRHgCzXziDi5OH3xbmFU2C5_AIt6-EWRucy5zbWFydGd1YXJkLmlvCi9kbnMtcXVlcnk

## startup-stack-13154d695cb7

Startup Stack.
Support DoT
DNSSEC validation.
DoH URL: https://dns.startupstack.tech/dns-query

sdns://AgEAAAAAAAAADDQ1Ljc5LjEwMi42N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhVkbnMuc3RhcnR1cHN0YWNrLnRlY2gKL2Rucy1xdWVyeQ

## sz-dns-3bf3e3e5c99f

SZ DNS.
Block ads, Support DoT & DoQ
DNSSEC validation.
DoH URL: https://doh.sz-dns.com/dns-query

sdns://AgEAAAAAAAAACjE5Mi4zLjQuMjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4OZG9oLnN6LWRucy5jb20KL2Rucy1xdWVyeQ

## stirringphoto-com-2865dd06ccb5

stirringphoto.com.
Support DoT
DNSSEC validation.
DoH URL: https://dns.stirringphoto.com/dns-query

sdns://AgEAAAAAAAAADjY2LjE3NS4yMjMuMTQzoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFWRucy5zdGlycmluZ3Bob3RvLmNvbQovZG5zLXF1ZXJ5

## sunet-dns-99ad5f82f55e

Sunet DNS.
Support DoT
DNSSEC validation.
DoH URL: https://resolver.sunet.se/dns-query

sdns://AgEAAAAAAAAACzg5LjMyLjMyLjMyIJC8jgsqvR1R5mHwRlhw4ZzrZ2yc7afUyCXBQWGOJFtOEXJlc29sdmVyLnN1bmV0LnNlCi9kbnMtcXVlcnk

## switch-9c539428f79c

Switch.
Block porn & gambling, support DoT
DNSSEC validation.
DoH URL: https://dns.switch.ch/dns-query

sdns://AgEAAAAAAAAADTEzMC41OS4zMS4yNDggsBkgdEu7dsmrBT4B4Ht-BQ5HPSD3n3vqQ1-v5DydJC8NZG5zLnN3aXRjaC5jaAovZG5zLXF1ZXJ5

## telekom-deutschland-98253ef1db88

Telekom Deutschland.
Support DoT
DNSSEC validation.
DoH URL: https://dns.telekom.de/dns-query

sdns://AgEAAAAAAAAADDIxNy4wLjQzLjExNKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLg5kbnMudGVsZWtvbS5kZQovZG5zLXF1ZXJ5

## tipsycoffee-3d010a55edba

TipsyCoffee.
Block ads & gambling, support DoT
DNSSEC validation.
DoH URL: https://dns.tipsy.coffee/dns-query

sdns://AgEAAAAAAAAADTExOC4xNjMuMTcwLjKgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4QZG5zLnRpcHN5LmNvZmZlZQovZG5zLXF1ZXJ5

## tls-data-de-a781088ec131

Tls-data.de.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.tls-data.de/dns-query

sdns://AgEAAAAAAAAACzkxLjIxNy44Ni40IBrPi6JQP1s56U4iBfjmhU5__KWmOWmiuaPmkg5c4sEwD2Rucy50bHMtZGF0YS5kZQovZG5zLXF1ZXJ5

## tiarap-91045084d97c

Tiarap.
Block ads, tracking, malware, scam and phising domains. No Logging, dns0x20, No ECS, DNSSEC Validation
No logging, DNSSEC validation.
DoH URL: https://doh.tiar.app/dns-query

sdns://AgMAAAAAAAAADjE3NC4xMzguMjkuMTc1oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDGRvaC50aWFyLmFwcAovZG5zLXF1ZXJ5

## thegreatazizi-all-e96337c6b950

TheGreatAzizi All.
Full mixed resolver pool.
DNSSEC validation.
DoH URL: https://dns.theazizi.ir/dns-query

sdns://AgEAAAAAAAAADjE3Mi42Ny4yMDAuMTM0IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zD2Rucy50aGVheml6aS5pcgovZG5zLXF1ZXJ5

## uncensoreddns-9ab18b5f623e

UncensoredDNS.
Support DoT & DoQ
DNSSEC validation.
DoH URL: https://anycast.uncensoreddns.org/dns-query

sdns://AgEAAAAAAAAADjkxLjIzOS4xMDAuMTAwoIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuGWFueWNhc3QudW5jZW5zb3JlZGRucy5vcmcKL2Rucy1xdWVyeQ

## unruly-citizen-4071ad049f10

Unruly Citizen.
support DoT & DoQ
No logging, No filtering, DNSSEC validation.
DoH URL: https://xyz01-srv.unrulycitizen.com/dns-query

sdns://AgcAAAAAAAAADDQ1Ljc5LjE2My41MqCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLht4eXowMS1zcnYudW5ydWx5Y2l0aXplbi5jb20KL2Rucy1xdWVyeQ

## unx-io-987e19e62c9c

unx.io.
Block ads, use Cloudflare upstream, support DoT
DNSSEC validation.
DoH URL: https://dns.unx.io/dns-query

sdns://AgEAAAAAAAAADzIwNi4xODkuMjQwLjE1N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgpkbnMudW54LmlvCi9kbnMtcXVlcnk

## usable-privacy-04f47a38f9c0

Usable Privacy.
Block ads, support DoT
DNSSEC validation.
DoH URL: https://adfree.usableprivacy.net/dns-query

sdns://AgEAAAAAAAAADTc4LjQ3LjE2My4xNDGgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4YYWRmcmVlLnVzYWJsZXByaXZhY3kubmV0Ci9kbnMtcXVlcnk

## v-recipes-4fad62193a67

v.recipes.
All variants benefit from anycast network, per-request pacing, and some more optimizations (DoH3, caching, etc.). See the real-time DNS metrics and performance data for information such as Cache Hit Rate, Requests Over Time, and more. Check the page directly for other information such as notes and technical details.
DNSSEC validation.
DoH URL: https://v.recipes/dns-adblock

sdns://AgEAAAAAAAAACzEwNC4yNi40LjY3IG5ioO_WCgTZPy-GS1REJxemZsA4yMcFRq9jGeT0ai9zCXYucmVjaXBlcwwvZG5zLWFkYmxvY2s

## v-recipes-a44e7804afab

v.recipes.
All variants benefit from anycast network, per-request pacing, and some more optimizations (DoH3, caching, etc.). See the real-time DNS metrics and performance data for information such as Cache Hit Rate, Requests Over Time, and more. Check the page directly for other information such as notes and technical details.
DNSSEC validation.
DoH URL: https://v.recipes/dns-ecs

sdns://AgEAAAAAAAAADTE3Mi42Ny42OS4yMDAgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MJdi5yZWNpcGVzCC9kbnMtZWNz

## v-recipes-unfiltered-b3193003da7e

v.recipes Unfiltered.
All variants benefit from anycast network, per-request pacing, and some more optimizations (DoH3, caching, etc.). See the real-time DNS metrics and performance data for information such as Cache Hit Rate, Requests Over Time, and more. Check the page directly for other information such as notes and technical details.
No filtering, DNSSEC validation.
DoH URL: https://v.recipes/dns-query

sdns://AgUAAAAAAAAADTE3Mi42Ny42OS4yMDAgbmKg79YKBNk_L4ZLVEQnF6ZmwDjIxwVGr2MZ5PRqL3MJdi5yZWNpcGVzCi9kbnMtcXVlcnk

## vaioswolke-xyz-eb10c427d581

vaioswolke.xyz.
No additional information provided.
DNSSEC validation.
DoH URL: https://dns.vaioswolke.xyz/dns-query

sdns://AgEAAAAAAAAADzEzNS4xODEuMTQ0LjE1N6CMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLhJkbnMudmFpb3N3b2xrZS54eXoKL2Rucy1xdWVyeQ

## waringer-atg-de-9a6727516366

waringer-atg.de.
No additional information provided.
DNSSEC validation.
DoH URL: https://abel.waringer-atg.de/dns-query

sdns://AgEAAAAAAAAADjE4NS4xODMuMTU5LjM0oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuFGFiZWwud2FyaW5nZXItYXRnLmRlCi9kbnMtcXVlcnk

## wikimedia-dns-90b4e4713ea5

Wikimedia DNS.
No filtering, no ECS except for Wikimedia-run servers, QNAME minimization enabled, DNSSEC validation enforced. Requests are served by the nearest Wikimedia data center, support DoT
No filtering, DNSSEC validation.
DoH URL: https://wikimedia-dns.org/dns-query

sdns://AgUAAAAAAAAADjE4NS43MS4xMzguMTM4oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuEXdpa2ltZWRpYS1kbnMub3JnCi9kbnMtcXVlcnk

## w3c-tag-5d766b94508c

W3C TAG.
Support DoT
DNSSEC validation.
DoH URL: https://dns.w3ctag.org/dns-query

sdns://AgEAAAAAAAAADjE3Mi4yMzIuNTAuMTE2oIxQM5c__k_x7wqpKYT8kygbp6knjvi_ZBImuJjRDU50oDadHPhY4wnAKqKCTDdj4SwFl14DKRv_K7RiVnvL6T8hIDLtuxHMJY--M8LNJKFJJw8L5vRG9XJks70cJbmFMycuDmRucy53M2N0YWcub3JnCi9kbnMtcXVlcnk

## yunzheng-lab-dns-666044ebe27d

YunZheng LAB DNS.
Anycast, DNSSEC validation, no logging, support DoT & DoQ. Run by a non-profit research lab (AS204921)
No logging, DNSSEC validation.
DoH URL: https://filter.dns.yunzheng.space/dns-query

sdns://AgMAAAAAAAAADTE3Ny4xNzcuODMuODSgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4ZZmlsdGVyLmRucy55dW56aGVuZy5zcGFjZQovZG5zLXF1ZXJ5

## yunzheng-lab-dns-unfiltered-8129b2c2fa8d

YunZheng LAB DNS Unfiltered.
Anycast, DNSSEC validation, no logging, support DoT & DoQ. Run by a non-profit research lab (AS204921)
No logging, No filtering, DNSSEC validation.
DoH URL: https://dns.yunzheng.space/dns-query

sdns://AgcAAAAAAAAADTE3Ny4xNzcuODMuODOgjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SZG5zLnl1bnpoZW5nLnNwYWNlCi9kbnMtcXVlcnk

## zdn-ro-030e96064c8b

zdn.ro.
Block ads, use Cloudflare upstream and AdGuard browsing security web service, support DoT & DoQ
DNSSEC validation.
DoH URL: https://zdn.ro/dns-query

sdns://AgEAAAAAAAAADDg5LjQzLjE3NC4xMKCMUDOXP_5P8e8KqSmE_JMoG6epJ474v2QSJriY0Q1OdKA2nRz4WOMJwCqigkw3Y-EsBZdeAykb_yu0YlZ7y-k_ISAy7bsRzCWPvjPCzSShSScPC-b0RvVyZLO9HCW5hTMnLgZ6ZG4ucm8KL2Rucy1xdWVyeQ

## 4netguides-d3dde8637e31

4NetGuides.
Block ads, support DoT
DNSSEC validation.
DoH URL: https://ns2.4netguides.org/dns-query

sdns://AgEAAAAAAAAADTk0LjE2LjExNy4xMDegjFAzlz_-T_HvCqkphPyTKBunqSeO-L9kEia4mNENTnSgNp0c-FjjCcAqooJMN2PhLAWXXgMpG_8rtGJWe8vpPyEgMu27Ecwlj74zws0koUknDwvm9Eb1cmSzvRwluYUzJy4SbnMyLjRuZXRndWlkZXMub3JnCi9kbnMtcXVlcnk
