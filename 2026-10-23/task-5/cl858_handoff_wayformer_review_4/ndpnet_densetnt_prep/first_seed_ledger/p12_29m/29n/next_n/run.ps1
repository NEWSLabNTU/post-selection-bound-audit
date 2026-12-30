$ErrorActionPreference='Stop'
$list=@{
'PLAN_SCOPE.md'='4c014fa8992176d89cdc730ed767e085f2f7fe94af1dceabfafe2e7cb1f103ef'
'engine.py'='dc3759e46cf301b7911aee379f04781e815710eaf932ea0ab01b337fd17a6810'
'start_n.py'='f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0'
'demand.py'='36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421'
'owner_bridge.py'='737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a'
'run_budget.py'='77098e407ea46ec1783fa5a4a1031fce0495dc97bb017f9cf33d8a4e32d8454b'
'sources_budget.py'='e9c93f4fdf0d758fd3f0bf6c8251022ad08b0b34cd6b549e304028456cbf2edd'
'verify_budget.py'='1412154f1224d7ee4ce34b886ff01acd44e2899dcecbc024d9e998319f9b54a6'
'PLAN_BUDGET.md'='540e2141f0a9e9544fffc06fe159a5b2290b0b7064c62a530a433b8a0525b81d'}
function Confirm-NdpSet {foreach($name in $list.Keys){$value=(Get-FileHash "$o\$name").Hash.ToLower();"$name observed=$value expected=$($list[$name])";if($value -ne $list[$name]){throw $name}}}
Confirm-NdpSet
foreach($test in 'sources_budget','verify_budget'){
 $dest="$o\records\$test.txt"
 if(Test-Path $dest){throw 'prior'}
 try{
 python -IB -X utf8 "$o\$test.py" *> $dest
 $rc=$LASTEXITCODE
 "$test exit observed=$rc expected=0"
 }finally{Confirm-NdpSet}
 if($rc -ne 0 -or (Get-Content $dest -Tail 1) -cne 'RESULT: PASS'){throw 'first'}
}
