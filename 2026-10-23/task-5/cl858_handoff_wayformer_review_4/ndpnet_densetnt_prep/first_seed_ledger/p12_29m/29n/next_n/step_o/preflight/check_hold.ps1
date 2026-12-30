$ErrorActionPreference='Stop'
$pin='86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'
$f="$PSScriptRoot\hold.ps1"
if((Get-FileHash $f).Hash -ne $pin){throw 'hold'}
try{
 . $f
 Invoke-HeldAudit $null
 Confirm-Public 'hold-unchanged' ((Get-FileHash $f).Hash -eq $pin)
 'RESULT: PASS'
}catch{
 "STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
 exit 1
}
