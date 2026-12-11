from pathlib import Path
import subprocess,sys
r=Path(__file__).absolute().parent
for stage in ['plan','SF','WF','package']:
    subprocess.run([sys.executable,'-u',str(r/'dev_acquisition.py'),stage],check=True)
print('DEVELOPMENT_PREPARATION_COMPLETE',flush=True)
