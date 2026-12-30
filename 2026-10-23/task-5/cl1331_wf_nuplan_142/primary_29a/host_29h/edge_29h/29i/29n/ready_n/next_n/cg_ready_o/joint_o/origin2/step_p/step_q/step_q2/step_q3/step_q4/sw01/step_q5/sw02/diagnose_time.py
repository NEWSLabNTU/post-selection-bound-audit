"""Only print PC format observations. No conversion, evaluation or gate."""
import sys
import datetime
from pathlib import Path
root=Path(__file__).resolve().parent
print('interpreter',sys.version)
stamp=(root/'records'/'preflight.txt').read_text(encoding='utf8').splitlines()[0]
print('input',repr(stamp))
print('second fraction',repr(stamp.split('.')[1].split('+')[0]))
print('digits',len(stamp.split('.')[1].split('+')[0]))
print('parser documentation',datetime.datetime.fromisoformat.__doc__)
print('interpreter datetime resolution',datetime.datetime.resolution)
print('native timestamp with microseconds',datetime.datetime(2000,1,1,0,0,0,123456).isoformat())
for s in (root/'records'/'readback.txt').read_text(encoding='utf-8-sig').splitlines()[-4:]:
    print(s)
