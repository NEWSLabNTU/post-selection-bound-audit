param([Parameter(Mandatory=$true)][string]$Expected)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
function Confirm-Value([string]$label,$actual,$want) {
    Write-Output "$label observed=$actual expected=$want"
    if ($actual -cne $want) { throw "Mismatch $label" }
}
$me=[Security.Principal.WindowsIdentity]::GetCurrent()
$sid=$me.User
function Confirm-Owner([string]$path,[string]$name,[bool]$direct) {
    $acl=Get-Acl -LiteralPath $path
    Confirm-Value "$name owner" ($acl.GetOwner([Security.Principal.SecurityIdentifier]).Equals($sid)) $true
    $aces=$acl.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
    Confirm-Value "$name rules" $aces.Count 1
    Confirm-Value "$name current" $aces[0].IdentityReference.Equals($sid) $true
    Confirm-Value "$name allow" ($aces[0].AccessControlType.ToString()) 'Allow'
    Confirm-Value "$name full" ($aces[0].FileSystemRights.ToString()) 'FullControl'
    if($direct){
        Confirm-Value "$name protected" $acl.AreAccessRulesProtected $true
        Confirm-Value "$name flags" ([int]$aces[0].InheritanceFlags) 3
    }
    Confirm-Value "$name regular" (([IO.File]::GetAttributes($path) -band [IO.FileAttributes]::ReparsePoint) -eq 0) $true
}
Confirm-Value 'prehash' (Get-FileHash -LiteralPath $PSCommandPath).Hash.ToLower() $Expected
Confirm-Value 'account' $me.Name 'LAPTOP-THSXW\12254'
$box=Join-Path $PSScriptRoot 'private_print28g_01'
Confirm-Owner $box 'box' $true
$delivery=Join-Path $box 'delivery'
Confirm-Owner $delivery 'delivery' $false
$names=@('missing_first.json','overall.json','additional.json')
Confirm-Value 'delivery contents' ((Get-ChildItem -Name -LiteralPath $delivery -Force | Sort-Object) -join ',') (($names | Sort-Object) -join ',')
foreach ($name in $names) {
    $path=Join-Path $delivery $name
    Confirm-Owner $path $name $false
    Confirm-Value "$name file" (Test-Path -LiteralPath $path -PathType Leaf) $true
}
Confirm-Value 'posthash' (Get-FileHash -LiteralPath $PSCommandPath).Hash.ToLower() $Expected
Get-Date -Format o
