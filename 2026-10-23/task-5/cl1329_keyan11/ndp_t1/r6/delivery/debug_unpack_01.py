"""Own debug of unpack_exports_01.py (research 11, 2026-12-25): repr of the record lines that start with '== export'."""
from pathlib import Path

L = Path(__file__).resolve().parent.parent / 'l241'
for x in (L / 'stage2_01_call02.txt').read_bytes().decode('utf-8').split('\n'):
    if x.startswith('== export'):
        print(repr(x[:120]), len(x))
