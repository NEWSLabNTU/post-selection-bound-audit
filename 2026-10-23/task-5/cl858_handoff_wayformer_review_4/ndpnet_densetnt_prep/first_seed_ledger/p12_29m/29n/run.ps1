param([string]$RunnerHash)
$ErrorActionPreference='Stop'
$expect=[ordered]@{
 'run.ps1'=$RunnerHash
 'PLAN.md'='d69dffd777149e09d61c73ee8e093f7281820d5676f3c01c3840fd87876a0206'
 'NOTES_N.md'='5fd2729c93468818302fa594df15d75d788fab91fd8aec737d086d9fb671b272'
 'admin_only.py'='630755234ff4eb20f3bd3de0a20e3b860296d94b30d827e41752abcf1c74cfae'
 'preflight_n.py'='7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b'
 'reference_n.py'='a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0'
 'reader_n.py'='79a546750d92ca081096cdb171e6a7f03903b8b6bc911ce9a7b7347ef6799cdc'
 'verify_n.py'='79b88ba489b4f70a037f10d79282b37b29cd083e8fd6d07a656f7e1ac9af3e6b'
}
function Confirm-NdpCheckFiles {
 foreach($k in $expect.Keys){
   $obs=(Get-FileHash -LiteralPath "$PSScriptRoot\$k").Hash.ToLowerInvariant()
   "$k observed=$obs expected=$($expect[$k])"
   if($obs -cne $expect[$k]){throw 'pin'}
 }
}
$out="$PSScriptRoot\records\first.txt"
if(Test-Path -LiteralPath $out){throw 'prior run'}
Confirm-NdpCheckFiles
try{
 python -I -B -X utf8 -u "$PSScriptRoot\verify_n.py" *> $out
 $rc=$LASTEXITCODE
 "exit observed=$rc expected=0"
 if($rc -ne 0){throw 'verify'}
}finally{Confirm-NdpCheckFiles}
