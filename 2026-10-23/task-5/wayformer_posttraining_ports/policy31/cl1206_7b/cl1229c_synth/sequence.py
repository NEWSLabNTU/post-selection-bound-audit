"""Fail closed before the unchanged pair. No retries."""
import os,sys,hashlib,json,stat,subprocess,traceback
from pathlib import Path as P
Z=P('/home/thsxw/cl788/cl1229c_synth')
def check():
    if P.cwd()!=Z or Z.resolve()!=Z or stat.S_IMODE(Z.stat().st_mode)!=0o700 or Z.stat().st_uid!=os.getuid():raise ValueError('root')
    if os.environ['CUDA_VISIBLE_DEVICES']!='' or sys.flags.optimize or not sys.flags.isolated:raise ValueError('isolation')
    for k,h in json.loads((Z/'files.json').read_bytes()).items():
        p=Z/k
        if p.resolve()!=p or Z not in p.parents or hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('table')
def main():
    check()
    (Z/'cases').mkdir()
    cases=[]
    for tag in ('nf','unknown','bad'):
        check()
        run=subprocess.run([sys.executable,'-IBS',str(Z/'branch_check.py'),tag],stdin=subprocess.DEVNULL,capture_output=True)
        if run.returncode!=3 or run.stdout or run.stderr:raise ValueError('case '+tag+' rc '+str(run.returncode))
        case=json.loads((Z/(tag+'_observation.json')).read_bytes())
        if case['tag']!=tag or case['exit']!=3:raise ValueError('receipt')
        cases.append(case)
        print('CASE_ACCEPT',tag,case['receipt_sha256'],flush=True)
    check()
    subprocess.run([sys.executable,'-IBu',str(Z/'exercise.py')],stdin=subprocess.DEVNULL,check=True)
    pair=json.loads((Z/'result.json').read_bytes())
    if pair.get('status')!='SYNTHETIC_PASS':raise ValueError('pair')
    check()
    return dict(status='PASS',cases=cases,pair=pair)
try:output=main()
except BaseException as ex:
    traceback.print_exc()
    output=dict(status='STOP',kind=type(ex).__name__)
with (Z/'summary.json').open('xb') as f:
    f.write((json.dumps(output,sort_keys=True)+'\n').encode())
    f.flush()
    os.fsync(f.fileno())
