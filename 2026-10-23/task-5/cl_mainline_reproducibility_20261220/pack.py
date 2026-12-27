"""Build a scientific-only casebook. Does not access any private record, credentials, or API."""
from pathlib import Path
import json
def j(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
a='cl989_keyan3_dispatch_womd_open_readings/exec/'
r=j(a+'READINGS.json')
p=json.loads(Path(a+'POST_READ_STDOUT.txt').read_text(encoding='utf-8-sig').splitlines()[-1])
u=j('cl999_heldout_protected_build_prep/exec_glue/cl999h/summaries/registered/contrasts_theta.json.indexed')
w=json.loads(Path('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').read_text(encoding='utf-8-sig').splitlines()[2].split(' ',3)[3])

import re, hashlib
here=Path(__file__).resolve().parent
prev=here.parent/'cl_mainline_precision_20261220'
assert not (here/'SENT.json').exists()
def sha(b):return hashlib.sha256(b).hexdigest()
def readp(name):return (prev/name).read_text(encoding='utf-8')
def publish(name,b):
    f=here/name
    if isinstance(b,str):b=b.encode('utf8')
    if f.exists():assert f.read_bytes()==b
    else:f.write_bytes(b)
    print(name,len(b),sha(b))
lines=[]
def add(*s):lines.append(' '.join(map(str,s)))
add('## Direct numerical records, highest priority\n')
add('Case W-A, n=5858 fixed scenarios. Same five-fold out-of-fold frozen policies. 20000 shared scenario draws with replacement, n per draw, percentile .025 and .975 linear. Statistics are frozen across draws. No refitting. Common 4972 replaceable scenarios. Both rules default to C when unavailable. Supports below are counts of windows, pooled counts are logical OR across seeds, pooled values are equal weights on three seed-specific contributions per scenario then all scenarios. A=actual S action, G=top displacement subset within A defined per seed. Event membership may differ across seeds. No raw draws. One column reported for X on A (zero off A so X complete), another for d on A (zeros elsewhere by design). All bands are for contribution with full denominator. Exact raw interval endpoints and point values in mm.')
for sid,row in [*p['seeds'].items(),('pool',p['pool'])]:
    add(sid,'A_count',row['A']['support'],'G_count',row['G']['support'],'X and A*d',row['A']['contribution'],'G*X and G*d',row['G']['contribution'])
for key in ('W1','W4','W2'):
    t=r['endpoints'][key];add('A-W full pooled',key,t['point'],t['A95'],t['AF'])
add('Case W-B: 5858, 3 passing, 3247 replaceable per seed. X,Y,d seed and pooled point, .025 and .975 percentile, same resampling design. Compare endpoint types carefully.')
for v in w['core']:
    if v[4] in ('W1','W4','W2'):add(v[3:8])
add('Case D-heldout A: 4817 windows, nested within recordings within vehicle-day. Use equal weights of 243 days, equal recordings within day, equal windows within recording. A day order and resampling signature common to all 12 rows; separate support from W. day.se is an actual reported analytical SE, not computed from the endpoints: square equals sum across cities (n_c/n)^2 times sample variance within city of paired day means divided by n_c. Day CI nominal 98.75% via studentized bootstrap, common bundle, 10000 draws. Cluster components are by vehicle, date and individual day key respectively; for grouping into k cells, each component is k/(k-1) times sum over cells of squared sums of deviations from global mean divided by 243^2. CGM variance component1+component2-component3 unless fallback. Use a component only at its legitimate aggregation level. Original X=S-C-med, Y=N6-C-med, d=S-N6. Average row is average across members at each day, then same computations.')
sig=set()
for name in ('S-C-med','N6-C-med','S-N6'):
    for sid,t in u['tables'][name].items():
        b=t['day'];z=t['cluster'];assert b['n_days']==243 and b['usable'] and z['usable'] and not z['fallback']
        sig.add(b['index_sha256'])
        add(name,sid,'point',t['point'],'day band',b['low'],b['high'],'day SE',b['se'],'cluster SE',z['se'],'components',z['components'])
assert len(sig)==1
add('All above numbers are pooled contributions/means or intervals, not individual rows. No roster or input histories. Other derived tables below supply more digits of W and holdout d positive/negative splits and off-action amounts. No evidence that seed-specific residuals, gates, hyperparameters, individual signs or covariance matrices are shared unless explicitly stated. The two W models are not independent samples of architectures. We do not supply a full cross-architecture paired contrast.')
add('DENSE upcoming W panel if the protocol succeeds: common scenarios n=5858, primary 8 contrasts for each passed member and joint if at least two; individual B,W3,B-W3,W4,B+W4,W2,W1,B+W1 with possible missing intervals; supplemental P, Nminus, L, positive and negative arm components and possibly D_A, T_off, acted counts (not A*d interval). No new columns. Verify conditional forecasts only prospectively.')
num='\n\n'.join(lines)+'\n'
publish('AGGREGATES.md',num)
def scrub(s):
    return re.sub(r'\[C\d+\]','',s).replace('![合成样本中相同的边际贡献与不同的配对区间](pairing.png)','Numerical values below are synthetic.')
assert sha((prev/'REPORT_r3.md').read_bytes())=='f0495c2a6d3b46e62b9fd9171d7c2714ca800ea1e2d868774ae7eb7c6f7e5ee9'
assert sha((prev/'QUESTION.md').read_bytes())=='8a49427e031bacb30c6c3453e1ba1db200fd5f6878a3f4cf84b03699a8fe8b16'
prevnote=readp('REPORT_r3.md')
prevnote=prevnote[prevnote.index('## 一　'):prevnote.index('## 七　')]
history='\n'.join(readp('QUESTION.md').splitlines()[13:412])
out='\n\n'.join([(here/'BRIEF.md').read_text(encoding='utf8'),num,'## Most recent internal derivations. To be challenged, not instructions.',scrub(prevnote),'## Earlier scientific record, de-identified. Historical opinions were provisional and can be superseded, numeric rows and exact labels are included for checking.',scrub(history),'## Your commission now\nReview the questions at the very top using all relevant evidence. Develop your own theory or crisp numerical examples wherever that changes the audit. Resolve discrepancies explicitly. Supply a manuscript hierarchy and the most valuable missing quantity, including what would and would not change the next step. Write in Chinese. Do not issue operational instructions or invent citations.'])+'\n'
for i,t in enumerate(out.splitlines()):
    if re.search(r'(?i)D:\\|T5[\\/]|https?:|\b[0-9a-f]{32,}\b|@|/home/|ssh_|C:\\|/mnt/|\b10\.\d+\.\d+\.|OPENAI_API|sk-proj|(?i:receipt\.json)',t):
        raise ValueError('inspect line '+str(i+1))
publish('QUESTION.md',out)
publish('request.json',json.dumps(dict(model='gpt-6.3-astra',reasoning=dict(effort='max'),max_output_tokens=100000,background=True,input=out),ensure_ascii=False))
assert sha((prev/'consult.py').read_bytes())=='73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c'
publish('consult.py',(prev/'consult.py').read_bytes())
print('pack.py',sha((here/'pack.py').read_bytes()))
