from pathlib import Path
W=Path(__file__).resolve().parent
def once(p,a,b):
    s=(W/p).read_text(encoding='utf-8');assert s.count(a)==1,(p,a,s.count(a));(W/p).write_bytes(s.replace(a,b).encode())
once('worker08c.py',"root/'diagnostics/0003.json'","root/'diagnostics'/'0003.json'")
once('cases08b.py',"root=Path(sys.argv[1]).resolve();part,parts=map(int,sys.argv[2:4])","root=Path(sys.argv[1]).resolve();part,parts=map(int,sys.argv[2:4]);only=set(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else None")
once('cases08b.py',"        if i%parts!=part:continue\n","        if i not in only if only else i%parts!=part:continue\n")
once('compare_clean.py',"    for f in ('LEDGER.jsonl','READBACK.json'):line(r+' '+f,z['arms'][r]['pins'][f],s['arms'][r]['pins'][f])",
"""    line(r+' LEDGER.jsonl',z['arms'][r]['pins']['LEDGER.jsonl'],s['arms'][r]['pins']['LEDGER.jsonl'])
    # READBACK.json repeats the model record, and that names the checkpoint inside each synthetic host's own folder (records/readback_diff.txt).
    arm='wd/thsxw/MT139-CL1311-08-a01/'+('hot/' if r=='formal' else 'cold/')+r+'/READBACK.json'
    raw=[(h/arm).read_bytes() for h in (clean,stopped)]
    assert [sha(b) for b in raw]==[z['arms'][r]['pins']['READBACK.json'],s['arms'][r]['pins']['READBACK.json']]
    line(r+' READBACK.json without the host folder name',*[sha(b.replace(h.name.encode()+b'\\\\\\\\',b'')) for b,h in zip(raw,(clean,stopped))])""")
print('ok')
