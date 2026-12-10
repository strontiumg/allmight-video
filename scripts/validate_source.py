#!/usr/bin/env python3
"""Preflight user-supplied local video paths and supported HTTPS origins."""
import ipaddress
import json
import socket
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit

PLATFORM_ROOTS = ('youtube.com', 'vimeo.com', 'loom.com')
EXACT_HOSTS = ('youtu.be',)


def validate_public_resolution(host: str) -> None:
    """Reject an allowlisted hostname if any resolved address is not globally routable."""
    try:
        results = socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)
    except OSError:
        raise ValueError('The video host could not be resolved safely.') from None
    addresses = {entry[4][0].split('%', 1)[0] for entry in results}
    if not addresses:
        raise ValueError('The video host has no usable network addresses.')
    for address in addresses:
        try:
            parsed = ipaddress.ip_address(address)
        except ValueError:
            raise ValueError('The video host returned an invalid network address.') from None
        if not parsed.is_global:
            raise ValueError('Video URLs must resolve only to public network addresses.')


def validate(source: str) -> dict:
    parsed = urlsplit(source)
    if parsed.scheme or parsed.netloc:
        if (parsed.scheme.lower() != 'https' or not parsed.hostname
                or parsed.username is not None or parsed.password is not None):
            raise ValueError('Use a public HTTPS video URL without embedded credentials.')
        try:
            port = parsed.port
            ipaddress.ip_address(parsed.hostname)
        except ValueError:
            port = parsed.port
        else:
            raise ValueError('IP-address video URLs are not supported.')
        host = parsed.hostname.lower().rstrip('.')
        allowed = host in EXACT_HOSTS or any(host == root or host.endswith('.' + root) for root in PLATFORM_ROOTS)
        if not allowed:
            raise ValueError('Use a public YouTube, Vimeo, or Loom URL.')
        if port not in (None, 443):
            raise ValueError('Only the standard HTTPS port is supported.')
        if host == 'vimeo.com' or host.endswith('.vimeo.com'):
            path_parts = [part for part in parsed.path.split('/') if part]
            has_private_path_hash = any(
                part.isdigit() and index + 1 < len(path_parts)
                for index, part in enumerate(path_parts)
            )
            has_private_query_hash = any(key.lower() == 'h' for key, _ in parse_qsl(parsed.query))
            if has_private_path_hash or has_private_query_hash:
                raise ValueError('Unlisted Vimeo links with access hashes are not supported; use a public link or local file.')
        sensitive_keys = {'auth', 'authorization', 'bearer', 'jwt', 'key', 'key_pair_id', 'lsig', 'policy',
                          'session', 'sessionid', 'session_id', 'sig', 'signature'}
        signed_prefixes = ('x_amz_', 'x_goog_', 'x_ms_')
        sensitive_parts = ('token', 'credential', 'password', 'secret', 'apikey', 'api_key', 'accesskey', '_key')
        if any(
            (normalized := key.lower().replace('-', '_')) in sensitive_keys
            or normalized.startswith(signed_prefixes)
            or any(part in normalized for part in sensitive_parts)
            for key, _ in parse_qsl(parsed.query, keep_blank_values=True)
        ):
            raise ValueError('Remove common credential or signed-token query parameters from the URL.')
        validate_public_resolution(host)
        # ponytail: validates the initial origin only; yt-dlp owns platform/CDN redirects. A network sandbox is needed for strict per-hop DNS pinning.
        return {'kind': 'url', 'source': source, 'host': host}
    path = Path(source).expanduser().resolve()
    if not path.is_file():
        raise ValueError(f'Local video file does not exist: {path}')
    return {'kind': 'local', 'source': str(path)}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: validate_source.py <local-video-or-url>')
    try:
        print(json.dumps(validate(sys.argv[1])))
    except (OSError, ValueError) as exc:
        raise SystemExit(f'Input rejected: {exc}') from None
