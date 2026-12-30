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
  "1043": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\diagnose_acl_print28g.txt",
    "ab2a6206a46f91c1d48563fe71d439fd8c75679110ffaf65e2e9c85e422b2696"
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


import os,subprocess
tool=Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
body="""$ErrorActionPreference='Stop'
$PSHOME
$env:PSModulePath
Get-Module -ListAvailable -Name Microsoft.PowerShell.Security | ForEach-Object { $_.Path }
try {Import-Module Microsoft.PowerShell.Security -ErrorAction Stop -Verbose} catch { $_.Exception.ToString() }
"""
r=subprocess.run([str(tool),'-NoProfile','-NonInteractive','-Command',body],capture_output=True,stdin=subprocess.DEVNULL)
print('diagnostic',r.returncode,r.stdout.decode('utf-8','replace'),r.stderr.decode('utf-8','replace'))
print('script post',sha(script.read_bytes()))
