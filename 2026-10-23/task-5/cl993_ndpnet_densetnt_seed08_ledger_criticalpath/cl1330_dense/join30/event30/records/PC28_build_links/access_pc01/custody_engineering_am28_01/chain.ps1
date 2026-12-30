$ErrorActionPreference='Stop'
$me=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
$id=[Security.Principal.SecurityIdentifier]
$original=(Get-Item -LiteralPath $PSScriptRoot).Parent.Parent
$up=@()
$p=$original
while($null -ne $p){
    $up=@($p.FullName)+$up
    $p=$p.Parent
}
$items=$up+@((Join-Path $original.FullName 'records'),(Split-Path -LiteralPath $PSScriptRoot),$PSScriptRoot,(Join-Path $PSScriptRoot 'records'))
$seen=0
foreach($path in $items){
    $item=Get-Item -LiteralPath $path -Force
    $acl=Get-Acl -LiteralPath $path
    $seen++
    $role=if($seen -lt $up.Count){"ancestor"+$seen}else{"boundary"+($seen-$up.Count)}
    $plain=$item.PSIsContainer -and -not [bool]($item.Attributes -band [IO.FileAttributes]::ReparsePoint)
    $mine=$acl.GetOwner($id).Value -eq $me
    $entries=$acl.GetAccessRules($true,$true,$id)
    $other=0
    $add=$false
    $modify=$false
    $delete=$false
    $deletechildren=$false
    $inherited=$false
    $read=$false
    $deny=0
    $allowself=$false
    foreach($entry in $entries){
        $who=$entry.IdentityReference.Value
        $bits=[long]$entry.FileSystemRights
        $active=-not [bool]($entry.PropagationFlags -band [Security.AccessControl.PropagationFlags]::InheritOnly)
        if($entry.AccessControlType -ne 'Allow'){$deny++;continue}
        if($who -eq $me){$allowself=$allowself -or (($entry.InheritanceFlags -band 3) -eq 3 -and ($bits -band 0x1f01ff) -eq 0x1f01ff);continue}
        $other++
        if($who -in @('S-1-5-18','S-1-5-32-544','S-1-3-0')){continue}
        if($entry.InheritanceFlags -ne 0){$inherited=$true}
        if(!$active){continue}
        $read=$read -or [bool]($bits -band 1)
        $add=$add -or [bool]($bits -band 6)
        $modify=$modify -or [bool]($bits -band 0xc0110)
        $delete=$delete -or [bool]($bits -band 0x10000)
        $deletechildren=$deletechildren -or [bool]($bits -band 64)
    }
    Write-Output "ADMIN $role plain=$plain owner=$mine others=$other adminExempt_ordinaryAdd=$add read=$read modify=$modify del=$delete delSub=$deletechildren inherit=$inherited deny=$deny inheritableFullForOwner=$allowself"
}
Write-Output "ADMIN boundary0 is the original custody root. No directory was listed. Upstream metadata is diagnostic, not a grant. Compare retention and replacement separately."
