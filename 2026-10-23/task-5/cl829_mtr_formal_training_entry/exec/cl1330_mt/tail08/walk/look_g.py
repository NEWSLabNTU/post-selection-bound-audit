"""Times of the two numbers in one case folder, from their own records. look_g.py FOLDER"""
import sys,json
from pathlib import Path
t0=None
for s in ('08','07'):
    b=Path(sys.argv[1])/('MT_CL1330_ORDER_CERT_'+s);a=b/'certificate'
    st=json.loads((a/'START').read_bytes());p=json.loads((a/'produce.exit').read_bytes());v=json.loads((a/'verify.exit').read_bytes());h=(a/'HOST_CHECK_RECEIPT.json').stat().st_mtime_ns
    t0=t0 or st['proof']['time_ns'];f=lambda x:round((x-t0)/1e9,1)
    print(s,'asked',f(st['proof']['time_ns']),'START',f(st['ns']),'produce',f(p['start']),f(p['end']),'host check',f(h),'verify',f(v['start']),f(v['end']),{k:st['proof'][k] for k in ('other','room_for','free')})
    for l in (b/'resource_wait').read_bytes().splitlines() if (b/'resource_wait').exists() else []:
        q=json.loads(l)['proof'];print('   waited at',f(q['time_ns']),q['other'],q['room_for'],q['free'])
