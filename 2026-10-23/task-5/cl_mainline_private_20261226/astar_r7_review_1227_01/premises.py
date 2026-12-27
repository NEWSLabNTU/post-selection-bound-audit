from pathlib import Path
from hashlib import sha256
from datetime import datetime
import sys
print(datetime.now().astimezone().isoformat(),sys.version,sys.argv)
def digest(p):return sha256(p.read_bytes()).hexdigest()
files=[["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md","8a34cd55e4d7b579a3ba48341664cd8ab76e2aae6522a3d3098b601dbc102cb2"],["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py",None],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md",None]]
for i,(path,ref) in enumerate(files):
    p=Path(path)
    if i==0:
        matches=[]
        for j in range(1,11):
            r=p.with_name('CLAIMS_'+p.stem+('' if j==1 else '_'+str(j))+'.txt')
            if r.is_file():
                h=r.read_text(encoding='utf-8-sig').splitlines()
                if 'draft sha256 after fill: '+ref in h:matches.append((r,h[-1]))
        print(i,'expected paired matching RESULT: PASS, actual',matches)
        assert matches and matches[-1][1]=='RESULT: PASS'
        print(i,'receipt hash',digest(matches[-1][0]))
    if ref is None:
        required={1:{204:"BASEB[alpha][a][m] = ph[fold[tr] == g_]",327:"K9.n6_lookup(n6fit[K]"},2:{27:"Identity and bound."}}[i]
        for n,example in required.items():
            observed=p.read_text(encoding='utf-8-sig').splitlines()[n-1]
            print('row',n, 'expect',example,'in',observed);assert example in observed
        print('line binding only, logging digest')
        print('observed',p,digest(p));continue
    print(i,p,'actual',digest(p),'expected',ref,len(p.read_text(encoding='utf-8-sig').splitlines()));assert digest(p)==ref
print("RESULT: PASS")