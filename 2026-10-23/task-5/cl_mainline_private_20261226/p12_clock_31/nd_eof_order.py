"""Local reproducer. Synthetic pipes only, deterministic read order in place of Linux selectors."""
from pathlib import Path
import ast, hashlib, os, types, contextlib, json, struct
def source(name, expected):
    b=Path(name).read_bytes()
    v=hashlib.sha256(b).hexdigest()
    print(Path(name).name, "observed",v,"expected",expected)
    assert v==expected
    return b.decode("utf8")
par=source(r"cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\v12\support\parent\parent_q.py","1be31e163f3895b78f375ce9fd2c74171917eb0314f49942d7b2f506196334a5")
cli=source(r"D:\Codex\2026-10-23\task-5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\v12\support\parent\client_q.py","288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319")
patch=source(r"cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\c30\r2\issue\fix_f\q08\l\first_failure_31e.diff","b2acd10ad439cf081cf1ae1b35c2704dd199b17712cd1ef57910e1ce55b97bfb")
def extract(body,names):
    tr=ast.parse(body)
    tr.body=[n for n in tr.body if getattr(n,"name",None) in names]
    scope=dict(os=os,json=json,struct=struct,contextlib=contextlib,selectors=types.SimpleNamespace(EVENT_READ=1,DefaultSelector=Order))
    exec(compile(tr,"<local methods only>","exec"),scope)
    return types.SimpleNamespace(**scope)
class Order:
    def __init__(self):self.fds={}
    def __enter__(self):return self
    def __exit__(self,*a):return False
    def register(self,fd,e):self.fds[fd]=e
    def unregister(self,fd):del self.fds[fd]
    def get_map(self):return self.fds
    def select(self):
        fds=list(self.fds)
        if admin_first:fds.reverse()
        return [(types.SimpleNamespace(fd=x),1) for x in fds]
for l in patch.splitlines():
    if l.startswith("-def _serve("):before=l[1:]
    if l.startswith("+def _serve("):after=l[1:]
assert par.count(before)==1 and "-    result = bytearray()" in patch
par=par.replace(before,after).replace("    result = bytearray()","")
p=extract(par,{"need","Session","_serve"})
c=extract(cli,{"exact","require","receive","Client","unique"})
payload=b'{"first_failure":["AB/fit-combine","ValueError"]}'
for admin_first in [False,True]:
    rx,snd=os.pipe()
    dr,tx=os.pipe()
    adm,wr=os.pipe()
    child=c.Client.__new__(c.Client)
    child.tx,child.rx,child.stopped=snd,dr,False
    sess=p.Session(types.SimpleNamespace(wire=c),0,None,None)
    child.stop()
    os.write(wr,payload)
    os.close(wr)
    retained=bytearray()
    try:
        p._serve(sess,rx,tx,adm,None,retained)
    except EOFError as e:
        outcome=(str(e),bytes(retained)==payload,sess.last)
    else:outcome=("accepted",None,None)
    finally:
        for fd in (rx,tx,adm):os.close(fd)
    expect=('Q-EOF',admin_first,False)
    print("first ready fd inspected:", "admin" if admin_first else "request","observed (error,detail retained,last)",outcome,"expected",expect)
    assert outcome==expect
print('Both paths reject. In the request-first case the candidate loses the synthetic failure stage. Not an observation of the failed run.')
