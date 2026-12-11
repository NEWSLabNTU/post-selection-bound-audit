#!/usr/bin/env python3
"""CL680: unified diff of the deployed base_dataset.py (c190bd89, bytes kept in 142 receipt cl471 #0158 FIXTURE)
against upstream dea7c744 (local CRLF checkout, normalised to LF).  Prints raw and LF digests of both."""
import base64
import difflib
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[2]
receipt = T5 / 'cl471_wayformer_training/remote/ssh142_log/0158_10.2.15.142/stdout.txt'
upstream = T5 / 'cl649_three_model_tech_survey/repos/UniTraj/unitraj/datasets/base_dataset.py'
name = 'unitraj/datasets/base_dataset.py'
rows = receipt.read_text(encoding='utf8').splitlines()
fx = next(json.loads(l.partition(' ')[2]) for l in rows if l.startswith('FIXTURE ') and json.loads(l.partition(' ')[2])['path'] == name)
dep = base64.b64decode(fx['bytes_b64'], validate=True)
up_raw = upstream.read_bytes()
up = up_raw.replace(b'\r\n', b'\n')
sha = lambda b: hashlib.sha256(b).hexdigest()
print('RECEIPT_SHA', sha(receipt.read_bytes()))
print('DEPLOYED sha', sha(dep), 'expected c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3')
print('UPSTREAM raw', sha(up_raw), 'expected baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24', 'lf', sha(up))
sys.stdout.writelines(difflib.unified_diff(up.decode().splitlines(True), dep.decode().splitlines(True), 'upstream_lf', 'deployed_c190bd89', n=2))
