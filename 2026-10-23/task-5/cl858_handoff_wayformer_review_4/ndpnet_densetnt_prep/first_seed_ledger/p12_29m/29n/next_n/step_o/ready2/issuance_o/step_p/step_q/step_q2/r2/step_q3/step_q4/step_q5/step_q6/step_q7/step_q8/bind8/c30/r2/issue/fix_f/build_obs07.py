from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
def source(n,p):
    b=(D/n).read_bytes()
    assert sha256(b).hexdigest()==p
    return b.decode()
def save(n,s):
    with (D/n).open('xb') as f:f.write(s.encode())
    print(n,sha256((D/n).read_bytes()).hexdigest())
h='4d644d05f1d3d6bff3747695813a138dfd2ebd4ce895da07fbd11e4142edd3ae'
obs=source('observe07.sh',h)
assert obs.count('__BOUND_CHANNEL_SHA__')==1
compile('\n'.join(obs.splitlines()[4:-1]),'observe07','exec')
s=source('read06.ps1','0724c038a76bafb56d9e733aaa93924f23bf526a47b7d007a6d332ad2b373d5b').replace('29Q06','29Q07').replace('AUDIT06','AUDIT07').replace('ND06_ADMIN','ND07_ADMIN').replace('observe06.sh','observe07.sh').replace('12f339302fecac9e6d6861a56a5a4ea473cac462272cf4e08e344157ee88e448',h).replace('247ef05414fefbb0f25561c23b3d67b287a7712feb6c2a79d18de5471dce039f','fcaa3fc340d36114ae967cecf4217eccd2f36def397b3a7fda63a6ecb9cc5df1')
s=s.replace('     if($Issue){',r"""     function Hold-Read07($leaf){
       $p=Join-Path $domainQ $leaf
       Confirm-PrivateObject $p $false
       $item=[NdpOChain]::Hold($p,$false)
       $hs.Add($item)
       [void][NdpOChain]::Id($item,$false)
     }
     foreach($leaf in 'role_binding.guard','ACCESS_ISSUE.md','CLAIMS_ACCESS_ISSUE.txt','observe07.bound.sh','ACCESS_ADMIN07.md','CLAIMS_ACCESS_ADMIN07.txt'){Hold-Read07 $leaf}
     foreach($name in 'ACCESS_ISSUE','ACCESS_ADMIN07'){
       $md=Join-Path $domainQ ($name+'.md')
       $ack=[io.file]::ReadAllLines((Join-Path $domainQ ('CLAIMS_'+$name+'.txt')))
       Confirm-Public 'page' ($ack[1] -ceq ('draft sha256 after fill: '+(Get-FileHash $md).Hash.ToLower()) -and $ack[-1] -ceq 'RESULT: PASS')
     }
     $tokenF=(Get-FileHash (Join-Path $domainQ 'role_binding.guard')).Hash.ToLower()
     $oldPage=[io.file]::ReadAllLines((Join-Path $domainQ 'ACCESS_ISSUE.md'))
     Confirm-Public 'witness' (@($oldPage|Where-Object {$_.StartsWith('C37 | sha | ') -and $_.EndsWith(' | '+$tokenF)}).Count -eq 1)
     $exactF=Join-Path $domainQ 'observe07.bound.sh'
     $bodyF=[io.file]::ReadAllText($srcF).Replace('__BOUND_CHANNEL_SHA__',$tokenF)
     $actualF=(Get-FileHash $exactF).Hash.ToLower()
     $pageF=[io.file]::ReadAllLines((Join-Path $domainQ 'ACCESS_ADMIN07.md'))
     Confirm-Public 'exact' ([io.file]::ReadAllText($exactF) -ceq $bodyF -and [io.file]::ReadAllBytes($exactF).Length -eq $bodyF.Length -and @($pageF|Where-Object {$_.StartsWith('C3 | exec | ') -and $_.EndsWith(' | '+$actualF)}).Count -eq 1)
     if($Issue){""")
s=s.replace('2|$OrderSha|$ReceiptSha|$expectedF','2|$OrderSha|$ReceiptSha|$expectedF|$actualF').replace('--script $srcF','--script $exactF').replace('$mF.request_sha256 -ceq $expectedF','$mF.request_sha256 -ceq $actualF').replace('[IO.File]::ReadAllText($srcF).Replace([string][char]10','$bodyF.Replace([string][char]10')
i=s.index('       $wantedF=')
k=s.index('     }\n     Confirm-QSupport',i)
s=s[:i]+"""       $wantedF='foreground','journal','reserved','began','limits','hold','end','scope','probe','before','popen','spawn','ready','bound','child_end','exit','after','accepted','complete','stopped'
       if($obsF.Count -ne 22){throw 'unexpected'}
       foreach($keyF in $wantedF){if($obsF[$keyF] -isnot [bool]){throw 'type'}}
       if($obsF.phase -isnot [string] -or $obsF.phase -cnotin 'none','before','bound','read','last','after'){throw 'phase'}
       if($obsF.first -isnot [string] -or $obsF.first -cnotin 'none','deny_probe','deny_popen','deny_ready','deny_end','deny_imports','deny_wrap','deny_account','deny_role','deny_terminal','deny_unlisted','deny_forbidden','deny_other','channel','transition','terminal','physical','deny','undrained','hold','protocol-failed','rejected','close-failed','aborted-close','channel-failed','transition-failed','other'){throw 'category'}
       "02 start=$($mF.start) end=$($mF.end) rc=0"
       foreach($keyF in ($wantedF+@('phase','first'))){"$keyF=$($obsF[$keyF])"}
"""+s[k:]
save('read07.ps1',s)
