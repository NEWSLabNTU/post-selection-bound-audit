$pins=@{'observe09j.sh'='7336f62073c6ed6a639244cb01cdf2f1b035271f95b049f4c140f8314558c13e';'read09j.ps1'='af6ad9e02639b4a78d1464469a272f0ac9575e7a6a7dfddee5d33c159263c35c';'prep_admin09j.ps1'='1458e78e4f6395874ba27104621799bfb0dccd2eff7de778b0508557d510f1fa';'admin_page09j.py'='226d10bcf3d85f24b167426e7f3455c28a3b0dc24abc6939058c9044ab7f94a6'};foreach($k in $pins.Keys){$p9=Join-Path $f9 $k;if((Get-FileHash $p9).Hash -ne $pins[$k]){throw 'pin'};if($k.EndsWith('.ps1')){$null=[scriptblock]::Create([IO.File]::ReadAllText($p9))}}
$mw=Get-QSource $runJ 7189;$testfile="$fr9\test_admin09j_r2.txt";if(Test-Path $testfile){throw 'existing'}
@'
import sys,runpy,pathlib,hashlib
from pathlib import Path
d=Path(sys.argv[1]).resolve()
check=runpy.run_path(sys.argv[2],run_name='check_wrapper_rules')
q=d.parents[1]
s=(q/'observe07.sh').read_bytes()
assert hashlib.sha256(s).hexdigest()=='4d644d05f1d3d6bff3747695813a138dfd2ebd4ce895da07fbd11e4142edd3ae'
raw=(d/'observe09j.sh').read_bytes()
assert raw==s.replace(b'29Q07',b'29Q09') and raw.count(b'__BOUND_CHANNEL_SHA__')==1
assert '10.4.42.241' in check['HOSTS']
for t in '0','f':
 b=raw.replace(b'__BOUND_CHANNEL_SHA__',t.encode()*64)
 compile(b'\n'.join(b.splitlines()[4:-1]),'obs','exec')
 assert not check['DENY'].search(b.decode()) and not check['RM'].search(b.decode())
compile((d/'admin_page09j.py').read_bytes(),'page','exec')
assert (d.parents[18]/'preflight/hold.ps1').resolve()==Path(sys.argv[3]).resolve()
assert d.parents[5].parents[19]==Path.cwd()
print('same observer except attempt; template substitution [0-9a-f]{64} cannot introduce denied word; original host, guard, syntax, roots PASS')
'@ | python -IB -X utf8 - $f9 $mw $hold *> $testfile
$ec=$LASTEXITCODE;Get-Content $testfile -Tail 4;if($ec){throw 'check'};foreach($k in $pins.Keys){if((Get-FileHash (Join-Path $f9 $k)).Hash -ne $pins[$k]){throw 'post'}};Get-Date -Format o