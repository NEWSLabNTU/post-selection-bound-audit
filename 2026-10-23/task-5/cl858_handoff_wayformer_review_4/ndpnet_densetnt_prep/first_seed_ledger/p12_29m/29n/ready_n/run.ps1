$ErrorActionPreference='Stop'
$files=@{'PLAN.md'='a44a8f8ca8f2240f4cd6422d3ef6393551f4b486d5d25febf8d96aaa5154e15a';'origin_local.py'='2a23adad5b898346babe5303dde4e4f423ad6a5e4b50529ca92be970b5241387'}
function Confirm-Source {foreach($k in $files.Keys){$h=(Get-FileHash "$o\$k").Hash.ToLower();"$k observed=$h expected=$($files[$k])";if($h -ne $files[$k]){throw $k}}}
Confirm-Source
if(Test-Path "$o\records\first.txt"){throw 'prior'}
python -IB -X utf8 "$o\origin_local.py" *> "$o\records\first.txt"
$rc=$LASTEXITCODE
"exit observed=$rc expected=0"
Confirm-Source
if($rc -ne 0){throw 'verify'}
