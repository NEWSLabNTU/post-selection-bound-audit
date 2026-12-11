from target import r
from pathlib import Path
import json,subprocess,sys,time
def execute(script,*args):
    subprocess.run([sys.executable,'-B',str(r/script),*args],check=True)
if __name__=='__main__':
    start=r/'ssh_log/0005_10.2.15.142'
    while not (start/'meta.json').is_file(): time.sleep(10)
    if json.loads((start/'meta.json').read_bytes())['rc']!=0: raise RuntimeError('S1 failed; retained raw evidence')
    lines=(start/'stdout.txt').read_text().splitlines()
    summary,=[json.loads(line.split(' ',1)[1]) for line in lines if line.startswith('CL829_S1_SUMMARY ')]
    if summary['result']!='PASS': raise RuntimeError(summary)
    execute('run.py','s2')
    for arm in ('ref_a','ref_b'): execute('fit.py',arm)
    execute('compare.py','identical')
    execute('resume.py')
    execute('fit.py','ref_c')
    execute('compare.py','resume')
    for arm in ('native_a','native_b'): execute('fit.py',arm)
    execute('compare.py','native-description')
    execute('fit.py','timing_non_strict')
