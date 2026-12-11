from pathlib import Path
import hashlib
import difflib
import re
import json
ROOT=Path(__file__).resolve().parent.parent
HERE=Path(__file__).resolve().parent
REC=HERE/'records'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    return p.read_text(encoding='utf-8-sig')
def check(tag,observed,expected):
    print(tag,'observed=',observed,'expected=',expected,flush=True)
    assert observed==expected,tag
def numbered(p,dest):
    (REC/dest).write_text(''.join(f'{i:4} {s}\n' for i,s in enumerate(read(p).splitlines(),1)),encoding='utf-8')
def main():
    doc=HERE/'DISPATCH_CODEX_REBUTTAL_AND_B3R5_CL835_r2.md'
    pin='5bb8313584db9d190237c5fdfc186df681357dfef141e084e6b7e556f9df8472'
    receipt=read(HERE/('CLAIMS_'+doc.stem+'.txt')).splitlines()
    check('dispatch',sha(doc),pin)
    check('receipt',[receipt[1],receipt[-1]],['draft sha256 after fill: '+pin,'RESULT: PASS'])
    paths={}
    for k,n,h in re.findall(r'^(C\d+) \| sha \| T5\\([^|]+?) \| ([a-f0-9]{64})$',read(doc),re.M):
        if k in ('C01','C06'):
            print('procedural premises',k,'bound by dispatch receipt')
            continue
        p=ROOT/n
        check(k+' '+n,sha(p),h)
        paths[k]=p
        numbered(p,k+'.txt')
    numbered(doc,'dispatch.txt')
    (REC/'r4_to_r5.diff').write_text(''.join(difflib.unified_diff(read(paths['C04']).splitlines(True),read(paths['C03']).splitlines(True),'r4','r5')),encoding='utf-8')
    # Read retained source excerpts from the earlier independent review, only the relevant paths.
    prev=ROOT/'cl835_cl286_rev11_final_confirm'/'records'
    for name,ranges in [('entry',[(25,59),(242,247),(318,371),(433,447),(465,496),(550,560),(587,605),(711,714),(736,749),(753,775),(779,810),(821,847),(850,877),(1008,1047),(1095,1103)]),('ctrl',[(96,122),(162,186),(465,477),(492,507),(583,594),(599,631)])]:
        lines=read(prev/(name+'.txt')).splitlines()
        with (REC/(name+'_excerpts.txt')).open('w',encoding='utf-8') as f:
            for lo,hi in ranges:
                for i in range(lo,hi+1):
                    print(lines[i-1],file=f)
    print('RESULT: PASS')
if __name__=='__main__':
    main()
