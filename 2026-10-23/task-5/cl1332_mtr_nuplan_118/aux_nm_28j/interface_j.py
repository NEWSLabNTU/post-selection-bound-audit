"""Read ordinary production program and index statements. No nested target is opened."""
from pathlib import Path
import hashlib,re,sys
W=Path(__file__).resolve().parent
T=W.parents[1]
P={
 "catalogue": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md",
  "d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd"
 ],
 "chain": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/chain118.py",
  "d14b9634f3311fa98443c8726a9b0c3b91b765be41c0473eb6bd02f8bb324366"
 ],
 "readback": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/readback_ledger.py",
  "537463c8ff3be7335ab372c1d7eeaa5240db986198b44240bfbbe30a2f753790"
 ],
 "prodjudge": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/judge_noise_prod.py",
  "acc50d0505a8ddff5a28f86d332f41e675c570176b69cc3127c518740e3984e2"
 ],
 "compare": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/chain_r2/tools/compare_ledgers.py",
  "8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/interface_j.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    sources={}
    for k,(rel,d) in P.items():
        b=(T/rel).read_bytes()
        eq(k,sha(b),d)
        sources[k]=b.decode('utf-8-sig').splitlines()
    cat=sources['catalogue']
    for i,s in enumerate(cat,1):
        if 19<=i<=32 or i in (37,38,39,57,58,59,61,77,78,79):
            tags=re.findall(r'(?:N1b|N1|N2|零幅|非零|全量|全窗|正式账|控制|主账|证书账|抽取|读回|放行|文证|实跑|验收|尚未|先做|原始|单独|进入|每张卡|通过|同批|GPU[01]|一份|一张|必须|门|[VR] |噪声|实际|每颗|签发|核对)',s)
            log('scope',i,' '.join(tags),' '.join(re.findall(r'\bC\d+\b',s)))
        parts=s.split(' | ')
        if len(parts)<4 or not re.fullmatch(r'C[0-9]+',parts[0]):continue
        loc=parts[2].replace(chr(92),'/')
        if not loc.startswith('T5/cl829_mtr_formal_training_entry/exec/'):continue
        if re.search('(?i)private|protect|truth|sealed|heldout|lock|deny|fail|reject|refus|attempt|records/|log/|/out/|cl1330_mt|womd|ssh_',loc):continue
        leaf=loc.rsplit('/',1)[1]
        if re.fullmatch(r'(?i)[a-z_0-9.-]+\.(?:py|sh|json|sha256|tsv|md)',leaf):
            tag=re.fullmatch(r'(?i)(?:.*(?:queue|chain|prod_noise|job_noise|noise_|readback_ledger|judge_noise|make_prod|ledger_4090).*)\.(?:json|py|sh|md)',leaf)
            if tag and parts[1] in ('exec','sha') and re.fullmatch('[a-f0-9]{64}',parts[3]):
                log('indexed program',i,parts[0],loc[3:],parts[3])
    for k,i,frag in [('chain',99,"'pass': bool(ok)"),('chain',131,"v['job_sha256'].encode() not in doc"),
                     ('chain',221,'rc=rc, waits=waits, continued=fails'),('readback',44,"('N1', 'N1b')"),
                     ('readback',63,"'ledger_jsonl_sha256'"),('readback',64,"'checkpoint_sha256'"),
                     ('prodjudge',61,'v_gate if what'),('prodjudge',62,"c['windows']"),('prodjudge',63,"'cause_needed'"),
                     ('compare',46,'== b[k].reshape')]:
        eq(k+' '+str(i)+' '+frag,frag in sources[k][i-1],True)
    log('Original zero outputs only provide a local gate name, boolean, counts, list and cause flag. External job and parent bindings stay necessary.')
    pin()
print('Full readback and original production zero schema')
