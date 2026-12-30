"""Unsent administrative comparator. Only three pre-cleared in-domain projections on stdin."""
from hashlib import sha256
from pathlib import Path
import sys,json
def unique(pairs):
    d=dict(pairs)
    if len(d)!=len(pairs):raise ValueError
    return d
def main():
    d=Path(__file__).resolve().parent
    for f,h in [('reference_n.py','a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0'),
                ('preflight_n.py','7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b')]:
        if sha256((d/f).read_bytes()).hexdigest()!=h: return 'STOP software'
    sys.path.insert(0,str(d))
    import preflight_n as pf
    doc=json.load(sys.stdin,object_pairs_hook=unique)
    if set(doc)!={'first','landed','evidence'}:return 'STOP schema'
    return pf.status(**doc)
if __name__=='__main__':
    try: result=main()
    except Exception: result='STOP malformed'
    print(result)
    sys.exit(0 if result=='ADMIN_MATCH_ONLY' else 1)
