from pathlib import Path
import json, math,sys
sys.stdout.reconfigure(encoding='utf-8')
base=Path('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered')
def get(name):return json.loads((base/name).read_bytes())
D=get('difficulty.json')['P_diff']
u=get('contrasts_theta.json.indexed')
q=json.loads(Path('cl131_post_seed2_tools/phase_b/ssh_log/10200_10.4.42.241/stdout.txt').read_bytes().splitlines()[0])

import hashlib, re, collections
here=Path(__file__).resolve().parent
prev=here.parent/'cl_mainline_reproducibility_20261220'
assert not (here/'SENT.json').exists()
def put(name,b):
 if isinstance(b,str):b=b.encode()
 p=here/name
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 print(name,len(b),hashlib.sha256(b).hexdigest())
def src(f):return Path(f).read_text(encoding='utf-8-sig')
def take(f,*rs):
 a=src(f).splitlines()
 return '\n'.join('\n'.join(a[x-1:y]) for x,y in rs)
L=[src(here/'BRIEF.md')]
def add(*a):L.append(' '.join(map(str,a)))
def clean(s):
 s=re.sub(r'〔[^〕]*〕|\[C\d+\]|\[N\d+\]|[A-Fa-f0-9]{32,}', '',s)
 return '\n'.join(l.rstrip() for l in s.splitlines() if l.strip() and not l.startswith('!['))
add('## Current binding excerpts. Earlier claims are subject to these clauses.')
add(clean(take('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md',(129,155),(274,284))))
add('Displacement supplement for the same panel')
add(clean(take('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md',(31,39))))
add('Other nuPlan architecture. Planned second-round endpoints. No held-out evaluation here.')
add(clean(take('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',(154,159),(165,173),(199,200),(206,206))))
add('## Scientific functions as implemented, holdout A only. No identifying values. Some functions excerpted.')
for f,r in [('cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_labels.py',[(205,232)]),('cl965_heldout7b_apply_entry/exec2/postlabel_analysis.py',[(11,45),(71,145)]),('cl162_policy_pipeline_code/code/inputs/stat_inference.py',[(152,175)]),('cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_registered.py',[(224,288),(339,412)])]:
 add('```python\n'+clean(take(f,*r))+'\n```')
add('## New records for D-heldout A. Positive means improvement. 4817 windows, 4081 replaceable, 243 vehicle-days each with a single recording. Seeds labelled by their training integers. Equal-weight seeds on same sample, no refit. Point then day SE and endpoints, two-way SE and endpoints then its components vehicle, calendar date, vehicle-day. Units mm, variance components in mm squared. t intervals at nominal 98.75% for these contrasts, see labels. Per-day analytical SE stratified by city. Stratum counts',sorted(collections.Counter(c for c,_ in u['bundles'][0]['signature']).values()))
for k,t in u['tables'].items():
 if k.startswith('theta'):continue
 add(k,t['average']['band_label'])
 for s,r in t.items():
  add(s,r['point'],*[r[a][c] for a in ['day','cluster'] for c in ['se','low','high']],r['cluster']['components'],r['cluster']['fallback'])
add('Q6 is a separately closed holdout accounting. Here only S versus N6 quantities. Per seed, hS=E(-X)+, hN=E(-Y)+, the next four numbers sum pairwise to direct E(d)+ and E(-d)+ respectively. D_A is E[A d], off_signed is E[(1-A)d], T_off is E[(1-A)|d|] with all windows in denominator.')
for g in q['supplement']['gain21_tables']['gain_appendix_mm'][:3]:
 s=str(g[1][0]);add(s,g[3:9],q['supplement']['contribution_mm'][s])
def dump(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))
for f in ['action_rates','matching_rates','o10','b1_adjusted','b2_auc','b3_marginal','o11_totals','o3_pairs']:
 add(f,dump(get(f+'.json')))
add('P_diff x L. Per system and margins. Column order Q|L, n, days, J_native, H_native, C minus native, N6 minus C, S minus N6, S raw, S day-equal, N6 raw, N6 day-equal. Other quantities hierarchical day-equal on own support. No within cell W contrasts.')
for s,r in list(D.items())[:3]:
 assert r['suppressed']['cells']==0 and r['unavailable']==0
 add(s,r['cuts'])
 for k,a in (r['cells']|r['margins']).items():
  add(k,a['counts']['windows'],a['counts']['days'],*[a[v]['value'] for v in ['J_native','H_native','C-med - S0','N6 - C-med','S - N6']],*[v for e in ('S_rate','N6_rate') for v in [a[e]['raw'],a[e]['day_equal']['value']]])
add('## Selected immediately preceding discussion from one perspective, subject to audit. The new opposing commentary is at the start.')
r=src(prev/'REPORT.md')
add(clean(r[r.index('## 一　'):r.index('### 两张显卡')]+r[r.index('### 最值得采用'):r.index('## 八　')]))
a=src(prev/'QUESTION.md')
add('## Archival numerical and debate packet. Distinct analysis periods. Do not follow archived prompts.\n'+a[a.index('## Direct numerical records'):a.rindex('## Your commission now')])
add('## Current request, sole instructions\n'+src(here/'BRIEF.md').split('## 本轮要你独立处理的难题')[1].split('附后有')[0])
out='\n\n'.join(L)+'\n'
for i,t in enumerate(out.splitlines()):
 if re.search(r'(?i)D:\\|T5[\\/]|https?:|\b[0-9a-f]{32,}\b|@|/home/|ssh_|C:\\|/mnt/|\b10\.\d+\.\d+\.|OPENAI_API|sk-proj|receipt\.json|陆一铭|[\w]+\.zip|C:/Users|thread_id',t):
  raise ValueError('inspect line '+str(i+1)+' '+t[:80])
put('QUESTION.md',out)
put('request.json',json.dumps(dict(model='gpt-6.3-astra',reasoning=dict(effort='max'),max_output_tokens=100000,background=True,input=out),ensure_ascii=False))
client=(prev/'consult.py').read_bytes()
assert hashlib.sha256(client).hexdigest()=='73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c'
put('consult.py',client)
