#!/usr/bin/env python3
"""Extract individual DoH endpoints and their flags from curl's wiki."""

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
    """Create a stable 12-character SHA-256 ID from the normalized URL."""
    parsed = urlsplit(base_url.strip())
    scheme = parsed.scheme.lower()
    hostname = (parsed.hostname or "").lower()
    port = parsed.port

    if ":" in hostname and not hostname.startswith("["):
        hostname = f"[{hostname}]"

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


def split_markdown_row(line: str) -> list[str]:
    """Split a Markdown table row, respecting escaped pipe characters."""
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


def clean_text(value: str) -> str:
    """Convert basic Markdown/HTML cell content to readable text."""
    value = html.unescape(value)
    value = re.sub(r"<br\s*/?>", " ", value, flags=re.IGNORECASE)
    value = re.sub(r"\[([^\]]+)\]\((?:[^()]|\([^()]*\))*\)", r"\1", value)
    value = re.sub(r"[*`_]", "", value)
    return re.sub(r"\s+", " ", value).strip()


def extract_urls(value: str) -> list[str]:
    """Extract endpoint URLs from a DOH URL cell, preserving their order."""
    value = html.unescape(value)
    urls = re.findall(r"https?://[^\s<>|)\]]+", value, flags=re.IGNORECASE)

    result = []
    for url in urls:
        url = url.strip().rstrip(".,;")
        if url not in result:
            result.append(url)
    return result


def parse_flag_values(value: str) -> list[bool | None]:
    """Read explicit GitHub Markdown status symbols from a cell."""
    value = html.unescape(value).lower()
    tokens = re.findall(
        r":heavy_check_mark:|:white_check_mark:|:x:|:heavy_multiplication_x:|"
        r"✓|✔️?|☑|✗|✘|❌",
        value,
    )

    parsed = []
    for token in tokens:
        if token in (
            ":heavy_check_mark:", ":white_check_mark:",
            "✓", "✔", "✔️", "☑",
        ):
            parsed.append(True)
        else:
            parsed.append(False)

    return parsed


def parse_single_flag(value: str) -> bool | None:
    values = parse_flag_values(value)
    if not values:
        return None

    # A shared flag column should normally have one value.
    # If repeated values disagree, treat the flag as unknown.
    if any(item != values[0] for item in values):
        return None
    return values[0]


def is_separator_row(cells: list[str]) -> bool:
    return bool(cells) and all(
        re.fullmatch(r":?-{3,}:?", cell.replace(" ", "")) is not None
        for cell in cells
    )


def parse_markdown_table(markdown: str) -> list[dict[str, str]]:
    """Parse the current seven-column public DoH server table."""
    lines = markdown.splitlines()
    header_index = None
    headers = None

    for index, line in enumerate(lines):
        if "|" not in line:
            continue

        cells = split_markdown_row(line)
        normalized = [clean_text(cell).lower().rstrip("?") for cell in cells]

        # Current wiki header: Name | DOH URL | Working | No Logging? |
        # No Filter? | DNSSEC? | Comment
        if (
            "name" in normalized
            and any(header in ("doh url", "dohurl") for header in normalized)
            and "working" in normalized
            and "no logging" in normalized
            and "no filter" in normalized
            and "dnssec" in normalized
            and "comment" in normalized
        ):
            header_index = index
            headers = normalized
            break

    if header_index is None or headers is None:
        raise RuntimeError(
            "Could not find the current seven-column DoH table header. "
            "Expected: Name, DOH URL, Working, No Logging?, No Filter?, "
            "DNSSEC?, Comment. Check the source wiki format."
        )

    def column_index(name: str) -> int:
        try:
            return headers.index(name)
        except ValueError as exc:
            raise RuntimeError(f"Missing DoH table column: {name}") from exc

    columns = {
        "name": column_index("name"),
        "url_cell": column_index("doh url") if "doh url" in headers else column_index("dohurl"),
        "working_cell": column_index("working"),
        "nolog_cell": column_index("no logging"),
        "nofilter_cell": column_index("no filter"),
        "dnssec_cell": column_index("dnssec"),
        "comment": column_index("comment"),
    }
    expected_count = len(headers)

    rows = []
    for line in lines[header_index + 1:]:
        stripped = line.strip()
        if not stripped:
            continue

        if "|" not in stripped:
            # Physical continuation lines belong to the preceding comment.
            if rows:
                rows[-1]["comment"] += " " + stripped
            continue

        cells = split_markdown_row(stripped)
        if is_separator_row(cells):
            continue

        # Ignore blank table lines. Some wiki rows continue the previous
        # comment on a separate physical line, with only one cell.
        if len(cells) == 1 and not cells[0].strip():
            continue

        if len(cells) < expected_count:
            if rows:
                rows[-1]["comment"] += " " + " ".join(cells)
            continue

        row = {key: cells[index] for key, index in columns.items()}
        rows.append(row)

    if not rows:
        raise RuntimeError("Found the DoH table header, but parsed no data rows.")

    return rows


def working_for_endpoint(values: list[bool | None], endpoint_index: int,
                          endpoint_count: int) -> bool | None:
    if not values:
        return None
    if len(values) == 1:
        return values[0]
    if len(values) == endpoint_count:
        return values[endpoint_index]
    if endpoint_index < len(values):
        return values[endpoint_index]
    return None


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
        name = clean_text(row["name"])

        # Ignore alphabetical section headings such as **A**, **B**, etc.
        if not name or re.fullmatch(r"[A-Z]", name, flags=re.IGNORECASE):
            continue

        urls = extract_urls(row["url_cell"])
        if not urls:
            continue

        working_values = parse_flag_values(row["working_cell"])
        flag_nolog = parse_single_flag(row["nolog_cell"])
        flag_nofilter = parse_single_flag(row["nofilter_cell"])
        flag_dnssec = parse_single_flag(row["dnssec_cell"])
        comment = clean_text(row["comment"])

        for endpoint_index, url in enumerate(urls):
            server_id = make_id(url)

            # IDs are URL-based, so repeated endpoint URLs share an ID.
            if server_id in seen_ids:
                continue
            seen_ids.add(server_id)

            servers.append({
                "id": server_id,
                "name": name,
                "base_url": [url],
                "working": working_for_endpoint(
                    working_values, endpoint_index, len(urls)
                ),
                "flag_nolog": flag_nolog,
                "flag_nofilter": flag_nofilter,
                "flag_dnssec": flag_dnssec,
                "comment": comment,
            })

    if not servers:
        raise RuntimeError("Parsed the table, but found no DoH endpoint URLs.")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps({"servers": servers}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"Wrote {len(servers)} DoH endpoints to {OUTPUT}")


if __name__ == "__main__":
    main()
