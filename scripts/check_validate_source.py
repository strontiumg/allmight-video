#!/usr/bin/env python3
"""Small offline regression check for video source preflight."""
import tempfile
from pathlib import Path
from unittest.mock import patch

from validate_source import validate


def rejects(source):
    try:
        validate(source)
    except ValueError:
        return
    raise AssertionError(f'unsafe or unsupported source accepted: {source}')


def main():
    public_dns = patch('validate_source.socket.getaddrinfo', return_value=[
        (2, 1, 6, '', ('8.8.8.8', 443)),
    ])
    with public_dns:
        assert validate('https://www.youtube.com/watch?v=abc')['kind'] == 'url'
        assert validate('https://youtu.be/abc')['host'] == 'youtu.be'
        assert validate('https://vimeo.com/123')['kind'] == 'url'
        assert validate('https://sub.loom.com/share/abc')['kind'] == 'url'
    private_dns = patch('validate_source.socket.getaddrinfo', return_value=[
        (2, 1, 6, '', ('127.0.0.1', 443)),
    ])
    with private_dns:
        rejects('https://youtube.com/watch?v=abc')
    for source in (
        'http://youtube.com/watch?v=abc',
        'https://example.com/video.mp4',
        'https://user:secret@youtube.com/watch?v=abc',
        'https://@youtube.com/watch?v=abc',
        'https://youtube.com/watch?v=abc&access_token=secret',
        'https://youtube.com/watch?v=abc&X-Amz-Signature=secret',
        'https://youtube.com/watch?v=abc&X-Goog-Signature=secret',
        'https://youtube.com/watch?v=abc&X-Goog-Credential=secret',
        'https://youtube.com/watch?v=abc&X-Ms-Signature=secret',
        'https://youtube.com/watch?v=abc&Policy=secret&Key-Pair-Id=secret',
        'https://youtube.com/watch?v=abc&lsig=secret',
        'https://youtube.com/watch?v=abc&api_key=secret',
        'https://youtube.com/watch?v=abc&auth_token=secret',
        'https://youtube.com/watch?v=abc&client_secret=secret',
        'https://youtube.com/watch?v=abc&jwt=secret',
        'https://youtube.com/watch?v=abc&bearer=secret',
        'https://youtube.com/watch?v=abc&sessionid=secret',
        'https://youtube.com/watch?v=abc&session_id=secret',
        'https://vimeo.com/123456789/secret-hash',
        'https://vimeo.com/123456789?h=secret-hash',
        'https://player.vimeo.com/video/123456789?h=secret-hash',
        'https://127.0.0.1/video.mp4',
        'https://youtube.com:8443/watch?v=abc',
        'file:///tmp/video.mp4',
    ):
        with patch('validate_source.socket.getaddrinfo', return_value=[
            (2, 1, 6, '', ('8.8.8.8', 443)),
        ]):
            rejects(source)
    with tempfile.TemporaryDirectory() as temporary:
        video = Path(temporary) / 'clip.mp4'
        video.write_bytes(b'fixture')
        assert validate(str(video))['source'] == str(video.resolve())
        rejects(str(video.parent / 'missing.mp4'))


if __name__ == '__main__':
    main()
