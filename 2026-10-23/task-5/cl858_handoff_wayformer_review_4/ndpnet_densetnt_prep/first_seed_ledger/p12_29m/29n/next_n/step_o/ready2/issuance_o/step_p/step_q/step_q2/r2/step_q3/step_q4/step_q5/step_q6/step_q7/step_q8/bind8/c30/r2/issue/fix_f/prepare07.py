from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
W=D.parents[3]
C=W/'c30'
def src(p,pin):
    b=p.read_bytes()
    assert sha256(b).hexdigest()==pin
    return b.decode()
def save(p,s):
    b=s.encode()
    if p.suffix=='.py':compile(b,str(p),'exec')
    with p.open('xb') as f:f.write(b)
    assert p.read_bytes()==b
    out=sha256(b).hexdigest()
    print(p.name,out)
    return out
stage=src(W.parents[2]/'stage6.ps1','98f250393d8749563dd863e7dbd1b935241dc9f53179236d65efeF183752d2d6'.lower())
stage=stage.replace('29Q_AUDIT06','29Q_AUDIT07').replace('29Q06','29Q07')
at=stage.index("      $stage='vacant'")
stage=stage[:at]+"""      $oldTag=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT06|control-supervise'))).Replace('-','').Substring(0,20)
      $prior=Join-Path $homeQ $oldTag
      Confirm-Public 'different' ($prior -ine $domainQ)
      Confirm-PrivateObject $prior $true
      $old=[NdpOChain]::Hold($prior,$true)
      $newHandles.Add($old)
      [void][NdpOChain]::Id($old,$true)
      $oldLock=Join-Path $prior 'exclusive'
      Confirm-PrivateObject $oldLock $false
      $oldHeld=[IO.File]::Open($oldLock,'Open','ReadWrite','None')
      $newHandles.Add($oldHeld)
      [void][NdpOChain]::Id($oldHeld.SafeFileHandle,$false)
"""+stage[at:]
at=stage.index("      Confirm-Public 'new-exclusive'")
stage=stage[:at]+"""      $stage='reuse'
      foreach($leaf in 'mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt'){
        $srcH=Join-Path $prior $leaf
        $dstH=Join-Path $domainQ $leaf
        Confirm-PrivateObject $srcH $false
        $sourceHandle=[NdpOChain]::Hold($srcH,$false)
        $newHandles.Add($sourceHandle)
        [void][NdpOChain]::Id($sourceHandle,$false)
        Write-ExclusiveBytes $dstH ([IO.File]::ReadAllBytes($srcH))
        Confirm-PrivateObject $dstH $false
        Confirm-Public 'unchanged' ((Get-FileHash -LiteralPath $srcH).Hash -ceq (Get-FileHash -LiteralPath $dstH).Hash)
      }
      Confirm-Chain
"""+stage[at:]
save(D/'stage07.ps1',stage)
a=src(C/'custody_r2.py','8e57d1b31350dfb9442310b60660d8dfab7fc8fa72e4a86d6c73f4d4ce9c1aa1')
a=a.replace('W=D.parent\n','W=D.parents[3]\n').replace('P12_ND_29Q06_E30C','P12_ND_29Q07_E30H').replace('29Q_AUDIT06','29Q_AUDIT07').replace('30c.stage','30h.stage')
a=a.replace("    return p,j,inv",'''    current='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce'
    p.pair(get(a/'ND_AUTHORITY_30H.md',current),get(a/'CLAIMS_ND_AUTHORITY_30H.txt','2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3'))
    p=types.ModuleType('bound07')
    file=W/'pack07.py'
    p.__file__=str(file)
    exec(compile(get(file,'08b70caa77fc50601d82e8a50f257fe9732dc0a55bf82f95ee5c26a8d333f2da'),str(file),'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    need(j.inventory()==inv and j.EPOCH==EPOCH and j.ATTEMPT=='P12_ND_29Q07','generation')
    j.bind07(a/'records/P12_ND_29Q07_30H_register.json','3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344',12873)
    q=j.registered30()
    need(q['admitted_ns']==1798603935413724500 and q['expires_ns']==1798705800000000000,'window')
    return p,j,inv''')
a=a.replace('sum(sizes)+(2+12)*UNIT,5','sum(sizes)+(2+12+57+112)*UNIT+475136,5+112')
a=a.replace('order=ORDER,', "order=HORDER,").replace("r['order']==ORDER","r['order']==HORDER").replace('UNIT=4096',"HORDER='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce'\nUNIT=4096")
a=a.replace("print(name,'additional_bytes',b-r,'additional_nodes',n-m)","print(name,'gross_bytes',b,'reflected_bytes',r,'gross_nodes',n,'reflected_nodes',m,'net',b-r,n-m)")
pin=save(D/'custody07.py',a)
s=src(C/'hold30_r2.ps1','4b645b344669076e9a18a18c467f4353b8d64d622ba22c90335d022893891e98')
s=s.replace('29Q_AUDIT06','29Q_AUDIT07').replace('29Q06','29Q07').replace('30c.stage','30h.stage')
s=s.replace(",'review_30h.stage'))","))").replace("@('keeper_30h.stage')","@('review_30h.stage','keeper_30h.stage')")
s=s.replace('custody_r2.py','custody07.py').replace('8e57d1b31350dfb9442310b60660d8dfab7fc8fa72e4a86d6c73f4d4ce9c1aa1',pin).replace("in 'keeper'","in 'independent','keeper'")
save(D/'hold07.ps1',s)
