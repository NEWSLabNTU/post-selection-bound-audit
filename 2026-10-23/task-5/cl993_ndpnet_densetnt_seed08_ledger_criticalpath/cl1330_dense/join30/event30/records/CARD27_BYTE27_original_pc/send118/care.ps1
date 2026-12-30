$ErrorActionPreference='Stop'
$records=Join-Path $PSScriptRoot 'records'
$userSid=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$reqRoot=Split-Path -Parent $PSScriptRoot
$log=[System.IO.StreamWriter]::new([System.IO.File]::Open((Join-Path $records 'care.txt'),[System.IO.FileMode]::CreateNew),[System.Text.UTF8Encoding]::new($false))
$log.AutoFlush=$true
try{
foreach ($path in $reqRoot,$PSScriptRoot,$records,(Join-Path $reqRoot 'CARD27_fixed_02.sh')){
 $obj=Get-Item -LiteralPath $path
 $a=Get-Acl -LiteralPath $path
 $rules=@($a.GetAccessRules($true,$true,[System.Security.Principal.SecurityIdentifier]))
 $own=($a.GetOwner([System.Security.Principal.SecurityIdentifier]).Value -eq $userSid)
 $ok=($own -and $rules.Count -gt 0 -and @($rules|Where-Object {$_.IdentityReference.Value -ne $userSid}).Count -eq 0 -and ($obj.Attributes -band [System.IO.FileAttributes]::ReparsePoint) -eq 0)
 if ($obj.PSIsContainer){ $ok=$ok -and @($rules|Where-Object {($_.InheritanceFlags -band [System.Security.AccessControl.InheritanceFlags]::ObjectInherit) -ne 0 -and $_.AccessControlType -eq [System.Security.AccessControl.AccessControlType]::Allow}).Count -gt 0}
 $log.WriteLine("exclusive existing owner and no reparse expected True observed $ok $path")
 if (-not $ok){throw 'custody'}
}
$prior=Join-Path $PWD.Path 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/records'
$priorAcl=Get-Acl -LiteralPath $prior
$log.WriteLine("default area has other principals (background, not a destination): "+(@($priorAcl.GetAccessRules($true,$true,[System.Security.Principal.SecurityIdentifier])|Where-Object {$_.IdentityReference.Value -ne $userSid}).Count -gt 0))
$log.WriteLine('Original wrapper, fresh absolute record argument under the original custodian. Existing directories and permissions unchanged.')
$log.WriteLine('PASS')
}finally{$log.Dispose()}