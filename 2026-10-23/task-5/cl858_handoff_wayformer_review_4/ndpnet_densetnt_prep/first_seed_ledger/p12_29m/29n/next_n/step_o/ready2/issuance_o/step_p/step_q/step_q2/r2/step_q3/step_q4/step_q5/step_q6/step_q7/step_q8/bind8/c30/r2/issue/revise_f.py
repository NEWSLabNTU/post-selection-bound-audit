"""F2. Only citation evidence and retention of first refusal. No changes to command, entry, authority or tests."""
from pathlib import Path
from hashlib import sha256
import difflib
X=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def load(n,d):
    b=(X/n).read_bytes()
    assert h(b)==d
    return b.decode()
def swap(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
def save(old,new,a,b):
    delta=''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),old,new))
    for name,content in [(new+'.diff',delta),(new,b)]:
        with (X/name).open('xb') as f:f.write(content.encode())
        assert (X/name).read_bytes()==content.encode()
    print(new,h(b.encode()))
    return h(b.encode())
a=load('annex_f.py','91a5dae9faa0d9963c0d020d4dba0444b42e3c1141c8ed9e7db2b6e0b381be1d')
b=swap(a,"need(not any(v.exists() for v in (doc,receipt,exact,top/'draftF.pin')))\n        e.save(exact,cmd)","need(not any(v.exists() for v in (doc,receipt,top/'draftF.pin')))")
insert="""    # The original exact command copy must be reused. Verify a replay of the original page
    # before adding evidence to comments only. Keep every pre-existing access field intact.
    prior=get(top/'ACCESS_ISSUE.md.reject1')
    prior_ack=get(top/'CLAIMS_ACCESS_ISSUE.txt.reject1').decode('utf-8-sig').splitlines()
    need(prior_ack[1]=='draft sha256 after fill: '+h(prior) and prior_ack[-1]=='RESULT: REFUSE')
    old=prior.decode().splitlines()
    old[3]=re.sub(r'\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d','{{NOW}}',old[3])
    need(lines==old and h(('\\n'.join(old)+'\\n').encode())==get(top/'draftF.pin.reject1').decode().strip())
    witness=top/'role_binding.guard'
    raw=json.dumps(f['trust'],ensure_ascii=True,separators=(',',':')).encode('ascii')
    roles=list(j.role_rows30(f['trust'],f['observer']))
    need(len(roles)==5 and all('ndq3-'+h(raw)+'.' in line for line in roles))
    if phase=='draft':e.save(witness,raw)
    need(get(witness)==raw)
    claims.append('C37 | sha | '+rel(witness)+' | '+h(raw))
    claims.append('C38 | plan | ND30F.P1-P6')
    for n in (14,16,70,72,293,294):
        need(' # ' in lines[n-1])
        lines[n-1]+=' [C38]'
    for n,role in zip(range(247,252),roles):
        need(st.canonical(lines[n-1])==role)
        lines[n-1]+=' # Original channel identity [C37][C11]'
    ac=lines.index(mark+'access')+1
    cut=lines.index(mark,ac)
    need(list(map(st.canonical,lines[ac:cut]))==list(map(st.canonical,rows)))
    lines[cut:cut]=[m+' | pc | '+rel(witness) for m in ('WRITE','READ','CHECK')]
    lines[-1:-1]=claims[-2:]
"""
b=swap(b,'    need(p.cited_fields(lines,',insert+'    need(p.cited_fields(lines,')
b=swap(b,"claims observed 36 expected 36","claims observed 38 expected 38")
compile(b,'annex_f2.py','exec')
py=save('annex_f.py','annex_f2.py',a,b)
a=load('attach_f.ps1','00e1a0f317946a62f243b5bb157f04d629c42158f5699bbcdb354e5611df4966')
b=swap(swap(a,'annex_f.py','annex_f2.py'),'91a5dae9faa0d9963c0d020d4dba0444b42e3c1141c8ed9e7db2b6e0b381be1d',py)
archive="""     Test-NdFFile $copyQ
     $witQ=Join-Path $domainQ 'role_binding.guard'
     Confirm-Public 'new-evidence' (!(Test-Path -LiteralPath $witQ))
     $formerQ=@($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill")
     $snapQ=@{}
     function Get-OldFIdentity($fileF){
       Confirm-PrivateObject $fileF $false
       $infoF=Get-Item -LiteralPath $fileF -Force
       if(($infoF.Attributes -band [IO.FileAttributes]::ReparsePoint) -or $infoF.PSIsContainer -or $infoF.DirectoryName -cne $domainQ -or $infoF.FullName -cne $fileF){throw 'path'}
       $handleF=[NdpOChain]::Hold($fileF,$false)
       try{return ([NdpOChain]::Id($handleF,$false)+'|'+(Get-FileHash -LiteralPath $fileF).Hash+'|'+(Get-Acl -LiteralPath $fileF).Sddl)}
       finally{$handleF.Dispose()}
     }
     Confirm-Public 'absolute' ([IO.Path]::IsPathFullyQualified($domainQ) -and [IO.Path]::GetFullPath($domainQ) -ceq $domainQ)
     foreach($oldQ in $formerQ){
       Confirm-Public 'archive-free' (!(Test-Path -LiteralPath ($oldQ+'.reject1')))
       $snapQ[$oldQ]=@(Get-OldFIdentity $oldQ)[-1]
     }
     Confirm-Public 'first-refusal' ((Get-Content -LiteralPath $ackQ -Tail 1) -ceq 'RESULT: REFUSE' -and (Get-Content -LiteralPath $ackQ -Head 2)[1] -ceq ('draft sha256 after fill: '+(Get-FileHash -LiteralPath $docQ).Hash.ToLower()))
     Confirm-QSupport
     foreach($oldQ in $formerQ){
       $destQ=$oldQ+'.reject1'
       if((Test-Path -LiteralPath $destQ) -or @(Get-OldFIdentity $oldQ)[-1] -cne $snapQ[$oldQ]){throw 'changed'}
       Rename-Item -LiteralPath $oldQ -NewName ([IO.Path]::GetFileName($destQ)) -ErrorAction Stop
       Test-NdFFile $destQ
       Confirm-Public 'preserved' (@(Get-OldFIdentity $destQ)[-1] -ceq $snapQ[$oldQ])
     }
     foreach($file in $formerQ){"""
b=swap(b,'     foreach($file in @($docQ,$ackQ,$outQ,$pinQ,"$docQ.nowfill",$copyQ)){',archive)
b=swap(b,"Test-NdFPage 'draft'\n     Test-NdFFile $copyQ","Test-NdFPage 'draft'\n     Test-NdFFile $witQ")
b=swap(b,'bound=36','bound=37')
ps=save('attach_f.ps1','attach_f2.ps1',a,b)
a=load('receive_f.ps1','e607d94750825456a67e73146e1c1c03f271f5ac45e1a91050cca613b911f43b')
b=swap(swap(swap(swap(a,'attach_f.ps1','attach_f2.ps1'),'annex_f.py','annex_f2.py'),'91a5dae9faa0d9963c0d020d4dba0444b42e3c1141c8ed9e7db2b6e0b381be1d',py),'00e1a0f317946a62f243b5bb157f04d629c42158f5699bbcdb354e5611df4966',ps)
save('receive_f.ps1','receive_f2.ps1',a,b)
