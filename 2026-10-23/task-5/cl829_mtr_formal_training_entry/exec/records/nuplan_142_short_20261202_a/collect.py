from target import remote,r
from stage import stage
from pathlib import Path
import base64,contextlib,hashlib,json,sys
from contextlib import redirect_stdout
arm=sys.argv[1]
selected=sys.argv[2:]
folder=r/arm/'observed'
folder.mkdir(parents=True,exist_ok=True)
body="import base64,hashlib,json\nfrom pathlib import Path\nroot=Path.cwd()\nfor glob in "+repr(selected)+":\n for p in sorted(root.glob(glob)):\n  if p.is_file():\n   b=p.read_bytes(); print(json.dumps([str(p.relative_to(root)),hashlib.sha256(b).hexdigest(),base64.b64encode(b).decode()]))"
command='cd '+stage+'/'+arm+" || exit 1\npython3 -B - <<'PY'\n"+body+"\nPY\n"
sys.path.insert(0,str(r.parents[1]))
from pc_archive_one import DiscardConsole
with redirect_stdout(DiscardConsole()): remote('collect_'+arm+'_'+str(len(list(folder.rglob('*')))),command,180)
want=hashlib.sha256(command.encode()).hexdigest()
d=next(d for d in sorted((r/'ssh_log').glob('????_10.2.15.142'),reverse=True) if (d/'meta.json').is_file() and json.loads((d/'meta.json').read_bytes())['request_sha256']==want)
for line in (d/'stdout.txt').read_text().splitlines():
    n,h,b=json.loads(line); dest=folder/n
    raw=base64.b64decode(b); assert hashlib.sha256(raw).hexdigest()==h
    dest.parent.mkdir(exist_ok=True,parents=True)
    if dest.exists(): assert dest.read_bytes()==raw
    else: dest.write_bytes(raw)
    print(n,len(raw),h)

