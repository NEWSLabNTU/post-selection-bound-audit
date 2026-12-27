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
doc=pair(A/'RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md','c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7','592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc')

import re
pins={}
for line in doc:
    if ' | sha | ' in line:
        key,_,p,h=line.split(' | ')
        pins[key]=(T/p[3:],h)
P=D.parent/'pc_fallback_1226'

# Public paper/source index, not an executable approval. Do not touch any listed input.
import json,sys
pairslist=[('C90',doc),('C49',read(*pins['C49'])),('C53',read(*pins['C53'])),
           ('C44',read(*pins['C44'])),('C04',read(*pins['C04'])),('C43',read(*pins['C43']))]
x=dict(pairslist)
read(*pins['C41'])
read(D/'columns_ab02.py','6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066')
pair(D/'PLAN_AB_COLUMNS_PC_20261226.md','e62ffdb2002da70383c04f7ca35cd09277b0bc8f8684c13367e99b3dc4d62205','80977dc476f9d4aef31c191457d8f81c5ae6bae8f62be406e610905a3f9b2d7a')
read(D/'records/synthetic_columns.txt','6fbeba29ad71266ff04a6e223d4dfb17bfac9b2cc5550e7d20962815051fc1be')
sys.path[:0]=[str(D),str(P)]
import columns_ab02 as c
import fallback as f
ck('program path',c.__file__,str(D/'columns_ab02.py'))
ck('kernel path',f.__file__,str(P/'fallback.py'))
ck('model labels',f.PUBLIC+('DenseTNT',),('NDPNet','AutoBot','Wayformer','DenseTNT'))
ck('seed labels',f.SEEDS,(20261006,20261007,20261008))
ck('arm order',c.ARMS,('CG|F0','S|F0','Sdonor|F0','N6|F0'))
def quoted(i):
    s=next(t for t in x['C49'] if t.startswith('C'+str(i)+' | line |'))
    return re.search(r'sha256[= ]([a-f0-9]{64})',s)[1]
matrix=quoted(380)
ck('matrix from C44',next(t.split("'")[1] for t in x['C44'] if t.startswith('MATRIX=')),matrix)
fold_sw=next(t.split("'")[1] for t in x['C04'] if t.startswith('S4_SHA ='))
ck('C53 seed order',next(t for t in x['C53'] if t.startswith('SEEDS =')),"SEEDS = ('20261006', '20261007', '20261008')")
ck('C53 row census',next(t for t in x['C53'] if t.startswith('CENSUS_SEED =')),"CENSUS_SEED = '20261006'")
docout=dict(kind='review worksheet only; not review.json; no authorization',
  citation_basis='C numbers refer to this handoff. C49/Cnnn refers to its own claims. No station or input was consulted.',
  source_class=dict(column_evidence='historical names only; scope per seed, no current observation',
      public_hint='C49 quoted sha by C53 output order; confirm name, source and binding before use',
      domain_check='unresolved until authenticated by original custodian',
      gate='proof of persisted bit or evidence of absence required per arm, not a policy'),
  code_for_review={'columns.py':hashlib.sha256((D/'columns_ab02.py').read_bytes()).hexdigest(),
                   'fallback.py':pins['C41'][1],'run_fb.py':pins['C44'][1]},
  g_ref=pins['C58'][1],matrix=matrix,fold_program_from_C04=fold_sw,
  order_folds_sha_status='not established; independent NDP06/S4.fold_of, C44 enc of ordered pairs with final LF',
  roster_status='confirm each gate and independent ordered passers, no inferred passes',
  common_checks=['C44 identities before use, same verified bytes; per-seed primary F0, genuine markers first',
      'counts total / fold evaluation only; absent vs unknown distinct; no training count substitution',
      'one-to-one canonical order, fold and model-specific own mask, registered resamples',
      'no input or count disclosure for restricted model; no issuance or pre-read'],
  rows=[])
allpaths=[]
for m in f.PUBLIC+('DenseTNT',):
    for i,s in enumerate(f.SEEDS):
        a=str(s)
        hints={}
        if m in ('NDPNet','DenseTNT'):
            root='cl1330_ndp_t1_NDPNet-CL1330-T1-a01' if m=='NDPNet' else 'womd_recv_v1/DenseTNT_CL1330_T1'
            names=[root+'/restricted/'+a+'/'+n for n in ['seed.json','actions.jsonl']]
            domain='model/seed/binding, gate.pass, signed metadata -> rows digest if original writer confirmed, id/index/fold, outside, W checks, evaluation counts'
            if m=='NDPNet':
                cnum=341+i*2
                hints['seed.json']=['C49/C'+str(cnum),quoted(cnum)]
                if i==0:hints['actions.jsonl']=['C49/C347',quoted(347)]
                evidence='C95:75 first sample S_abstain, S_action, N6_abstain' if i==0 else 'no individual header here'
                domain+=', bootstrap.sha, C104:234-237 initial fields then policies; verify final schema'
                gate=['unresolved','S_abstain + S_action','unresolved','check N6_abstain; no first-sample extrapolation']
            else:
                evidence='C95:88 first seed main-view union S_abstain, S_action without named N6_abstain' if i==0 else 'no individual union here'
                gate=['unresolved','S_abstain + S_action','unresolved','check N6 and equivalent stored marker']
                domain+=', restricted handling only; confirm writer provenance locally'
        elif m=='AutoBot':
            names=['cl436_womd_reader/formal_dev35_evo20/run-root/seed/'+a+'/'+n
                   for n in ['SEED_AGGREGATES.json','ARM_GAINS.csv','window_quantities.csv']]
            evidence='C95:85 first header, four amount pairs + S_F0_action_row' if i==0 else 'no individual CSV header here'
            gate=['unresolved','S_F0_action_row >= 0','unresolved','unresolved']
            domain='gate.pass, n, all four amount pairs, baseline, replaceable vs L_w, acted_counts and per_fold by outer_fold; separate training/evaluation'
        else:
            names=['WF-MAIN-CL1313-a01/WF-MAIN-CL1313-'+a[-2:]+'-a01/private/REDUCED.bin']
            evidence='C95:73 stats names only, no tuple semantics' if i==0 else 'no individual layout here'
            gate=['unresolved']*4
            domain='zv.gate.pass, rows/b7, arm order and scale, per-window bits or absence incl unnamed tuple slots, zv/stats evaluation counts, canonical fold by key'
        paths=c.paths(m,s)
        ck('paper names only '+m+' '+a,paths,['/home/thsxw/'+n for n in names])
        allpaths.extend(paths)
        docout['rows'].append(dict(model=m,seed=s,files_for_review=paths,column_evidence=evidence,
                                    public_hint=hints,gate=dict(zip(c.ARMS,gate)),domain_check=domain))
ck('model/seed worksheets',len(docout['rows']),12)
ck('unique input names only',len(set(allpaths)),24)
ck('input name count only',len(allpaths),24)
read(*pins['C41'])
read(D/'columns_ab02.py','6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066')
out=D/'records/column_checklist.json'
b=(json.dumps(docout,indent=2,ensure_ascii=True,allow_nan=False)+'\n').encode('ascii')
with out.open('xb') as fh:fh.write(b)
ck('checklist sha256',hashlib.sha256(out.read_bytes()).hexdigest(),hashlib.sha256(b).hexdigest())
