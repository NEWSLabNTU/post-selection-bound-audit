"""Offline reference builder. No operational mode. All remote paths are strings."""
from pathlib import Path
import re, json, hashlib, sys, traceback
from contextlib import redirect_stdout,redirect_stderr

HERE=Path(__file__).resolve().parent
EX=HERE.parent
T5=EX.parents[1]
R=HERE/'records'
HOME='/home/thsxw/cl829_mtr_scoring'
SITE=HOME+'/site_20261225'
PARENTS={'home':HOME+'/dev0607_26','evo':'/mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26'}
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10'
PLAN='291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d'
STEPS=('01_s06_f3','02_s06_score','03_s07_f3','04_s07_score')
F='minimum_usability_gate'
H='[0-9a-f]{64}'
def sha(raw): return hashlib.sha256(raw).hexdigest()
def enc(v): return (json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def write(p,b):
    with p.open('xb') as f: f.write(b)
    return sha(b)
def check(name,got,want):
    print(name,'observed',got,'expected',want,flush=True)
    if got!=want: raise ValueError(name)
def one(pattern,s):
    row,=re.findall(pattern,s,re.M)
    return row
def ref(path,h):return dict(path=path,sha256=h)
def read(p,pin=None):
    data=p.read_bytes()
    print('source',p.relative_to(T5),sha(data))
    if pin: check(p.name,sha(data),pin)
    return data.decode('utf-8-sig').replace('\r\n','\n')
def source(doc,k):
    path,d=one(r'^C%02d \| sha \| T5\\([^|]+?) \| ('%k+H+r')\s*$',doc)
    return read(T5/path,d)
def doc(name,expected,receipt):
    d=T5/'cl_mainline_coord_resume_20261226/takeover'
    c=read(d/('CLAIMS_'+name+'.txt'),receipt)
    check('last',c.splitlines()[-1],'RESULT: PASS')
    check('filled',c.splitlines()[1],'draft sha256 after fill: '+expected)
    return read(d/(name+'.md'),expected)
def refs():
    supp=doc('SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3','a31e0fe9f808aad9cd9340eb272d1c781f793ca5ac28fa6bee3d054ab8adf021','3cce6342e7c8db5e59c6acce0d2c162542b6cf5aa2ba7e05a5702a1e23efc015')
    base=doc('DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226','271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7','a7a893a00eaab76141179480a667303631766bbb6afa228607833974371a12e9')
    hist=source(supp,63).splitlines()[7].split()
    access=source(base,3)
    path=one(r"^REAL_H5 = Path\('([^']+)'\)",access)
    check('6368 L8',hist,['H5',path,'50936357525','1795341705'])
    identity=one('^a1 ('+H+')$',read(R/'schema02.txt'))
    proof=source(base,21)
    check('SSH',proof.rstrip().splitlines()[-1],'[ssh_log] #12665 host=10.4.42.241 rc=0')
    deploy=read(EX/'site241/remote/d03_scoring_r3.sh')
    disp=read(EX/'site241/remote/d05_disp.sh')
    copy=read(EX/'site241/remote/r06_disp.sh')
    check('r2 cp','cp -r $W/disp/dispositions_r2.py $W/disp/real $W/disp_r2/' in copy,True)
    idx=read(EX/'total_1225/records/index_all.log')
    pk=read(EX/'total_1225/records/packing_same.txt')
    allpins={}
    for s in ('06','07'):
        seed='202610'+s
        for marker in ['SIGN '+seed+' REAL PASS','RC fill '+s+' 0','CHECK '+seed+' PASS','RC check '+s+' 0']+['PASS '+seed+' R4 '+m for m in ('the order gate takes it','the packing gate takes it','the whole precondition check of the entry takes it, no scoring')]:
            check(marker,sum(x.strip()==marker for x in proof.splitlines()),1)
        check('original R4/R5 '+s,proof.count('PASS '+seed+' must refuse:'),12)
        check('blank negatives '+s,sum('unsigned blank' in x and x.startswith('PASS '+seed+' must refuse:') for x in proof.splitlines()),2)
        signed={}
        for role in ('ORDER_OWNER','ORDER_RULING','PACKING_OWNER','PACKING_RULING'):
            fn=role+'_SIGNED.json'
            d=one('^SIGNED_FILE '+seed+' ('+H+') '+re.escape(fn)+r'[ \t]*$',proof)
            check(s+fn,d,one('^FILE '+seed+' ('+H+') '+re.escape(fn)+r'[ \t]*$',proof))
            signed[role]=ref(SITE+'/sign_real_20261226/signed_s'+s+'/'+fn,d)
        prefix='bundle_s'+s+'/candidate_01/'
        pin=one('^('+H+')  '+prefix+r'candidate_manifest\.json\s*$',deploy)
        man=json.loads(read(EX/'scoring_prelaunch/r3'/prefix/'candidate_manifest.json',pin))
        check('manifest length '+s,len(man),24)
        for n,d in man.items():
            check(s+'/'+n,d,one('^('+H+')  '+re.escape(prefix+n)+r'\s*$',deploy))
        check('S03 '+s,man['S03_INPUTS.json'],one(r'^C73 \| sha \| [^|]+ \| ('+H+r')\s*$',supp))
        binding=source(base,12 if s=='06' else 13)
        check('binding '+s,man['mtr_binding.py'],one(r'^C'+('12' if s=='06' else '13')+r' \| sha \| [^|]+ \| ('+H+r')\s*$',base))
        check('seed',one(r'^SEED = (\d+)',binding),seed)
        check('registration',one("^PLAN_SHA = '("+H+")'",binding),PLAN)
        ledgers={}
        for role in ('formal','certificate'):
            loc=HOME+'/ledgers_20261225/prod_'+role+'_s'+s+'/index'
            d=one('^INDEX ('+H+') '+loc+' windows 2915 actions 2563170'+r'\s*$',idx)
            check(loc,d,one(' INDEX_SAME '+role+'_s'+s+' ('+H+r')\s*$',idx))
            ledgers[role]=ref(loc,d)
        check('formal',ledgers['formal']['sha256'],one("^FORMAL = '("+H+")'",binding))
        past=read(EX/('total_1225/records/full_s'+s+'.log'))
        for row in ('PASS R01 a1','PASS R03 the access log is untouched by the refusals 36 cases','REHEARSAL PASS 51/51 []'):
            check('archive '+s+' '+row,sum(z.strip()==row for z in past.splitlines()),1)
        pack=one('^PACKING_SAME '+s+' ('+H+r')\s*$',pk)
        check('packing',pack,one('^PACKING_RECEIPT ('+H+r')\s*$',past))
        gates={}
        for name in ('B10','RANK'):
            rel='real/s'+s+'/'+name+'.json'
            gates[name]=ref(SITE+'/disp_r2/'+rel,one('^('+H+')  '+re.escape(rel)+r'\s*$',disp))
        full=HOME+'/rehearsal_s'+s+'/r3_full'
        allpins[s]=dict(seed=int(seed),checkpoint=one("^CHECKPOINT = '("+H+")'",binding),plan=PLAN,
            h5=dict(path=path,size=int(hist[2]),mtime_s=int(hist[3]),sha256=one("^REAL_SHA = '("+H+")'",access)),
            receipts=gates,signed=signed,bundle=SITE+'/r3/'+prefix.rstrip('/'),manifest=pin,members=man,
            packing=ref(full+'/packing/RECEIPT.json',pack),a1_identity=identity,full=full,**ledgers)
    return allpins

def candidate(i,p):
    tag=STEPS[i]
    _,s,mode=tag.split('_')
    b=p['bundle']
    root=SITE+'/dev0607_control/'+tag
    deps={'@PRIMARY@':'site.net_headroom_low_write.selected_parent/'+tag,
          '@BACKUP@':'site.other_distinct_device.parent/'+tag,
          '@LOG@':'custodian.existing_241_shared_log.realpath',
          '@A1@':'241 same full A1.primary/A1.json validated against S03',
          '@GROUPS@':'241 same full groups.json reverified against provenance, manifest and complete ledger support',
          '@GATE@':STEPS[i-i%2]+' owner-approved minimum_usability_gate ref (path,sha256)',
          '@REQUEST_SHA@':'digest of final request bytes, vetted after all dependencies',
          '@WORKER_SHA@':'digest of final worker bytes after request digest substitution'}
    q=dict(split='dev',run_root=root,destination='@PRIMARY@',backup='@BACKUP@',log='@LOG@',
        h5_path=p['h5']['path'],h5_sha256=p['h5']['sha256'],formal=p['formal'],
        f3_inputs=ref(b+'/S03_INPUTS.json',p['members']['S03_INPUTS.json']),
        cache='/home/thsxw/cl788/full01_20261130_s05/full/cache',
        a1=ref(p['full']+'/A1.primary/A1.json','@A1@'),groups=ref(p['full']+'/groups.json','@GROUPS@'),
        identities_sha256=p['a1_identity'],order_decision=p['signed']['ORDER_RULING'],
        receipts=p['receipts'].copy(),unlocks={F:'@GATE@'})
    if mode=='score':
        q.update(certificate=p['certificate'],packing=p['packing'],decision=p['signed']['PACKING_RULING'])
        q['receipts'].update(F3='@F3@',disposition=ref(root+'/settled.json','@SETTLED@'))
        q['unlocks']['scoring']='@SCORE@'
        deps.update({'@F3@':STEPS[i-1]+' reconciled primary/F3.json ref (path,sha256), passed true, both copies equal',
            '@SETTLED@':'same packing_gate.access_gate returned dict persisted and rechecked on 241, not the ruling',
            '@SCORE@':tag+' distinct owner-approved scoring ref (path,sha256)'})
    worker="""set -eu
umask 077
cd %s
export PYTHONPATH=%s:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
printf '%%s  request.json\\n' '@REQUEST_SHA@' | sha256sum -c --quiet
set +e
ionice -c 2 -n 7 taskset -c 0-7 nice -n 19 %s -B %s/scoring_entries.py %s %s/request.json @REQUEST_SHA@ > attempt/private.out 2> attempt/private.err
rc=$?
set -e
set -C
printf '%%s %%s %%s\\n' '%s' '@REQUEST_SHA@' "$rc" > attempt/EXIT
exit "$rc"
"""%(root,b,PY,b,mode,root,tag)
    launch="""nvidia-smi --query-gpu=index,memory.used --format=csv,noheader || exit 1
set -eu
umask 077
cd %s
printf '%%s  request.json\\n%%s  worker.sh\\n' '@REQUEST_SHA@' '@WORKER_SHA@' | sha256sum -c --quiet
mkdir attempt
tmux new-session -d -s mtr_dev_%s -c %s 'exec bash ./worker.sh'
"""%(root,tag,root)
    # The envelope and unresolved markers are intentional. No rendering or sending API.
    return {'request':enc({'UNISSUED_TEMPLATE':q}),'worker':enc({'UNISSUED_SCRIPT':worker}),'launch':enc({'UNISSUED_SCRIPT':launch}),
            'bindings':enc(dict(step=tag,previous=STEPS[i-1] if i else 'custodian initial reconciliation',
                fixed=p,parents=PARENTS,substitution=deps,required='per-use owner permission + exclusive 241 custody + no WOMD blackout + immediate site evidence',state='BLOCKED_PC_ONLY'))}

def main():
    refs_by_seed=refs()
    out=HERE/'review'
    out.mkdir()
    lines=[]
    for i,t in enumerate(STEPS):
        for role,raw in candidate(i,refs_by_seed[t.split('_')[1][-2:]]).items():
            name=t+'.'+role+'.in'
            d=write(out/name,raw)
            lines.append(d+'  '+name+'\n')
            print('review only',name,len(raw),d)
    print('index',write(HERE/'PACK.sha256',''.join(lines).encode()))
if __name__=='__main__':
    with (R/'prepare01.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try: main()
        except Exception:
            traceback.print_exc()
            raise SystemExit(1)
