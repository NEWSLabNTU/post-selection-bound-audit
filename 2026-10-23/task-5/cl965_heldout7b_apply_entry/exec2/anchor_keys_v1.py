"""Canonical UTF-8 keys shared by the independent and protected producers."""

import json

VERSION = 'cl965-anchor-key-v1'


def key(recording, timestamp_us, track):
    if not isinstance(recording, str) or not recording or type(timestamp_us) is not int or not isinstance(track, str) or not track:
        raise ValueError('invalid recording, timestamp or track identity')
    return json.dumps([recording, timestamp_us, track], ensure_ascii=False, separators=(',', ':'))
