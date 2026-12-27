"""CL1250. Conditional projections from public timing logs. Reuse the cohort and interval arithmetic."""
from pathlib import Path
import runpy,io,contextlib,hashlib,math,csv,json
from datetime import timedelta
p=Path(__file__).resolve().parent
base=p.parent/'cl471_wayformer_training'/'remote'/'ssh142_log'
executor=p.parent/'cl829_mtr_formal_training_entry/exec/cl1250_142_probe'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
for n in [3030,3031,3032,3033,3034,3035]:
    site=base/(str(n)+'_10.2.15.142')
    meta=json.loads((site/'meta.json').read_text())
    assert meta['rc']==0
    # ssh142.py hashes the sent string. Windows write_text adds CR on disk.
    request=(site/'request.txt').read_bytes()
    original=[p/'inventory142.sh',p/'meter142.py.sh',p/'state142.sh',p/'timing142.sh',executor/'pre.sh',executor/'run.sh'][n-3030]
    sent=original.read_bytes()
    assert request==sent.replace(b'\n',b'\r\n') and hashlib.sha256(sent).hexdigest()==meta['request_sha256']
    for name in ['stdout','stderr']:
        assert meta[name+'_sha256']==sha(site/(name+'.txt'))
    if n==3035:
        assert meta['request_sha256']==sha(executor/'run.sh')
        assert 'received '+sha(executor/'probe_bound.py') in (site/'stdout.txt').read_text()
    print('Matched 142',n,meta['stdout_sha256'])
with contextlib.redirect_stdout(io.StringIO()) as capture:
    src=runpy.run_path(str(p/'forecast.py'))
assert capture.getvalue().splitlines()==(p/'FORECAST.txt').read_text(encoding='utf-8-sig').splitlines()
F=src['F']
print('Symmetric slowdown breakeven, share of unpressured compute duration:',1/(F-1))
print('If 07 experiences that ratio all the way, 08 must run faster than this duration multiplier:',1/(1-1/F))
print('Under load disk minus synthetic, MiB/s (not process attribution):',src['parts']['loaded']['disk_read_MiBs']-src['parts']['loaded']['probe_read_MiBs'])
for frac in [0,.1,.25,.5,1]:
    for title,key in [('06_reference','warm'),('07_baseline','cur')]:
        f=1+frac*(F-1)
        src['scenario'](title+' affected_share='+str(frac),src[key],src[key],f,f)
