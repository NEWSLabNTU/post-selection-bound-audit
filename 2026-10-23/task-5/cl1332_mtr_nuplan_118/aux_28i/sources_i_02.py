"""Non-sensitive documentary projection. This program never follows references."""
from pathlib import Path
import hashlib,re,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
E=T/'cl829_mtr_formal_training_entry/exec'
M=T/'cl1332_mtr_nuplan_118/exec'
def sha(b): return hashlib.sha256(b).hexdigest()
def mask(t):
    t=re.sub(r'\x60 +|[^\s，。；、]*[\\/][^\s，。；、]*',' <ref> ',t)
    t=re.sub(r'\[[^\]]*\]|\S+@\S+|[a-fA-F0-9]{9,}|[0-9a-zA-Z._-]+\.(?:txt|json|npy|npz|tsv|gz|bin|csv|parquet|log|sh)\b','<ref>',t)
    t=re.sub(r'\b[A-Za-z][A-Za-z0-9_-]{28,}\b','<symbol>',t)
    return re.sub(r'[-+]?\d+(?:[.,:]\d+)*(?:[eE][-+]?\d+)?%?', '#', t)
def check(k,x,y):
    log(k,'observed',x,'expected',y)
    if x!=y: raise SystemExit(k)
with (W/'records/sources_i.txt').open('x',encoding='utf-8') as out:
    def log(*a): print(*a,file=out,flush=True)
    def pin(): check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    for seed,end,expected in (
        ('07','24','538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7'),
        ('08','26','b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8')):
        p=M/f'CLAIMS_REPORT_MTR_NUPLAN{seed}_LEDGERS_118_202612{end}_r2.txt'
        b=p.read_bytes()
        check('ledger document receipt '+seed,sha(b),expected)
        ll=b.decode('utf-8-sig').splitlines()
        check('last line '+seed,ll[-1],'RESULT: PASS')
        for j,s in enumerate(ll,1):
            h=re.match(r'^(C\d+)\s+(?:sha|exec|line|json|tsv)\s+',s)
            if not h: continue
            name=re.split(r'[\\/]',s.split(' expected ',1)[0])[-1].lower()
            tags=re.findall(r'order|accept(?:ance)?|receip[t]?|signoff|release|dispatch|approv[e]?|ledger[s]?|noise|perturb|noisy|jitter|zero_amp|input[s]?|production|nuplan|dev|certificate|cert|formal|readback|trace|setup|scor(?:e|ing)|check|噪声|零幅|签收|发令',name)
            if tags: log('admin basename tags',seed,j,h[1],'+'.join(tags))
    for key,p in [('dev',E/'mtr_dev_input_20261212/DELIVERY_CL1017_20_DEV_INPUT_20261212.md'),
                  ('noise',E/'mtr_noise_20261212/ACCEPTANCE_PLAN_NOISE.md'),
                  ('scoring',E/'mtr_scoring_20261212/ACCEPTANCE_PLAN_SCORING.md')]:
        b=p.read_bytes()
        log('document',key,p.relative_to(T).as_posix(),sha(b))
        if key=='dev': check('build document pin',sha(b),'cad55aac5b562b58c556d9511e1d203d6f31f3332a1fab269042aa7a28c5d2ab')
        rows=b.decode('utf-8-sig').splitlines()
        for j,s in enumerate(rows,1):
            if s.startswith(chr(96)*3+'claims'):break
            if key=='dev':
                if j not in (1,3,6,10,11,15,19,20,22,25,33,36,39): continue
            elif key=='noise':
                if not re.search('(?i)zero|noise|seed|ledger|扰动|适用|主账|零幅|幅度|正式|证书|噪声|各颗|种子|正幅|读回|资格|授权|变体',s):continue
            elif not re.search('(?i)noise|扰动|零幅|幅度|噪声|正幅',s):continue
            log(key,j,mask(s)[:260])
        log('Administrative text only. All numbers removed. Scope references not followed.')
    pin()
print('Admin reference labels and redacted method statements only')
