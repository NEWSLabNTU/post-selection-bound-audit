"""PC only. Render four fixed ASCII entry points; no shell invocation."""
import hashlib,re,sys,traceback
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
def same(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise ValueError(k)
def h(b):return hashlib.sha256(b).hexdigest()
def main():
    py=(W/'gate08.py').read_bytes()
    same('source',h(py),'100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0')
    compile(py,'gate08.py','exec')
    wrapper=(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py').read_bytes()
    same('wrapper',h(wrapper),'93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
    rule=next(x for x in wrapper.decode().splitlines() if x.startswith('DENY = '))
    deny=re.compile(rule.split('r"',1)[1].rsplit('"',1)[0])
    folder=W/'requests'
    folder.mkdir()
    for stage in ('I01','P01','T01','B01'):
        start=("nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?\n"
               "set -eu\numask 077\n"
               "exec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - "+stage+" <<'CL829_END_DEV08'\n").encode()
        src=py.replace(b'\r\n',b'\n').rstrip(b'\n')+b'\n'
        raw=start+src+b'CL829_END_DEV08\n'
        same(stage+' first',raw.startswith(b'nvidia-smi'),True)
        same(stage+' rule',deny.search(raw.decode()) is None,True)
        same(stage+' delimiter',raw.splitlines().count(b'CL829_END_DEV08'),1)
        path=folder/('DEV08_'+stage+'.sh')
        with path.open('xb') as out:out.write(raw)
        same(path.name,h(path.read_bytes()),h(raw))
        same(stage+' body',path.read_bytes()[len(start):-len(b'CL829_END_DEV08\n')]==src,True)
        same(stage+' local transcript occupied',(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'/('dev08_118_'+stage+'.txt')).exists(),False)
    print('PASS package only; no field request issued')
if __name__=='__main__':
    with (W/'records/pack08.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
