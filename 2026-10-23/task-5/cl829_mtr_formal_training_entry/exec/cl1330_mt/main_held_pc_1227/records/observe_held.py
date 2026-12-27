from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import subprocess,shutil
b=(root/"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json").read_bytes()
ck('release',sha(b),'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9')
rel=json.loads(b)
for k,v in json.loads("{\"C940\":\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\staged_r11.py\",\"C941\":\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection39.py\",\"C942\":\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\endpoint40.py\",\"C943\":\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign_joint.py\",\"C945\":\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\projection_sign\\\\womdr\\\\projection_sign.py\",\"C946\":\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\fit29\\\\main.py\"}").items():
    path=root/v
    pin=sha(path.read_bytes())
    ck(k,pin,rel['code'][path.relative_to(mt/'first_read_two_kept/code').as_posix()])
    say('PIN',k,pin)
# Only the named parent. No child listings or ACL changes.
p=root/'cl_mainline_private_20261226'
cmd="""$ErrorActionPreference='Stop'
$me=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
Write-Output $PSVersionTable.PSVersion.ToString()
Write-Output $me
$a=Get-Acl -LiteralPath '"""+str(p)+"""'
Write-Output $a.Sddl
Write-Output $a.GetOwner([System.Security.Principal.SecurityIdentifier]).Value
"""
ps=shutil.which('pwsh')
say('host',ps)
a=subprocess.run([ps,'-NoProfile','-NonInteractive','-Command',cmd],capture_output=True)
say(a.stdout.decode('utf8','replace'),a.stderr.decode('utf8','replace'))
ck('native observed',a.returncode,0)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
