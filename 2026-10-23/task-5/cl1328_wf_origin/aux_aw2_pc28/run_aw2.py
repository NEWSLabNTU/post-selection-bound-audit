"""Local order and paper runner only. Inputs are fixed code and office records only."""
from pathlib import Path
import hashlib,re
D=Path(__file__).resolve().parent
T=Path("D:/Codex/2026-10-23/task-5")
A=T/'cl_mainline_coord_resume_20261226/takeover'
def eq(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if type(w)!=type(g) or w!=g:raise SystemExit(2)
def pin(k,p,h):
    b=p.read_bytes()
    eq(k+' bound PC document',True,p.resolve(strict=True)==p and hashlib.sha256(b).hexdigest()==h)
    return b.decode('utf8')
def office(name,h,rh,n):
    md=pin(name,A/(name+'.md'),h)
    r=pin('adjacent receipt',A/('CLAIMS_'+name+'.txt'),rh).splitlines()
    eq('binding',True,r[1]=='draft sha256 after fill: '+h)
    eq('last','RESULT: PASS',r[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',md,re.M)
    eq('count',n,len(rows))
    eq('office receipt text only',n,sum(r.count(f'{k} sha {T/p} expected {v} | observed {v} | MATCH')==1 for k,p,v in rows))
    return {k:(T/p,v) for k,p,v in rows}
with (D/'records/cases.txt').open('x',encoding='utf8',newline='\n') as f:
    eq('only AW2',True,D==T/'cl1328_wf_origin/aux_aw2_pc28')
    refs=office('DISPATCH_AUX_ENGINEERING_WOMD_28A','c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4','53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad',20)
    office('ORDER_AUX_FOUR_PC_EVIDENCE_20261228','1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba','511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c',17)
    for k in ('C13','C172','C170','C179','C208'):pin(k,*refs[k])
    b=pin('closed labels',D/'aw2_keys.py','d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca')
    ns={'__builtins__':__builtins__}
    exec(compile(b,'aw2_keys.py','exec'),ns)
    for name,expected in (('complete','PAPER_ONLY'),('same_count_bad_order','Q_ORDER'),
                          ('wrong_amplitude','AMPLITUDE_INDEX'),('n2_missing_key','N2_KEY_MISSING')):
        eq(name,expected,ns['paper_only'](name))
    print('PASS four invented-key cases. No real rows, amplitude draws, scoring, split ruling or access.',file=f)
