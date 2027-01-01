# DNS-over-HTTPS

[![Update DoH server list](https://github.com/dohduuh/DNS-over-HTTPS/actions/workflows/update-doh-servers.yml/badge.svg)](https://github.com/dohduuh/DNS-over-HTTPS/actions/workflows/update-doh-servers.yml)

This repository host files generated from [DNS-over-HTTPS wiki](https://github.com/curl/curl/wiki/DNS-over-HTTPS).

---

### [doh-servers.json](data/doh-servers.json): Server list as JSON format

- `id`: hash value of base_url
- `name`: DOH server name
- `flag_*`,`active`: boolean
- `comment`: comment

```
Example {
      "id": "9bc3c7affa7c",
      "name": "AdFilter",
      "base_url":"https://per.adfilter.net/dns-query",
      "flag_nolog": false,
      "flag_nofilter": false,
      "flag_dnssec": true,
      "comment": "Adblocking, aggregated statistics kept for 30 days. Also support DoT",
      "active": true
    },
```

### [doh-servers.md](data/doh-servers.md): Server list as DNS Stamp

For `dnscrypt-proxy` clients.
Add this to the [sources] section of your `dnscrypt-proxy.toml` configuration file like this:

```
[sources]
    [sources.'doh-wiki-servers']
    urls = ['https://raw.githubusercontent.com/dohduuh/DNS-over-HTTPS/refs/heads/main/data/doh-servers.md']
    minisign_key = 'RWRB6dGlvqOeI2Dx9yiNxgpcl2HoKwGgiT4ro2jA+h0rIY4lP8Gg5MZK'
    cache_file = 'doh-wiki-servers.md'
```
