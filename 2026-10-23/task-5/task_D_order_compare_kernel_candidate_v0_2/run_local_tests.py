"""Local stdlib test recorder. Does not import or execute a Linux candidate."""
import hashlib
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

root=Path(__file__).parent
parser=argparse.ArgumentParser();parser.add_argument('--out',default='local_tests_02');args=parser.parse_args()
if '/' in args.out or '\\' in args.out or args.out in ('.','..'):raise ValueError('simple new result name')
out=root/args.out
if out.exists():raise FileExistsError('preserve prior test record')
out.mkdir()
def hashes():
    return {p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob('*.py')) if out not in p.parents}
before=hashes();started=time.time_ns()
argv=[sys.executable,'-B','-S','-m','unittest','-v','tests_local','tests_revision']
row=subprocess.run(argv,cwd=root,capture_output=True)
(out/'stdout.txt').write_bytes(row.stdout);(out/'stderr.txt').write_bytes(row.stderr)
after=hashes()
record={'argv':argv,'started_ns':started,'finished_ns':time.time_ns(),'exit_code':row.returncode,
        'implementation_before':before,'implementation_after':after,'same_implementation':before==after,
        'linux_probe_executed':False,'sdk_executed':False,'server_execution_approved':False}
(out/'RUN.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(record,indent=2))
raise SystemExit(row.returncode)
