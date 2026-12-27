"""Test only. The same cohort closed by the original program (s_clean) against the 08B supplement of the stopped host. compare_clean.py CLEAN STOPPED"""
import sys,json
from common import *
clean,stopped=map(Path,sys.argv[1:3]);n='h/MT139-CL1311-08-a01'
z=json.loads((clean/n/'CLOSED.json').read_bytes());s=json.loads((stopped/(n+'.CL1330_08B')/'SUPPLEMENT').read_bytes());ok=True
def line(name,a,b):
    global ok;ok&=a==b;print('PASS' if a==b else 'FAIL',name,'| original',json.dumps(a)[:150],'| 08B',json.dumps(b)[:150])
d=z['diagnostics']
line('union',d['union'],s['union']);line('ordered hashes',d['ordered_window_hashes'],s['ordered']);line('summary',d['summary'],s['summary']);line('census digest',z['census_sha'],s['census_sha'])
c=json.loads((clean/n/'audit/census08.json').read_bytes());line('census counts',c['counts'],s['counts'])
for r in ('formal','certificate'):
    line(r+' LEDGER.jsonl',z['arms'][r]['pins']['LEDGER.jsonl'],s['arms'][r]['pins']['LEDGER.jsonl'])
    # READBACK.json repeats the model record, and that names the checkpoint inside each synthetic host's own folder (records/readback_diff.txt).
    arm='wd/thsxw/MT139-CL1311-08-a01/'+('hot/' if r=='formal' else 'cold/')+r+'/READBACK.json'
    raw=[(h/arm).read_bytes() for h in (clean,stopped)]
    assert [sha(b) for b in raw]==[z['arms'][r]['pins']['READBACK.json'],s['arms'][r]['pins']['READBACK.json']]
    line(r+' READBACK.json without the host folder name',*[sha(b.replace(h.name.encode()+b'\\\\',b'')) for b,h in zip(raw,(clean,stopped))])
sys.exit(not ok)
