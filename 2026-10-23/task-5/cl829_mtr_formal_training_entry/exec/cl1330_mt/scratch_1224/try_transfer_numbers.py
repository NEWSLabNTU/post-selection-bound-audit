"""Eight made-up receipts and logs in the form receive241_r4.py writes, to try transfer_numbers.py. Usage: <new folder>"""
import json, sys
from pathlib import Path
O=Path(sys.argv[1]); O.mkdir()
for s in ('07','08'):
    for a in ('F','C','O','O_CERT'):
        (O/('ACCEPTED_%s_%s.json'%(s,a))).write_text(json.dumps(dict(name=s+'_'+a,accepted=True,root='/x',windows=5858,files=5862,bytes=55*10**9,checked_against_the_ledger=5858,without_a_digest_on_record=['READBACK.json'],wrong=dict(names=[],pins=[],shards=0),wrong_extra=0,read_seconds=700.,read_MB_per_s=78.6)),'utf-8')
(O/'receive_r4.log').write_text('2026-12-24 01:00:00 08_C piece 1 came MB/s 24\n2026-12-24 01:10:00 08_C piece 2 came MB/s 8\n2026-12-24 01:20:00 EXIT 0\n','utf-8')
(O/'govern_r3.log').write_text('2026-12-24 01:53:22 S5 ran or ready % 82 62 76 -> 3.0 MB/s in all | S5 since the last line: ran or ready 100, ran 98\n','utf-8')
