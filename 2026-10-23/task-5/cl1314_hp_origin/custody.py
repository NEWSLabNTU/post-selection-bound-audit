"""Local administrative bindings only. No issuance or network."""
from pathlib import Path
import ast, json, re
from hashlib import sha256
D=Path(__file__).resolve().parent
ROOT=D.parent
BASIS="c6823390f83452ff6623fa40c602f86e77dd6eb5a76c65faafcca9f068aff19a"
RUN='HP-M-CL1314-a01'
HOST='10.4.42.241'
def need(c):
    if not c:raise ValueError('HOLD')
def sha(x):return sha256(x).hexdigest()
def verify():
    b=(D/'basis.tsv').read_bytes()
    need(sha(b)==BASIS)
    rows=[l.split('\t') for l in b.decode().splitlines()]
    need(len(rows)==25)
    src={}
    for i,(h,n) in enumerate(rows,1):
        data=(ROOT/n).read_bytes()
        need(sha(data)==h)
        src[i]=data.decode('utf-8-sig').splitlines()
    need('RESULT: PASS' in src[18] and rows[16][0] in src[18][1])
    need(rows[16][0] in src[16][-2] and rows[17][0] in src[16][-1])
    h0=json.loads('\n'.join(src[7]))
    need(h0['result']=='METADATA_MATCH' and h0['outer_exit']==0 and h0['host']=='241')
    need(h0['thread']=='01a26fb4-fe0d-71a1-9379-297cee1e1da9' and h0['sha256_stdin']==rows[3][0])
    need(rows[6][0] in src[6][1] and 'closed, no retry' in src[6][1])
    pins=ast.literal_eval(ast.parse('\n'.join(src[12])).body[1].value)
    versions={}
    for i,s in enumerate((20261006,20261007,20261008)):
        p=pins[s]
        need(p['ledger_dir']=='/home/thsxw/cl999_ho7b_decision/ledger_s%d'%s)
        need(src[11][12+4*i]=='ledger %d rows 4817 files 4819 bytes 23148481840'%s)
        need(('ledger ledger_s%d: rows 4817; actions 3139908;'%s) in src[24][126+2*i])
        versions[s]=(p['ledger_header_sha256'],p['ledger_index_sha256'])
        for j,(key,h) in enumerate(zip(('HEADER.json','LEDGER.jsonl'),versions[s])):
            need(src[11][10+4*i+j]=='ledger %d %s %s'%(s,key,h))
            need(h in src[24][126+2*i+j])
            need(any(l.startswith('C%d | line |'%(59+2*i+j)) and h in l for l in src[10]))
            need(any(l.startswith('%s\t%s\t%s\t'%(s,key,h)) for l in src[19]))
    need(src[24][133]=='LEDGERS CHECK: PASS')
    script=src[23]
    need(script[0]=="exec python3 -I -B -S - <<'HP_M_CL1314_a01'" and script[-1]=='HP_M_CL1314_a01')
    tree=ast.parse('\n'.join(script[1:-1]))
    calls=[n.func.attr for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)]
    need(calls.count('open')==1 and calls.count('listdir')==1 and calls.count('stat')==2)
    need(set(calls)<=set('open listdir stat fstat close append fullmatch S_ISDIR S_ISREG getuid geteuid uname'.split()))
    return versions,rows[22][0],ROOT/rows[21][1]
if __name__=='__main__':
    verify()
    print('PASS original holder, H0 closure, three historical header and index pairs across production, H1, keys and pins, approval and script. Local checks only.')
