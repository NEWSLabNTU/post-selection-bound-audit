"""PC-only. Output is a script for review, never sent by this tool."""
from pathlib import Path
import hashlib
out=Path(__file__).resolve().parent
d=out.parent
def read(name,pin):
    data=(d/name).read_bytes()
    if hashlib.sha256(data).hexdigest()!=pin:raise ValueError(name)
    return data
lines=read('inactive241.sh','a07a963433fc55b0c5e3d43197c596085e8c87dd64ff444c8cf82f1fe89dc8f3').decode('ascii').splitlines()
decoder="""/usr/bin/python3 -I -B -S -c 'import sys; sys.stdout.buffer.write(bytes.fromhex(sys.stdin.read()))'"""
for command,body,name,pin in (
        (20,21,'install24.py','e1eda5ca220758cc61657f348bc907db2dc7a49eb9ea01c85040e05ce6b1a253'),
        (24,25,'STAGE24.zip','c9b97dd929ab313ab34c406223707b34e62cc27a6952a629240891a3270b6353')):
    if not lines[command].startswith('base64 -d '):raise ValueError(name)
    lines[command]=decoder+lines[command][9:]
    payload=read(name,pin).hex()
    lines[body]='\n'.join(payload[i:i+128] for i in range(0,len(payload),128))
with (out/'inactive241_hex.sh').open('xb') as f:
    f.write(('\n'.join(lines)+'\n').encode('ascii'))
