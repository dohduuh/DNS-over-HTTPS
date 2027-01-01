#!/usr/bin/env python3
"""Extract individual DoH endpoints and their flags from curl's wiki."""

import base64
import hashlib
import html
import json
import re
import socket
import select
import subprocess
import time
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import requests
from cryptography import x509
from cryptography.x509 import ExtensionNotFound
from OpenSSL import SSL, crypto

WIKI_URL = "https://raw.githubusercontent.com/wiki/curl/curl/DNS-over-HTTPS.md"
OUTPUT = Path("data/doh-servers.json")
MARKDOWN_OUTPUT = Path("data/doh-servers.md")

# Replace this with the public key from your own Minisign key pair.
# Do not use the DNSCrypt project key unless you own its matching secret key.
MINISIGN_PUBLIC_KEY = "RWRB6dGlvqOeI2Dx9yiNxgpcl2HoKwGgiT4ro2jA+h0rIY4lP8Gg5MZK"
DOH_TEST_DNS_QUERY = "AAABAAABAAAAAAAAA3d3dwVpY2FubgNvcmcAAAEAAQ"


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
    """Parse the DoH server table, with or without the legacy Working column."""
    lines = markdown.splitlines()
    header_index = None
    headers = None

    for index, line in enumerate(lines):
        if "|" not in line:
            continue

        cells = split_markdown_row(line)
        normalized = [clean_text(cell).lower().rstrip("?") for cell in cells]

        # The wiki no longer publishes a Working column. Keep parsing older
        # snapshots too, but never require or emit that legacy field.
        if (
            "name" in normalized
            and any(header in ("doh url", "dohurl") for header in normalized)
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
            "Could not find the DoH table header. Expected: Name, DOH URL, "
            "No Logging?, No Filter?, DNSSEC?, Comment."
        )

    def column_index(name: str) -> int:
        try:
            return headers.index(name)
        except ValueError as exc:
            raise RuntimeError(f"Missing DoH table column: {name}") from exc

    columns = {
        "name": column_index("name"),
        "url_cell": column_index("doh url") if "doh url" in headers else column_index("dohurl"),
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

        # The curl wiki places explanatory notes and several other Markdown
        # tables after the resolver table. Some of those lines look like
        # continuation text or valid table rows, so stop at its explicit
        # terminator instead of consuming unrelated sections as resolver data.
        if stripped.lower() == "<!-- end of table -->":
            break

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


def flag_text(value: bool | None) -> str:
    """Render a tri-state flag as readable Markdown text."""
    if value is True:
        return ":heavy_check_mark:"
    if value is False:
        return ":x:"
    return "?"


def _lp(value: bytes) -> bytes:
    """Encode a DNS stamp length-prefixed byte string."""
    if len(value) > 255:
        raise ValueError("DNS stamp field is longer than 255 bytes")
    return bytes((len(value),)) + value


# TBS SHA-256 pins published by Let's Encrypt. Keep in sync with
# dnscrypt-resolvers/utils/lets_encrypt.py.
LETS_ENCRYPT_HASHES = [
    bytes.fromhex("8c5033973ffe4ff1ef0aa92984fc93281ba7a9278ef8bf641226b898d10d4e74"),
    bytes.fromhex("369d1cf858e309c02aa2824c3763e12c05975e03291bff2bb462567bcbe93f21"),
    bytes.fromhex("32edbb11cc258fbe33c2cd24a149270f0be6f446f57264b3bd1c25b98533272e"),
]


def resolve_host(hostname: str, port: int) -> list[str]:
    """Resolve a DoH hostname and return unique IPs, IPv4 first."""
    results = socket.getaddrinfo(hostname, port, type=socket.SOCK_STREAM)
    ipv4, ipv6 = [], []
    for family, _, _, _, sockaddr in results:
        ip = sockaddr[0]
        target = ipv4 if family == socket.AF_INET else ipv6
        if ip not in target:
            target.append(ip)
    return ipv4 + ipv6


def _parse_der_length(data: bytes, offset: int) -> tuple[int, int]:
    if data[offset] < 0x80:
        return data[offset], 1
    count = data[offset] & 0x7f
    length = int.from_bytes(data[offset + 1:offset + 1 + count], "big")
    return length, 1 + count


def _tbs_sha256(cert_der: bytes) -> bytes:
    """Return SHA-256 of the X.509 TBSCertificate, as dnscrypt-proxy expects."""
    if not cert_der or cert_der[0] != 0x30:
        raise ValueError("Invalid DER certificate")
    _, outer_len_size = _parse_der_length(cert_der, 1)
    tbs_start = 1 + outer_len_size
    if cert_der[tbs_start] != 0x30:
        raise ValueError("Invalid TBSCertificate sequence")
    tbs_len, tbs_len_size = _parse_der_length(cert_der, tbs_start + 1)
    tbs_end = tbs_start + 1 + tbs_len_size + tbs_len
    return hashlib.sha256(cert_der[tbs_start:tbs_end]).digest()


def fetch_peer_chain(ip: str, port: int, hostname: str, timeout: float = 15):
    """Connect to a resolved IP using the original hostname as TLS SNI."""
    context = SSL.Context(SSL.TLS_CLIENT_METHOD)
    context.set_default_verify_paths()
    context.set_verify(SSL.VERIFY_PEER, lambda *args: True)

    sock = socket.create_connection((ip, port), timeout=timeout)
    sock.setblocking(False)
    conn = SSL.Connection(context, sock)
    conn.set_tlsext_host_name(hostname.encode("ascii"))
    conn.set_connect_state()
    deadline = time.monotonic() + timeout

    try:
        while True:
            try:
                conn.do_handshake()
                break
            except SSL.WantReadError:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("TLS handshake timed out")
                select.select([sock], [], [], remaining)
            except SSL.WantWriteError:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("TLS handshake timed out")
                select.select([], [sock], [], remaining)

        chain = conn.get_peer_cert_chain()
        if not chain:
            raise RuntimeError("TLS server did not provide a certificate chain")

        certs = []
        for cert in chain:
            der = crypto.dump_certificate(crypto.FILETYPE_ASN1, cert)
            parsed = cert.to_cryptography()
            subject = cert.get_subject()
            try:
                is_ca = parsed.extensions.get_extension_for_class(
                    x509.BasicConstraints
                ).value.ca
            except ExtensionNotFound:
                is_ca = False
            certs.append({
                "hash": _tbs_sha256(der),
                "is_ca": is_ca,
                "self_issued": parsed.subject == parsed.issuer,
                "organization": subject.O or "",
            })
        return certs
    finally:
        try:
            conn.shutdown()
        except Exception:
            pass
        sock.close()


def lookup_doh_metadata(hostname: str, port: int) -> tuple[str, list[bytes]]:
    """Resolve the hostname and derive dnscrypt-proxy-compatible CA pins."""
    ips = resolve_host(hostname, port)
    if not ips:
        raise RuntimeError(f"No IP addresses found for {hostname}")

    # Match utils/add-doh-ip.py: put a resolved address in the stamp's addr field.
    ip = ips[0]
    chain = fetch_peer_chain(ip, port, hostname)
    selected = next(
        (
            cert for cert in reversed(chain)
            if cert["is_ca"] and not cert["self_issued"]
        ),
        None,
    )
    if selected is None:
        raise RuntimeError("TLS chain has no non-root CA certificate sent by the server")

    # Match utils/lets_encrypt.py: Let's Encrypt stamps pin all supported chain hashes.
    if any(cert["is_ca"] and cert["organization"] == "Let's Encrypt" for cert in chain):
        return ip, LETS_ENCRYPT_HASHES

    return ip, [selected["hash"]]


def make_doh_stamp(server: dict) -> str:
    """Build a DoH stamp with a resolved IP and a TLS CA certificate pin."""
    parsed = urlsplit(server["base_url"])
    if parsed.scheme.lower() != "https" or not parsed.hostname:
        raise ValueError(f"Not a valid HTTPS resolver URL: {server['base_url']}")

    hostname = parsed.hostname.encode("idna").decode("ascii")
    port = parsed.port or 443
    stamp_address, hashes = lookup_doh_metadata(hostname, port)

    if ":" in stamp_address and not stamp_address.startswith("["):
        stamp_address = f"[{stamp_address}]"
    if port != 443:
        stamp_address = f"{stamp_address}:{port}"

    path = parsed.path or "/"
    props = 0
    if server.get("flag_dnssec") is True:
        props |= 1 << 0
    if server.get("flag_nolog") is True:
        props |= 1 << 1
    if server.get("flag_nofilter") is True:
        props |= 1 << 2

    # VLP-encode one or more SHA-256 TBS certificate hashes.
    hash_field = b""
    for index, cert_hash in enumerate(hashes):
        length = len(cert_hash) | (0x80 if index < len(hashes) - 1 else 0)
        hash_field += bytes((length,)) + cert_hash

    payload = (
        b"\x02"
        + props.to_bytes(8, "little")
        + _lp(stamp_address.encode("utf-8"))
        + hash_field
        + _lp(hostname.encode("utf-8"))
        + _lp(path.encode("utf-8"))
    )
    encoded = base64.urlsafe_b64encode(payload).decode("ascii").rstrip("=")
    return "sdns://" + encoded


def check_doh_active(server: dict) -> bool:
    """Check whether the resolver answers a DNS wire-format query over DoH."""
    separator = "&" if "?" in server["base_url"] else "?"
    url = f"{server['base_url']}{separator}dns={DOH_TEST_DNS_QUERY}"
    try:
        result = subprocess.run(
            [
                "curl", "-v",
                "--max-time", "15",
                "--output", "/dev/null",
                "--write-out", "%{http_code}",
                "-H", "Accept: application/dns-message",
                url,
            ],
            capture_output=True,
            text=True,
            timeout=20,
            check=False,
        )
        status_code = result.stdout.strip()
        active = result.returncode == 0 and status_code.startswith("2")
        if not active:
            print(
                f"Inactive DoH endpoint {server['base_url']}: "
                f"curl exit={result.returncode}, HTTP={status_code or 'unknown'}"
            )
        return active
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"DoH active check failed for {server['base_url']}: {error}")
        return False


