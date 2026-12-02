# DNS-over-HTTPS
This repository host files generated from [DNS-over-HTTPS wiki](https://github.com/curl/curl/wiki/DNS-over-HTTPS).

### [doh-servers.json](data/doh-servers.hson): Server list as JSON format

- `id`: hash value of base_url
- `name`: DOH server name
- `working/flag_*`: boolean
- `comment`: comment

```
    {
      "id": "9bc3c7affa7c",
      "name": "AdFilter",
      "base_url":"https://per.adfilter.net/dns-query",
      "working": true,
      "flag_nolog": false,
      "flag_nofilter": false,
      "flag_dnssec": true,
      "comment": "Adblocking, aggregated statistics kept for 30 days. Also support DoT"
    },
```
