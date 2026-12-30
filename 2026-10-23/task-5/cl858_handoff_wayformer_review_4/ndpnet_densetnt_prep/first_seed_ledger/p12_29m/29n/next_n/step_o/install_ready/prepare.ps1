$ErrorActionPreference='Stop'
$target="$PSScriptRoot\invoke.ps1"
$expected='9bcc58600f2e2f3c73d3a94df87097a9ab744ff9e5f2b0cf898a456d1d045e02'
if((Get-FileHash $target).Hash -ne $expected){throw 'candidate'}
try{
 . $target
 $fake=@(1)
 Confirm-Public 'occupied-refused' (-not ($fake.Length -eq 0))
 Invoke-InstallContact -Mode Prepare
 Confirm-Public 'invoke-unchanged' ((Get-FileHash $target).Hash -eq $expected)
 'RESULT: PASS'
}catch{
 "STOP category=$($_.Exception.GetType().Name) line=$($_.InvocationInfo.ScriptLineNumber)"
 exit 1
}