def markdown_slug(value: str) -> str:
    """Create a simple lowercase heading slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "resolver"


def render_markdown(servers: list[dict]) -> str:
    """Render DoH resolver sections with DNS stamps, like public-resolvers.md."""
    if not MINISIGN_PUBLIC_KEY or MINISIGN_PUBLIC_KEY.startswith("REPLACE_"):
        raise RuntimeError(
            "Set MINISIGN_PUBLIC_KEY in scripts/update_doh_servers.py "
            "to the public key from your own Minisign key pair."
        )

    lines = [
        "# doh-wiki-servers",
        "",
        "Public DNS-over-HTTPS resolvers",
        "https://github.com/dohduuh/DNS-over-HTTPS",
        "",
        "Adjust the `require_*` options in dnscrypt-proxy to filter that list",
        "according to your needs.",
        "",
        "To use that list, add this to the `[sources]` section of your",
        "`dnscrypt-proxy.toml` configuration file:",
        "",
        "    [sources.'doh-wiki-servers']",
        "    urls = ['https://raw.githubusercontent.com/dohduuh/DNS-over-HTTPS/refs/heads/main/data/doh-servers.md']",
        f"    minisign_key = '{MINISIGN_PUBLIC_KEY}'",
        "    cache_file = 'doh-wiki-servers.md'",
        "",
        "--",
        "",
    ]

    for server in servers:
        name = server.get("name", "Unknown resolver")
        endpoint_id = server.get("id", "")
        heading = f"{markdown_slug(name)}-{endpoint_id}" if endpoint_id else markdown_slug(name)
        comment = server.get("comment") or "No additional information provided."
        if server.get("active") is not True:
            continue

        stamp = server.get("_stamp")
        if not stamp:
            # Defensive fallback for callers that provide already-active servers.
            try:
                stamp = make_doh_stamp(server)
            except Exception as error:
                print(f"Skipping {server.get('base_url', '')} in Markdown: {error}")
                continue

        properties = []
        if server.get("flag_nolog") is True:
            properties.append("No logging")
        if server.get("flag_nofilter") is True:
            properties.append("No filtering")
        if server.get("flag_dnssec") is True:
            properties.append("DNSSEC validation")
        property_text = ", ".join(properties) if properties else "No properties confirmed"

        lines.extend([
            f"## {heading}",
            "",
            f"{name}.",
            comment,
            f"{property_text}.",
            "",
        ])
        lines.append(stamp)
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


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
                "base_url": url,
                "flag_nolog": flag_nolog,
                "flag_nofilter": flag_nofilter,
                "flag_dnssec": flag_dnssec,
                "comment": comment,
            })

    if not servers:
        raise RuntimeError("Parsed the table, but found no DoH endpoint URLs.")

    # Generate each DNS stamp first, then probe the endpoint using the same
    # DNS-over-HTTPS GET request used by the published curl check.
    for server in servers:
        stamp = None
        try:
            stamp = make_doh_stamp(server)
        except Exception as first_error:
            print(
                f"Retrying DNS stamp generation for {server['base_url']} "
                f"in 1 second: {first_error}"
            )
            time.sleep(1)
            try:
                stamp = make_doh_stamp(server)
            except Exception as second_error:
                print(
                    f"DNS stamp generation failed for {server['base_url']}: "
                    f"{second_error}"
                )

        server["active"] = stamp is not None and check_doh_active(server)
        if stamp is not None:
            server["_stamp"] = stamp

    markdown = render_markdown(servers)
    json_servers = [
        {key: value for key, value in server.items() if key != "_stamp"}
        for server in servers
    ]

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps({"servers": json_servers}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    MARKDOWN_OUTPUT.write_text(markdown, encoding="utf-8")

    print(f"Wrote {len(servers)} DoH endpoints to {OUTPUT}")
    print(f"Wrote Markdown list to {MARKDOWN_OUTPUT}")


if __name__ == "__main__":
    main()
