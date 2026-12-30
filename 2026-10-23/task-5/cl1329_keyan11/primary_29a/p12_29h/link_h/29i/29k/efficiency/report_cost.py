from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3552": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/one_block.py",
  "384bdf89c4306c8112ba58ff793ce78d7781b8244c3a18d76a80c2368855a472"
 ],
 "3553": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/cap_cost.py",
  "12fa1c3b84005c4cf4911ccfd2c7cf22cb77eda536ad5adc41d39f64cc8ac341"
 ],
 "3555": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/PLAN_COST_29K.md",
  "384cb7eca94ef6d89acea0c3e5a040a7bdf436bb178880a06889478902e6745a"
 ],
 "3556": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/CLAIMS_PLAN_COST_29K.txt",
  "cd1c205f92c3b9b6807862baab458a83fdcd3c1fa829ca0d6799194716e3fc2f"
 ],
 "3558": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_2.txt",
  "abd2ceb9a9f61a1cba06ed00dcc752e4e88c2c32cd4197b61e95bbec4aff91a3"
 ],
 "3559": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_4.txt",
  "08a0832fb4f4ee44aa6b6385cd847d33bc90f7e5bc2f909385783b7454eae0d3"
 ],
 "3560": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/records/cost_8.txt",
  "bb6873c7647115513363ab731a70f359e3053fea09c3a563f9634f344eb36831"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json
def field(rows,p):
    return [json.loads(s[len(p)+1:]) for s in rows if s.startswith(p+' ')]
p,h=ref['3555']
pair(T/p,h,ref['3556'][1])
def ms(t):return round(t/1e6)
def pct(x,t):return round(x*1000/t)
for n,i in ((2,3558),(4,3559),(8,3560)):
    rows=raw(i)
    ck('exit',rows[-1],'exit observed 0 expected 0')
    ck('complete',rows[-3],'RESULT: PASS')
    secs,=[float(s.split()[1]) for s in rows if s.startswith('child_seconds ')]
    ck('child wall cap',secs<60,True)
    setup,=field(rows,'setup')
    keys,=field(rows,'key_only')
    cases=field(rows,'case')
    ck('point and first',[(p['n'],p['step']) for p in cases],[(n,'point'),(n,'first')])
    ck('distinct <= misses <= work',1<=keys['distinct']<=keys['isolated256']<=keys['draws']+1,True)
    print('panel n child_ms rss_before rss_end peak_wset distinct isolated_consume_misses next',n,
          round(secs*1000),setup['rss'],keys['rss'],keys['peak_wset'],keys['distinct'],keys['isolated256'],secs<=10)
    for p in cases:
        total=p['solve_ns']+p['consume_ns']
        inc=p['inclusive_ns']
        exc=p['exclusive_ns']
        if p['cached']:
            print('cache n step solve_ns consume_ns',n,p['step'],p['solve_ns'],p['consume_ns'])
            continue
        ck('cost accounting',sum(exc.values())<=total and exc['certify']<=inc['certify']<=total,True)
        print('cold n step solve_ms consume_ms total_ms cert_ms cert_permille cert_exclusive_ms gram_ms eigen_ms norms_ms propose_ms count gap_over peak_wset',n,p['step'],
              ms(p['solve_ns']),ms(p['consume_ns']),ms(total),ms(inc['certify']),pct(inc['certify'],total),
              ms(exc['certify']),ms(exc['gram']),ms(exc['eigen_floor']),ms(exc['norms']),ms(exc['propose']),
              p['counts']['certify'],p['gap_over'],p['after']['peak_wset'])
        print('width n step num/den direction3 products3 lower3 carried',n,p['step'],
              *(p['three'][k][1:] for k in ('direction','products','lower')),p['carried'][1:])
        print('diagnostic n step 60s_mean_budget_us_per_unique 60s_mean_budget_us_per_consumption isolated256_misses_times_total_s',n,p['step'],
              round(60e6/keys['distinct']),round(60e6/keys['isolated256']),round(keys['isolated256']*total/1e9))
print('fixed candidates, frequency rows upper bound one world, four worlds',7*61,7*61*2000,4*7*61*2000)
print('assumptions: cold two-solve + consume cost held constant, not a bound, steady-state timing or a live estimate')
print('RESULT: PASS')
