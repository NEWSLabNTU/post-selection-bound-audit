$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$ctx=[Console]::In.ReadToEnd() | ConvertFrom-Json
$root=[string]$ctx.dir
$work=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\work'))
$folder=Get-Item -LiteralPath $root -Force
if (-not $folder.PSIsContainer -or $folder.FullName -cne $root -or $folder.Parent.FullName -cne $work -or $folder.Name -cnotmatch '^store_[a-f0-9]{20}_support$' -or ($folder.Attributes -band [IO.FileAttributes]::ReparsePoint)) {throw 'scope'}
$old=@('DT_CONTROL_ACCESS_Q5.md','CLAIMS_DT_CONTROL_ACCESS_Q5.txt')
$kept=@('REJECT_P10_Q5.md','CLAIMS_REJECT_P10_Q5.txt')
$items=@()
function Get-CurrentFileBound([string] $literal) {
    $file=Get-Item -LiteralPath $literal -Force
    if ($file.FullName -cne $literal -or $file.DirectoryName -cne $root -or $file.PSIsContainer -or ($file.Attributes -band [IO.FileAttributes]::ReparsePoint)) {throw 'object'}
    $acl=Get-Acl -LiteralPath $literal
    if ($acl.GetOwner([System.Security.Principal.SecurityIdentifier]).Value -cne $ctx.owner) {throw 'custody'}
    $sddl=$acl.GetSecurityDescriptorSddlForm([System.Security.AccessControl.AccessControlSections]::Access -bor [System.Security.AccessControl.AccessControlSections]::Owner -bor [System.Security.AccessControl.AccessControlSections]::Group)
    return [pscustomobject]@{acl=$sddl;sha=(Get-FileHash -Algorithm SHA256 -LiteralPath $literal).Hash.ToLowerInvariant()}
}
for($i=0;$i -lt 2;$i++){
    $src=Join-Path $root $old[$i]
    $dst=Join-Path $root $kept[$i]
    if ((Test-Path -LiteralPath $dst) -or [IO.Path]::GetDirectoryName([IO.Path]::GetFullPath($dst)) -cne $root) {throw 'destination'}
    $before=Get-CurrentFileBound $src
    if ($before.sha -cne $ctx.pins[$i]) {throw 'before'}
    $items+=$before
}
for($i=0;$i -lt 2;$i++){
    $src=Join-Path $root $old[$i]
    $dst=Join-Path $root $kept[$i]
    $same=Get-CurrentFileBound $src
    if ($same.sha -cne $items[$i].sha -or $same.acl -cne $items[$i].acl -or (Test-Path -LiteralPath $dst)) {throw 'changed'}
    Rename-Item -LiteralPath $src -NewName $kept[$i] -ErrorAction Stop
    $after=Get-CurrentFileBound $dst
    if ((Test-Path -LiteralPath $src) -or $after.sha -cne $items[$i].sha -or $after.acl -cne $items[$i].acl) {throw 'after'}
    [pscustomobject]@{ordinal=$i;before=$items[$i];after=$after} | ConvertTo-Json -Depth 3 -Compress
}