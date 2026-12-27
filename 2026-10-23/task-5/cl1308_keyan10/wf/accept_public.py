"""PC receipt only. No SSH, archive path, unsealing, launch or resubmission."""
import json, base64, re, statistics, math, hashlib, csv, sys
from pathlib import Path
def need(ok):
    if not ok: raise ValueError("HOLD original submission")
def sha(b): return hashlib.sha256(b).hexdigest()
def obj(p): return json.loads(p.read_bytes())
def integer(x): return type(x)==int and x>=0
def run(local,roots):
    need(not (local/'collection.HOLD').exists())
    t=obj(local/'terminal.json')
    d=Path(t['ssh'])
    need(d.parent.resolve()==(local.parents[1]/'cl471_wayformer_training/remote/ssh142_log').resolve())
    need(re.fullmatch(r'\d+_10\.2\.15\.142',d.name))
    meta=(d/'meta.json').read_bytes()
    need(meta==(local/('receipt_'+d.name.split('_')[0]+'.json')).read_bytes())
    m=json.loads(meta)
    b=(d/'stdout.txt').read_bytes()
    need(m['rc']==0 and sha(b)==m['stdout_sha256'] and m['request_sha256']==sha((local/'collect.sh').read_bytes()))
    st=obj(local/'WF-T-CL1307-a01.STARTED.json')
    lines=b.decode().splitlines()
    need(st['submit_count']==1 and lines[1].split()[0]==st['intent_sha256'])
    need(lines[2]=='989273 dead=1 rc=0' and lines[4]=='SUBMIT_PID 989278')
    need(t['exit']==lines[5] and t['exit'].startswith('RAW_EXIT 0 ') and t['end']==lines[-3] and t['end'].startswith('OUTER_END '))
    a=(local/'administrative.json').read_bytes()
    pub=(local/'public.json').read_bytes()
    need(t['administrative']==sha(a)==lines[-2].split()[0] and a==(lines[-1]+'\n').encode())
    need(t['public']==sha(pub) and lines[6]==f'PUBLIC_SHA256 {sha(pub)} {len(pub)}')
    need(pub==b''.join(base64.b64decode(s[7:],validate=True) for s in lines if s.startswith('PUBLIC ')))
    r=json.loads(a)
    need(r['run']=='WF-T-CL1307-a01' and r['pid']==st['pid']==989278 and r['readback'] is False)
    need(r['manifest']=='002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe')
    need(r['owner_record']=='ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c')
    v=json.loads(pub)
    need(set(v)=={'counts','v0','sha256'} and r['artifact_sha256']==v['sha256'])
    files=v['sha256']
    names=['RECORDS.npz','GATE_VALUES.json']
    need(set(files)==set(names+['SEALED_SHA256SUMS.txt']) and all(re.fullmatch('[a-f0-9]{64}',h)for h in files.values()))
    need(sha(''.join(files[n]+'  '+n+'\n' for n in names).encode())==files['SEALED_SHA256SUMS.txt'])
    rows=list(csv.DictReader(roots.read_text('utf-8-sig').splitlines(),delimiter='\t'))
    need(len(rows)==len(v['counts'])==100)
    fields='records scenarios ego zero fail_future30 fail_hist1920 fail_both cv_none included'.split()
    for i,(x,y) in enumerate(zip(v['counts'],rows)):
        need(set(x)==set(fields+['root_index']) and all(integer(q)for q in x.values()))
        need(i==x['root_index']==int(y['root_index']) and x['records']==int(y['h_count']) and x['scenarios']==int(y['converted']))
        need(x['scenarios']==x['ego']+x['zero'] and x['fail_both']<=min(x['fail_future30'],x['fail_hist1920']))
        need(x['included']+x['cv_none']+x['fail_future30']+x['fail_hist1920']-x['fail_both']==x['ego'])
    g={k:sum(x[k] for x in v['counts'])for k in fields}
    s=v['v0']
    need(g['records']==486484 and g['scenarios']==48379 and g['included']==s['n']>=200)
    need(integer(s['below_half']) and s['below_half']<=s['n'] and len(s['p3_counts'])==3 and all(map(integer,s['p3_counts'])) and sum(s['p3_counts'])==s['n'])
    for q in [s['quantiles'],s['deciles_ge_half']]:
        if q is None:need(s['below_half']==s['n'] and q is not s['quantiles'])
        else:need(len(q)==9 and all(math.isfinite(z) for z in q) and sorted(q)==q)
    if s['below_half']<s['n']:need(s['deciles_ge_half'][0]>=.5)
    return dict(exit=t['exit'],outer=t['end'],counts=g,v0=s,artifacts=files,public=t['public'],administrative=t['administrative'],reopened=False)
if __name__=='__main__':
    t=Path(__file__).resolve().parents[2]
    print(json.dumps(run(t/'cl1307_wf_womd_origin/a01',t/'cl1306_keyan10/wayformer/ROOTS.tsv'),allow_nan=False,indent=2))
