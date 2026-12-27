"""Only the named, stored lookc_after08 administrative receipts. Never invokes a wrapper."""
from pathlib import Path
from datetime import datetime,timedelta
import hashlib,re,sys,traceback
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
D=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
PINS={
  "145203": "ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801",
  "151217": "5ab02a066f02b1e741b2efc14c37bb9146a3757dca55d254fd433f41353dbbcc",
  "153231": "69750d3e55ae6c05f4ac7fb92e0cd60ba06d11186978d4af240a4ccfe67d4e61",
  "155245": "bb2953581b718723144f690a649f26567080338d3e3cb7cd8bab5e54757b271a",
  "161258": "74c39e2ef65ee86ae40968a3ca53f6fa54fad2d0724599d9604a01db000db90f",
  "163319": "26f8caf8d3281c915c6d3160e94032c4f75bfabcaaf61b32494b095f80eb4547",
  "165332": "4d9057cf7790b6a05eb4e00d783b614a8c35eb47c4c36aa14ee6935d1d3312cb",
  "171346": "77ce92bb4f0f45372928fc1195cac1ab4d16af6948201e6e65399bac6a7f5ee7",
  "173400": "c9efb648afb0bd921861e0371da572a1dc2b0a1dee0143c475783a6620f7c477",
  "175415": "e9b771b44152517b47587be296683e26dbd2b99f682c3ec7bcd2e490284a79bf",
  "181429": "86adf21744b50bb0b5c553575c3ceb0354803e38c1df12e1085b121680669836",
  "183443": "2720038c674a367eac0f8ddab14dfd66170df4ddd7e1602d0d93255faaca4969",
  "185457": "fc2ab107791cb6a2a3928a69172d9b952d12fdc5b4033966c5430cca29479f21",
  "191510": "0f321a9d9ba5f11782e6891fcd61a1df8bff23542ff5cd153d3d08aec6c169a4",
  "193524": "6a73519d0ae4bf18948ae5f3f9fd1ef785b2aea1a1294938ae353ca793b1b42b",
  "195538": "a52bc5e1cd5eb725c579c96a153b702c729f10177dd3298ef6858bd830902821",
  "201552": "ecf2cb99d1f25af71baac068765cc1f6e67acf37cc5c11b6fa998b3e3d0ede19"
}
LOOK='990e1095b3395748accaea282134a53c386d444a7ab5fd72cb34a5fd268652ff'
def same(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise ValueError(k)

def main():
    print('PC inventory time',datetime.now().astimezone().isoformat())
    print('nonrecursive name scope',D,'score_gates_lookc_after08_w26??????.txt from 145203')
    stamps=sorted(m[1] for p in D.glob('score_gates_lookc_after08_w26??????.txt')
         if (m:=re.fullmatch('score_gates_lookc_after08_w26([0-9]{6})[.]txt',p.name)) and m[1]>='145203')
    print('existing names',stamps)
    print('files outside the pinned slice, not opened',sorted(set(stamps)-set(PINS)))
    events={}
    end=None
    for stamp,wanted in PINS.items():
        p=D/('score_gates_lookc_after08_w26'+stamp+'.txt')
        raw=p.read_bytes()
        print('file',p.relative_to(T))
        same('sha256',hashlib.sha256(raw).hexdigest(),wanted)
        lines=raw.decode('utf-8-sig').splitlines()
        same('look',lines[2],'SCRIPT_SHA256 '+LOOK)
        same('observation only',[x.strip() for x in lines if x.startswith('SSH_EXIT ')],['SSH_EXIT 0'])
        same('observation end count',lines.count('AFTER08_END'),1)
        same('after chain',any(re.match(r'\s*1636166\s+\d+\s+bash tools/after_prod_s08\.sh\s*$',x) for x in lines),True)
        same('run chain',any(re.match(r'\s*2217286\s+\d+\s+bash run\.sh\s*$',x) for x in lines),True)
        moment=datetime.fromisoformat(lines[6].strip())
        if end:print('since preceding remote observation in seconds',int((moment-end).total_seconds()))
        end=moment
        print('remote observation L7',lines[6], 'PC L'+str(len(lines)),lines[-1])
        for i,x in enumerate(lines,1):
            a=re.fullmatch(r'(\S+) PART_(\d\d) (try|exit) (.*)',x.strip())
            if a:
                k=a[2],a[3]
                if k not in events:events[k]=(x.strip(),stamp,i)
                elif events[k][0]!=x.strip():same('repeated tail '+str(k),x.strip(),events[k][0])
            if re.match(r'^\s*\d+\s+\d+\s+.*diag_full_s08\.py ',x) and 'prod_formal_s08.json' in x:
                print('own PID L'+str(i),x.split()[0],'diag_full_s08.py prod_formal_s08.json')
            if re.search(r'\b(?:CAUSE_END|AFTER_END|CAUSE_EXIT|MERGE_EXIT|JUDGE_EXIT)\b',x):
                print('terminal token L'+str(i),re.findall(r'\b(?:CAUSE_END|AFTER_END|CAUSE_EXIT|MERGE_EXIT|JUDGE_EXIT)\b',x))
        if stamp==max(PINS):
            print('advertised PART file names only, no content read')
            for i,x in enumerate(lines,1):
                m=re.search(r'\s((?:DIAG64_)?PART_\d\d\.json|PART_\d\d\.\d+\.out|RUN\.log)$',x)
                if m:print('L'+str(i),m[1])
            print('terminal marker lines',[i for i,x in enumerate(lines,1) if re.search(r'\b(?:CAUSE_END|AFTER_END|CAUSE_EXIT|MERGE_EXIT|JUDGE_EXIT)\b',x)])
            print('conditional earliest 1200s after PC_END if loop has remaining observations',datetime.fromisoformat(lines[-1].split()[1])+timedelta(seconds=1200))
    print('events: unique timestamped source lines, first occurrence')
    for (part,stage),(x,tag,no) in events.items():
        print(tag,'L'+str(no),x)
        if stage=='exit':same('part '+part+' rc',x.split()[3],'0')
    print('reported exits',sorted(k[0] for k in events if k[1]=='exit'))
    print('reported starts with no exit in slice',sorted(k[0] for k in events if k[1]=='try' and (k[0],'exit') not in events))
    print('complete inventory only, not acceptance or causal judgment')
if __name__=='__main__':
    with (W/'records'/'collect01.txt').open('x',encoding='utf8') as f, redirect_stdout(f),redirect_stderr(f):
        try:main()
        except Exception:
            traceback.print_exc()
            raise SystemExit(1)
