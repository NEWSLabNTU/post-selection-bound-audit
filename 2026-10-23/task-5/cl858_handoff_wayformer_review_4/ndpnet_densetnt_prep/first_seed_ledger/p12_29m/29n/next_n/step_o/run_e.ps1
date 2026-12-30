$ErrorActionPreference='Stop'
$d=$PSScriptRoot
$checks=@{
'PLAN_SCOPE.md'='07d8a093742b898b0623932a126425932323fc77b4ab9b22bf874c5300d9bb86'
'CHECKLIST.tsv'='ab0b8bcf227f906cdf14cded327aaa90ebf6e801ebbe4e5345ad20388c344cc0'
'check_e.py'='7ff0a9cc53672ecb2abc302745efe9feae26d156893fb69bc420623a08fb830b'
'keeper_n.py'='a6db6c096278135490d5f0cc44ba473e92680b0c5163aa355442c65d0d79b626'
'assemble.py'='3de7dee16c38a32422068051385da8714239ddebf6a670e097f3ade31feeb346'
}
function Confirm-Inputs {
 foreach($k in $checks.Keys){
   $v=(Get-FileHash -LiteralPath "$d\$k").Hash.ToLower()
   "$k observed=$v expected=$($checks[$k])"
   if($v -cne $checks[$k]){throw 'changed'}
 }
}
$out="$d\records\e\check.txt"
if(Test-Path $out){throw 'used'}
Confirm-Inputs
try{
 python -I -B -X utf8 "$d\check_e.py" *> $out
 $rc=$LASTEXITCODE
 "exit observed=$rc expected=0"
 Get-Content $out -Tail 3
 if($rc -ne 0 -or (Get-Content $out -Tail 1) -cne 'RESULT: PASS'){throw 'check'}
}finally{Confirm-Inputs}
'RESULT: PASS'
