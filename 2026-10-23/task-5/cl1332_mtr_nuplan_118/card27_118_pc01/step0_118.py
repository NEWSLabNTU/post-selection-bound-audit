"""PC: dispatch bindings only. No imports from the task, no SSH."""
import sys, hashlib, re, traceback
from contextlib import redirect_stdout,redirect_stderr
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
DOC = T5 / 'cl_mainline_coord_resume_20261226/takeover/PREP_CARDS_AND_NONLABEL_ID_20261227.md'
SIDE = T5 / 'cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_CARDS_AND_NONLABEL_ID_20261227.txt'
PIN = '7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2'
def same(name, got, want):
    print(name, 'observed', got, 'expected', want,flush=True)
    if got != want: raise ValueError(name)

def read(p, pin):
    data = p.read_bytes()
    same(p.name, hashlib.sha256(data).hexdigest(),pin)
    return data.decode('utf-8-sig').splitlines()

def step():
    print('PC',datetime.now().astimezone().isoformat(),'step0',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    same('adjacent receipt', SIDE.is_file(), True)
    receipt = read(SIDE,'c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
    same('end', receipt[-1], 'RESULT: PASS')
    same('body identity',receipt[1],'draft sha256 after fill: '+PIN)
    lines=read(DOC,PIN)
    claims=lines[lines.index('```claims')+1:lines.index('```')]
    same('number',len(claims),19)
    ids=set()
    for line in claims:
        num,kind,name,pin=line.split(' | ')
        if kind!='sha' or num in ids or not name.startswith('T5\\') or '..' in name or not re.fullmatch('[a-f0-9]{64}',pin):
            raise ValueError(num)
        ids.add(num)
        print(num,kind,'digest only')
        same(name,hashlib.sha256((T5/name[3:]).read_bytes()).hexdigest(),pin)
    same('unique',len(ids),19)
    same('118 original wrapper identity',hashlib.sha256((T5/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py').read_bytes()).hexdigest(),'93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
    print('PC prior wrapper records filename filter', 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/*card27*', 'names only')
    names=sorted(p.name for p in (T5/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records').glob('*card27*'))
    print('observed',names,'expected [] for unused CARD27 name')
    print('Full digest checks only. Not a site check or a permit.')

if __name__=='__main__':
    with (HERE/'records/step0_118.txt').open('x', encoding='utf-8') as f,redirect_stdout(f),redirect_stderr(f):
        try: step()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
