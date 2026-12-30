$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$actor=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
foreach($k in @('MAINLINE_BOARD_6_20261228_r7_3.md','CLAIMS_MAINLINE_BOARD_6_20261228_r7_3.txt','records\changes_r73.diff','records\qa_r73.txt','records\gate_r73.txt')){
 $a=Get-Acl -LiteralPath (Join-Path $root $k)
 $permitted=@($a.GetAccessRules($true,$true,[System.Security.Principal.SecurityIdentifier])|Where-Object {$_.AccessControlType -eq [System.Security.AccessControl.AccessControlType]::Allow}|ForEach-Object {$_.IdentityReference.Value}|Sort-Object -Unique)
 $ok=($permitted.Count -eq 1 -and $permitted[0] -eq $actor)
 Write-Output "$k only-current-account observed $ok expected True"
 if(-not $ok){throw 'scope mismatch'}
}
Write-Output "RESULT: PASS"