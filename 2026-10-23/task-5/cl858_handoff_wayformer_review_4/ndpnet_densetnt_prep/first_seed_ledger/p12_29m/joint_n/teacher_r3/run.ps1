$ErrorActionPreference='Stop'
$files=@{'PLAN_R3.md'='1b57e75cfee4e9abbb4b361817ea6d03dfbdc7d108b1653589df4fb5f8b1f552';'check_r3.py'='52eb20cfc7d351ac7147912e627c8f3ae39e7c045fca8d945765ea65cedcd287';'single_r3.py'='cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9'}
function Confirm-Source {foreach($k in $files.Keys){$h=(Get-FileHash "$o\$k").Hash.ToLower();"$k observed=$h expected=$($files[$k])";if($h -ne $files[$k]){throw $k}}}
Confirm-Source
if(Test-Path "$o\records\first.txt"){throw 'prior'}
python -IB -X utf8 "$o\check_r3.py" *> "$o\records\first.txt"
$rc=$LASTEXITCODE
"exit observed=$rc expected=0"
Confirm-Source
if($rc -ne 0){throw 'verify'}
