"""Codex subagent self-record. Do not copy source bodies, inherited history or tool results."""
import hashlib,json,re,sys
from pathlib import Path
log=Path('C:/Users/12254/.codex/sessions/2026/12/29/rollout-2026-12-29T12-26-05-01a2c00c-5c2a-7451-bc1a-3e131b20086f.jsonl')
start=False
count=0
hits=0
print('origin',log)
pat=re.compile(r'(?i)(?:^|[;|&\n]\s*|