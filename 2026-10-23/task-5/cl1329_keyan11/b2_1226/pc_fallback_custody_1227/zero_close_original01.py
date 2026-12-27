from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'PREP_241_FALLBACK_CUSTODY_20261227.md','58c1621be1a502e485c1021456d150067092c60b4fbea13d2d40192070068e6a','0052dab1010d56a708ab6e7f4444584bab5ea96919f18cf95ee5a91a083d1110')
evidence=read(A/'records/custody27_pc_stop.json','ce23645ffd670af6db94a0ab27a60a929813a0829e4de7a00d0a277c0e9a53d8')
for s in evidence:print('preserved',s)
saved=read(D/'records/assembly_and_admin01.json','1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1')
for line in saved:print('saved',line)
for name,h in [["records/zero_custody01.txt","9af8d28cda1ce7882b9670ef5b68f1625d0bc8c13ba52db07dd1473aee52ed79"],["records/custody_map01.txt","38177721db20dd854caaaeb1fd3fde2e17111b47a09efca1034bb923c4549796"]]:
    old=read(D/name,h)
    ck('archived exit '+name,old[-1],'exit observed 0 expected 0')
    for line in old:
        if line.startswith(('PIN ','present ','dispatch selections ','NDP sources partial','NDP launch partial','manifest SHA256 ')): print('archived',line)
print('No source lookup or reassembly.')
