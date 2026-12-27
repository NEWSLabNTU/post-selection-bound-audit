from pathlib import Path
import hashlib,sys,re
base=Path(__file__).resolve().parents[2]
print(sys.version)
def compare(label,x,y):
    print(label,'observed',x,'expected',y)
    if x!=y:raise SystemExit(1)
for rel,h in [["cl_mainline_threeway_20261226/JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.md","1965b59bbbd5c16a27c8a8ee4b96896e3f3786af9b00877c21b9c062884f278f"],["cl_mainline_private_20261226/transfer_scale_20261226/TRANSFER_SCALES_20261226_r2.md","679b391b16fd130e7abc50d8d7c89815bbc94dfb0f67ba6b3de3499be44cc1ae"],["cl_mainline_board_dense_20261222/codex_science_20261226/MAINLINE_BOARD_6_20261226_r6.md","3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258"]]:
    f=base/rel
    hits=[p for p in f.parent.glob('CLAIMS_'+f.stem+'*.txt') if h in p.read_text('utf-8-sig').splitlines()[1]]
    compare('identity matches',len(hits),1)
    c=hits[0]
    compare('adjacent '+c.name,c.is_file(),True)
    b=c.read_bytes()
    t=b.decode('utf-8-sig').splitlines()
    print('receipt sha',hashlib.sha256(b).hexdigest())
    compare('last',t[-1].strip(),'RESULT: PASS')
    print(t[:2])
    compare('receipt for requested bytes',any(h in a for a in t[:3]),True)
    compare('document '+rel,hashlib.sha256(f.read_bytes()).hexdigest(),h)
print('RESULT: PASS')