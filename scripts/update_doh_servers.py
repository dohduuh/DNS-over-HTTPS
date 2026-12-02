
# scripts/update_doh_servers.py

import hashlib
import json
import re
from pathlib import Path

import requests
from bs4 import BeautifulSoup

WIKI_URL = "https://github.com/curl/curl/wiki/DNS-over-HTTPS"
OUTPUT = Path("data/doh-servers.json")


def cell_text(cell):
    return " ".join(cell.stripped_strings)


def make_id(base_url):
    # Normalize URL: lowercase scheme/host and remove default ports.
    from urllib.parse import urlsplit, urlunsplit

    parsed = urlsplit(base_url.strip())

    scheme = parsed.scheme.lower()
    hostname = (parsed.hostname or "").lower()
    port = parsed.port

    if port and not (
        (scheme == "https" and port == 443)
        or (scheme == "http" and port == 80)
    ):
        hostname = f"{hostname}:{port}"

    normalized = urlunsplit((
        scheme,
        hostname,
        parsed.path or "/",
        parsed.query,
        parsed.fragment,
    ))

    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:12]


def extract_flags(comment):
    text = comment.lower()

    nolog = None
    if re.search(
        r"\b(no logging|no log(?:ging)?|does not log|no query logging)\b",
        text,
    ):
        nolog = True
    elif re.search(r"\b(logs?|logging|logged)\b", text):
        nolog = False

    nofilter = None
    if re.search(r"\b(unfiltered|no filtering|no filter(?:ing)?)\b", text):
        nofilter = True
    elif re.search(r"\b(filter(?:s|ed|ing)?|blocking|blocks|block)\b", text):
        nofilter = False

    dnssec = None
    if re.search(r"\bdnssec\b", text):
        dnssec = True

    return {
        "flag_nolog": nolog,
        "flag_nofilter": nofilter,
        "flag_dnssec": dnssec,
    }


def main():
    response = requests.get(WIKI_URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    target_table = None

    for table in soup.find_all("table"):
        headers = [
            cell_text(th).lower()
            for th in table.find_all("th")
        ]

        if (
            len(headers) >= 4
            and "who runs it" in headers[0]
            and "base url" in headers[1]
        ):
            target_table = table
            break

    if target_table is None:
        raise RuntimeError("Could not find the DoH servers table")

    servers = []
    seen = set()

    for row in target_table.find_all("tr"):
        cells = row.find_all(["td", "th"], recursive=False)

        if len(cells) < 4:
            continue

        name_cell, url_cell, working_cell, comment_cell = cells[:4]

        name_links = name_cell.find_all("a")
        name = (
            name_links[0].get_text(" ", strip=True)
            if name_links
            else cell_text(name_cell)
        )

        # Extract each endpoint independently.
        urls = list(dict.fromkeys(
            link["href"]
            for link in url_cell.find_all("a", href=True)
            if link["href"].startswith(("https://", "http://"))
        ))

        if not name or not urls:
            continue

        comment = cell_text(comment_cell)
        working_text = cell_text(working_cell)

        working = (
            "✔" in working_text
            or "✓" in working_text
        )

        flags = extract_flags(comment)

        for url in urls:
            server_id = make_id(url)

            # Avoid duplicate provider/endpoint records.
            if server_id in seen:
                continue

            seen.add(server_id)

            servers.append({
                "id": server_id,
                "name": name,
                "base_url": [url],
                "working": working,
                **flags,
                "comment": comment,
            })

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT.write_text(
        json.dumps(
            {"servers": servers},
            indent=2,
            ensure_ascii=False,
        ) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(servers)} endpoints to {OUTPUT}")


if __name__ == "__main__":
    main()
