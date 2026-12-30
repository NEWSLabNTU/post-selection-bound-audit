"""Prepare local appendix tools only. A separately pinned terminal order reader is still required."""
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
def old(n,pin):
    b=(D.parent/n).read_bytes()
    assert sha256(b).hexdigest()==pin
    return b.decode().replace('29Q_AUDIT06','29Q_AUDIT07').replace('29Q06','29Q07').replace('ND06_PRIVATE','ND07_PRIVATE').replace('30c.stage','30h.stage').replace('ND30F.P1-P6','ND30H.P1-P6')
def save(n,s):
    b=s.encode()
    if n.endswith('.py'):compile(b,n,'exec')
    with (D/n).open('xb') as f:f.write(b)
    assert (D/n).read_bytes()==b
    pin=sha256(b).hexdigest()
    print(n,pin)
    return pin
a=old('annex_f2.py','a4394bff700f32820bb068f54265325e5202b739dce971ca109a81b8fc63697e')
a=a.replace("    prep=load('pre_f.py','33740876ce67259ace542e7679031874a0b8a6091c45d4fcea0ab455e0ec99fe')","    prep=load('pre07.py',sys.argv[2])")
a=a.replace("static.py','09d8bd3b370a25db4921b07f37df1808c52b85de853f3144062fed7891863d2f","static07b.py','ea309e66a681c5b92a137c0ccb3acba2f6dbb06c2f073ec9b1dd0beb16c11fb1")
a=a.replace("join_e.py','5e5577678f10f41cc8ff912760b94620f79e521dfeee1a5d9b6da12f473ba964","assemble07.py','8b38dfbca18814e77280f8fccf39f4cbf3b524a9c200cea091b5a59e7f5d59dc")
a=a.replace('    inv=j.inventory()',"""    resource=(*pins['C8166'],12873)
    need(resource[1]=='3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344')
    j.bind07(*resource)
    inv=j.inventory()""")
a=a.replace('    cmd=p.render(blobs,mapped,proof,registered)',"""    need(reg['resource']==[str(resource[0].relative_to(prep.T)),resource[1],12873])
    cmd=p.render(blobs,mapped,proof,registered,resource=resource)""")
a=a.replace('    need(get(exact)==cmd)',"    if phase=='draft':e.save(exact,cmd)\n    need(get(exact)==cmd)")
a=a[:a.index('    # The original exact command')]+a[a.index("    witness=top/"):]
a=a[:a.index('    for n in (14,')]+"""    for i,line in enumerate(lines):
        if ' # ' in line:lines[i]+=' [C38]'
        if line in roles:lines[i]+=' # Original channel identity [C37][C11]'
    need(all(sum(st.canonical(s)==role for s in lines)==1 for role in roles))
"""+a[a.index('    ac=lines.index'):]
a=a.replace('The original execution order binds','The current execution order binds')
h=save('annex07.py',a)
b=old('attach_f2.ps1','fd11ec9fad001269eb91756c75ce15d4801e6bac29e9b0115887778e4dab6080')
b=b.replace('param([string]$Holder)','param([string]$Holder,[string]$PrePin)').replace('annex_f2.py','annex07.py').replace('a4394bff700f32820bb068f54265325e5202b739dce971ca109a81b8fc63697e',h)
b=b[:b.index('     Test-NdFFile $copyQ')]+"""     $witQ=Join-Path $domainQ 'role_binding.guard'
     foreach($file in @($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill",$copyQ,$witQ)){
        Confirm-Public 'fresh' (!(Test-Path -LiteralPath $file))
     }
"""+b[b.index('     function Test-NdFPage'):]
b=b.replace('$genQ $phase','$genQ $phase $PrePin').replace('     Test-NdFFile $witQ','     Test-NdFFile $copyQ\n     Test-NdFFile $witQ')
assert '$PrePin)' in b and 'Rename-Item' not in b
save('attach07.ps1',b)
