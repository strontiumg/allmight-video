#!/usr/bin/env python3
"""Small regression check for timed SRT export."""
import tempfile
from pathlib import Path

from download import _common, auth_args
from transcribe import export_transcripts, format_srt


def main():
    srt = format_srt([
        {'start': 1.234, 'end': 2.345, 'text': 'Hello, world!'},
        {'start': 2.345, 'end': 2.345, 'text': 'नमस्ते\nagain'},
    ])
    assert srt == (
        '1\n00:00:01,234 --> 00:00:02,345\nHello, world!\n\n'
        '2\n00:00:02,345 --> 00:00:02,346\nनमस्ते\nagain\n'
    )
    assert format_srt([]) == ''
    assert '--ignore-config' in _common(Path('/tmp/allmight-video-check'), [])
    assert auth_args(no_auth=True) == ['--no-cookies', '--no-cookies-from-browser']
    try:
        auth_args(cookies_file='cookies.txt', no_auth=True)
    except SystemExit:
        pass
    else:
        raise AssertionError('--no-auth must reject explicit cookie options')
    with tempfile.TemporaryDirectory() as temporary:
        text_path, srt_path = export_transcripts(temporary, [
            {'start': 4.125, 'end': 5.0, 'text': 'Keep timing'},
        ])
        assert text_path.read_text(encoding='utf-8') == '[00:04] Keep timing\n'
        assert '00:00:04,125 --> 00:00:05,000' in srt_path.read_text(encoding='utf-8')
        try:
            export_transcripts(temporary, [])
        except FileExistsError:
            pass
        else:
            raise AssertionError('existing exports must not be overwritten')
        assert srt_path.read_text(encoding='utf-8').startswith('1\n')
    with tempfile.TemporaryDirectory() as temporary:
        text_path, srt_path = export_transcripts(temporary, [])
        assert text_path.read_text(encoding='utf-8') == ''
        assert srt_path.read_text(encoding='utf-8') == ''


if __name__ == '__main__':
    main()
