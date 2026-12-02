#!/usr/bin/env python3
"""Extract individual DoH endpoints from curl's DNS-over-HTTPS wiki."""

import hashlib
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import requests

WIKI_URL = "https://raw.githubusercontent.com/wiki/curl/curl/DNS-over-HTTPS.md"
OUTPUT = Path("data/doh-servers.json")


def make_id(base_url: str) -> str:
    """Return a stable ID based only on the normalized endpoint URL."""
    parsed = urlsplit(base_url.strip())

    scheme = parsed.scheme.lower()
    hostname = (parsed.hostname or "").lower()
    port = parsed.port

    if port and not (
        (scheme == "https" and port == 443)
        or (scheme == "http" and port == 80)
    ):
        # Preserve IPv6 host syntax when rebuilding the netloc.
        if ":" in hostname and not hostname.startswith("["):
            hostname = f"[{hostname}]"
        hostname = f"{hostname}:{port}"

    normalized = urlunsplit((
        scheme,
        hostname,
        parsed.path or "/",
        parsed.query,
        parsed.fragment,
    ))

    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()[:12]


def split_markdown_row(line: str) -> list[str]:
    """Split a Markdown table row on unescaped pipe characters."""
    line = line.strip()

    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith(r"\|"):
        line = line[:-1]

    cells = []
    current = []
    escaped = False

    for char in line:
        if char == "|" and not escaped:
            cells.append("".join(current).strip())
            current = []
        else:
            current.append(char)

        if char == "\\" and not escaped:
            escaped = True
        else:
            escaped = False

    cells.append("".join(current).strip())
    return cells


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(
        re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) is not None
        for cell in cells
    )


def clean_markdown_text(value: str) -> str:
    """Remove simple Markdown formatting while preserving link labels."""
    value = html.unescape(value)
    value = re.sub(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)", r"\1", value)
    value = re.sub(r"<br\s*/?>", " ", value, flags=re.IGNORECASE)
    value = re.sub(r"[*`_]", "", value)
    return re.sub(r"\s+", " ", value).strip()


def extract_urls(value: str) -> list[str]:
    """Extract every distinct HTTP(S) URL from a table cell."""
    value = html.unescape(value)

    # Extract Markdown link destinations first.
    urls = re.findall(
        r"\[[^\]]*\]\((https?://[^)\s]+)\)",
        value,
        flags=re.IGNORECASE,
    )

    # Also support bare URLs and autolinks.
    without_markdown_links = re.sub(
        r"\[[^\]]*\]\((?:[^()]|\([^()]*\))*\)",
        " ",
        value,
    )
    urls.extend(
        re.findall(
            r"https?://[^\s<>|)\]]+",
            without_markdown_links,
            flags=re.IGNORECASE,
        )
    )

    cleaned = []
    for url in urls:
        url = url.strip().rstrip(".,;")
        if url.startswith(("http://", "https://")) and url not in cleaned:
            cleaned.append(url)

    return cleaned


def parse_markdown_table(markdown: str) -> list[dict[str, str]]:
    """Find and parse the publicly available servers Markdown table."""
    lines = markdown.splitlines()
    header_index = None
    headers = None

    for index, line in enumerate(lines):
        if "|" not in line:
            continue

        cells = split_markdown_row(line)
        normalized = [clean_markdown_text(cell).lower() for cell in cells]

        if (
            any("who runs it" in cell for cell in normalized)
            and any("base url" in cell for cell in normalized)
        ):
            header_index = index
            headers = normalized
            break

    if header_index is None or headers is None:
        raise RuntimeError(
            "Could not find the DoH servers Markdown table header. "
            "The source wiki may have changed its table format."
        )

    def find_column(fragment: str) -> int:
        for index, header in enumerate(headers):
            if fragment in header:
                return index
        raise RuntimeError(f"Missing expected table column: {fragment}")

    name_col = find_column("who runs it")
    url_col = find_column("base url")
    working_col = find_column("working")
    comment_col = find_column("comment")

    parsed_rows = []

    for line_number, line in enumerate(lines[header_index + 1:], start=header_index + 2):
        stripped = line.strip()

        if not stripped:
            continue

        if "|" not in stripped:
            # Some wiki entries wrap comments onto a following line.
            if parsed_rows:
                parsed_rows[-1]["comment"] += " " + stripped
            continue

        cells = split_markdown_row(stripped)

        if is_separator_row(cells):
            continue

        required_max = max(name_col, url_col, working_col, comment_col)
        if len(cells) <= required_max:
            # Ignore non-table prose rather than accidentally treating it as data.
            continue

        parsed_rows.append({
            "name": cells[name_col],
            "url_cell": cells[url_col],
            "working_cell": cells[working_col],
            "comment": cells[comment_col],
            "source_line": str(line_number),
        })

    if not parsed_rows:
        raise RuntimeError("The DoH table was found, but no data rows were parsed.")

    return parsed_rows


def extract_flags(comment: str) -> dict[str, bool | None]:
    """Infer flags conservatively from the provider's comment."""
    text = clean_markdown_text(comment).lower()

    nolog = None
    if re.search(
        r"\b(no logging|no log(?:ging)?|does not log|don't log|do not log|no query logging)\b",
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

    # A mere mention of DNSSEC does not prove validation is enabled.
    dnssec = None
    if re.search(r"\b(dnssec validation|validates dnssec|dnssec validating)\b", text):
        dnssec = True
    elif re.search(r"\b(dnssec disabled|does not validate dnssec|no dnssec validation)\b", text):
        dnssec = False

    return {
        "flag_nolog": nolog,
        "flag_nofilter": nofilter,
        "flag_dnssec": dnssec,
    }


def is_working_mark(value: str) -> bool:
    value = html.unescape(value).lower()
    return any(mark in value for mark in (
        "✔", "✓", "☑", ":heavy_check_mark:",
        ":white_check_mark:", "[x]", "[ x ]",
    ))


def main() -> None:
    response = requests.get(
        WIKI_URL,
        timeout=30,
        headers={"User-Agent": "DNS-over-HTTPS-list-updater/1.0"},
    )
    response.raise_for_status()

    rows = parse_markdown_table(response.text)

    servers = []
    seen_ids = set()

    for row in rows:
        name = clean_markdown_text(row["name"])

        # Skip alphabetic section headings and rows without an endpoint.
        if not name or re.fullmatch(r"[A-Z]", name, flags=re.IGNORECASE):
            continue

        urls = extract_urls(row["url_cell"])
        if not urls:
            continue

        comment = clean_markdown_text(row["comment"])
        working = is_working_mark(row["working_cell"])
        flags = extract_flags(comment)

        # One JSON record per endpoint, even for providers with multiple URLs.
        for url in urls:
            server_id = make_id(url)

            if server_id in seen_ids:
                continue

            seen_ids.add(server_id)
            servers.append({
                "id": server_id,
                "name": name,
                "base_url": [url],
                "working": working,
                **flags,
                "comment": comment,
            })

    if not servers:
        raise RuntimeError(
            "The table was parsed, but no HTTP(S) DoH endpoints were extracted."
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps({"servers": servers}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(servers)} DoH endpoints to {OUTPUT}")


if __name__ == "__main__":
    main()
