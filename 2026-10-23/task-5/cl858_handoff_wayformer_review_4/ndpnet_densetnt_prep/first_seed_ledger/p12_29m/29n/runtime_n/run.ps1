$ErrorActionPreference='Stop'
$files=@{'PLAN.md'='5625a784d852b370b802df68ea50ba1a1a56e42035b5870afaa09ea72f64305f';'verify.py'='96cfd0f38406fd592c4f7565858e9b39626bc4b74e2fbdb7358f9f4e4e5f33b3';'runtime_n.py'='b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664'}
function Confirm-Source {foreach($k in $files.Keys){$h=(Get-FileHash "$o\$k").Hash.ToLower();"$k observed=$h expected=$($files[$k])";if($h -ne $files[$k]){throw $k}}}
Confirm-Source
if(Test-Path "$o\records\first.txt"){throw 'prior'}
python -IB -X utf8 "$o\verify.py" *> "$o\records\first.txt"
$rc=$LASTEXITCODE
"exit observed=$rc expected=0"
Confirm-Source
if($rc -ne 0){throw 'verify'}
