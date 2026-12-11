"""Launch diagnostics only after sealed training and its final audit finish."""
from pathlib import Path
import json,time,subprocess,sys,hashlib
ROOT=Path(__file__).absolute().parent

def main():
    while not (ROOT/'results/final_audit.json').exists():time.sleep(10)
    assert json.loads((ROOT/'results/final_audit.json').read_text())['passed']
    m=json.loads((ROOT/'POSTFIT_REGISTRATION.json').read_text())
    assert all(hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h for n,h in m['files'].items())
    for name in ['diagnostics.py','support_audit.py','supplement.py','development_audit.py']:
        subprocess.run([sys.executable,'-u',str(ROOT/name)],check=True)
    (ROOT/'results/postfit_complete.json').write_text(json.dumps(dict(passed=True,registration_sha256=hashlib.sha256((ROOT/'POSTFIT_REGISTRATION.json').read_bytes()).hexdigest(),threshold_changes=False,local_model_training=False)),encoding='utf-8')
    print('POSTFIT_COMPLETE',flush=True)

if __name__=='__main__':main()
