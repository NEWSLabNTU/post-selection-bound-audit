$ErrorActionPreference='Stop'
$parent=Join-Path (Get-Location) 'cl_mainline_private_20261226'
$dir=Join-Path $parent 'acl_cross_read_20261226'
$leaf=Join-Path $dir 'note.txt'
function Confirm-AllowedEntry([string]$path) {
  $sid=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
  $rules=(Get-Acl -LiteralPath $path).GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
  $result=$rules.Count -eq 1 -and $rules[0].IdentityReference.Value -eq $sid -and $rules[0].AccessControlType -eq 'Allow'
  Write-Output "$path only current account observed $result expected True"
  if(-not $result){throw 'ACL not as expected'}
}
Confirm-AllowedEntry $parent
if(Test-Path -LiteralPath $dir){throw 'existing probe'}
[void](New-Item -Path $dir -ItemType Directory)
Confirm-AllowedEntry $dir
$val='note-'+[Guid]::NewGuid().ToString('N')
[IO.File]::WriteAllText($leaf,$val,[Text.Encoding]::ASCII)
Confirm-AllowedEntry $leaf
Write-Output "sample private marker $val"
Write-Output ((Get-FileHash -LiteralPath $leaf -Algorithm SHA256).Hash.ToLowerInvariant())
