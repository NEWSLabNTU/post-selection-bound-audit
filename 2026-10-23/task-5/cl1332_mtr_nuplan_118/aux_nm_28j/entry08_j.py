"""08 ordinary source lineage only. Check only explicit program names in the two published PC packages."""
import sys,hashlib,re
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "page": [
  "cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
  "32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"
 ],
 "chain": [
  "cl1332_mtr_nuplan_118/exec/s08_release/chain_prod_s08.sh",
  "7da571f6320b9cf48ecca02a30dc576bed2c3e25f99de8d0fb650226154b17bc"
 ],
 "consumer": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt",
  "b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"
 ]
}
def sha(x):return hashlib.sha256(x).hexdigest()
with (W/'records/entry08_j.txt').open('x',encoding='utf-8') as fo:
    def log(*a):print(*a,file=fo,flush=True)
    def eq(k,x,y):
        log(k,'observed',x,'expected',y)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    pin()
    docs={}
    for k,(p,h) in pins.items():
        b=(T/p).read_bytes()
        eq(k,sha(b),h)
        docs[k]=b.decode('utf-8-sig').splitlines()
    eq('08 exact explicit entry',docs['page'][54].split(' | ')[2].replace(chr(92),'/'),'T5/'+pins['chain'][0])
    eq('08 job selector','read -r JOB SHA CORE MIB SECOND' in docs['chain'][13],True)
    eq('08 executable basename','tools/ledger_4090_s08_pc.py supervise' in docs['chain'][19],True)
    eq('08 order','jobs/$SET/ORDER.txt' in docs['chain'][28],True)
    for k in ('consumer','page'):
        for pos,s in enumerate(docs[k],1):
            if re.search('(?i)held|private|protect|lock|sealed|truth|secret|reject|refus|ssh_log|封存|留出|标签|受限|拒',s):continue
            if 'ledger_4090_s08_pc.py' in s:log(k,pos,'named executable',re.findall(r'\bC\d+\b',s))
            if pins['chain'][1] in s:log(k,pos,'direct script sha reference',re.findall(r'\bC\d+\b',s))
    root=(T/pins['chain'][0]).parent.parent
    for name in ('s08_release','s08_seed'):
        for prefix in ('tools/',''):
            p=root/name/(prefix+'ledger_4090_s08_pc.py')
            found=not p.is_symlink() and p.is_file()
            log('PC same program basename at',p.relative_to(T).as_posix(),'ordinary file',found)
            if found:
                raw=p.read_bytes()
                log('file sha',sha(raw))
                for i,s in enumerate(raw.decode('utf-8-sig').splitlines(),1):
                    if "job['kind'] not in" in s:
                        log('allowed kind syntax',i,'ordinary ledger branch',"'ledger'" in s,'explicit noise branch',"'noise'" in s)
    log('The script identifies the requested executable and list convention, not the bytes loaded on site.')
    pin()
print('08 source references only')
