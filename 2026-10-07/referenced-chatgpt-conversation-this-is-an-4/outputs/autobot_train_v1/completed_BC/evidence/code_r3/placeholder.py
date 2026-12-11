import sys,time,shutil
from pathlib import Path
root,run=map(Path,sys.argv[1:]);time.sleep(.5)
for name in ['order.jsonl','epochs.jsonl']:shutil.copy2(root/name,run/name)
time.sleep(3)
