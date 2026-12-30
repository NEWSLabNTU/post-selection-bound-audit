from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "1033": [
    "cl1329_keyan11\\four_tables_28g_print\\receive_pair.py",
    "9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f"
  ],
  "1040": [
    "cl_mainline_coord_resume_20261226\\takeover\\acl_readonly_print28g.py",
    "78a649019715df8b653c0d53b1b00cb5d3dad83ed074b0c03275c2ee79477d9c"
  ],
  "1041": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\acl_readonly_print28g.txt",
    "21b8bc0bb83c051e2c1d99bc70334b3a320adf4d5262ee6faafc7f50cf6a9ea2"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


import stat,os,subprocess
tree=ast.parse(v[1033])
code=next(n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str) and 'GetAccessRules' in n.value)
tool=Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
folder=script.resolve().parent/'private_print28g_01'
print('original WindowsPowerShell command',repr(code))
proc=subprocess.run([str(tool),'-NoProfile','-NonInteractive','-Command',code],
                      stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                      env=dict(os.environ,PRINT28G_CHECK_DIR=str(folder)))
print('original proc raw',proc.returncode,repr(proc.stdout),repr(proc.stderr))
print('decoded',proc.stderr.decode('utf-8','replace')[:1800])
print('script post',sha(script.read_bytes()))
