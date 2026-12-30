"""28D own PC command scan only. No import, execution or reading of other task code."""
from pathlib import Path
from hashlib import sha256
base=Path(__file__).parent
def expect(name,seen,want):
    print(name,'observed=',seen,'expected=',want,flush=True)
    if seen!=want:raise SystemExit(1)
raw=(base/'records'/'operations.tsv').read_bytes()
expect('operations',sha256(raw).hexdigest(),'70c9b0007ca9c9f4cb027c6c50f2c55c3cd5cb13f8c4a5f55f463866721bd65f')
deny=set('''remove-item clear-content clear-item remove-itemproperty move-item rename-item copy-item
set-content set-item out-file overwrite remove delete rm rmdir del rd erase mv ren move copy cp
robocopy xcopy stop-process taskkill kill start-job start-process powershell pwsh set-executionpolicy
set-acl chmod icacls takeown invoke-expression iex invoke-command invoke-webrequest invoke-restmethod
curl wget rsync scp sftp ssh git push'''.split())
allow=set('''Get-Content Select-Object Get-FileHash ReadLines Select-String ForEach-Object Get-ChildItem
Test-Path Where-Object Read-DenseA04Segment Read-DenseA04Code GetType New-Item Write-A04Record
FileMode.CreateNew read_skill.ps1 Invoke-LocalW09 python -IB -X utf8 -B'''.split())
ids=[]
for line in raw.decode('utf-8').splitlines()[1:]:
    if line.startswith('#'):continue
    item,role,section,verbs,details=line.split('\t')
    ids.append(item)
    expect(item+'.hits',[v for v in verbs.split() if v.casefold().removesuffix('.exe') in deny],[])
    expect(item+'.uncovered',[v for v in verbs.split() if v not in allow],[])
expect('groups',ids,[str(n).zfill(2) for n in range(1,15)])
print('Normalized 28D visible command groups only. Host string helpers and closeout recorded manually. No nested program or system call coverage.')
