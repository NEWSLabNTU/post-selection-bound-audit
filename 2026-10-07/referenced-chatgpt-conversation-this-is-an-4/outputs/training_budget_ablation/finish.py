"""Complete the fixed protocol; no result-dependent stopping or checkpoint choice."""
from pathlib import Path
import subprocess,time,json,sys
here=Path(__file__).absolute().parent;plan=json.loads((here/'plan.json').read_text());root=Path(plan['run_root'])
while True:
    ready=[]
    for worker in range(3):
        p=root/('progress_worker_'+str(worker)+'.json')
        ready.append(p.exists() and json.loads(p.read_text())['status']=='complete')
    if all(ready):break
    time.sleep(5)
for file in ('report.py','audit.py','influence.py','plot_curves.py','audit_figures.py','write_report.py','package_results.py'):
    result=subprocess.run([sys.executable,'-u',str(here/file)])
    if result.returncode:raise SystemExit(result.returncode)
print('TRAINING_BUDGET_COMPLETE_WITH_AUDIT',flush=True)
