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
$dir=Join-Path $PSScriptRoot 'private_print28g_01'
Confirm-Value 'cwd' (Get-Location).Path 'D:\Codex\2026-10-23\task-5'
Confirm-Value 'root' $dir (Join-Path (Get-Location).Path 'cl_mainline_coord_resume_20261226\takeover\private_print28g_01')
Confirm-Value 'unoccupied' (Test-Path -LiteralPath $dir) $false
$sha='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
$src=Join-Path (Get-Location).Path 'cl131_post_seed2_tools\phase_b\ssh_log.py'
$payload=[IO.File]::ReadAllBytes($src)
Confirm-Value 'original' ([Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($payload)).ToLower()) $sha
$sec=[Security.AccessControl.DirectorySecurity]::new()
$sec.SetAccessRuleProtection($true,$false)
$sec.SetOwner($sid)
$sec.AddAccessRule([Security.AccessControl.FileSystemAccessRule]::new($sid,'FullControl','ContainerInherit, ObjectInherit','None','Allow'))
[IO.FileSystemAclExtensions]::Create([IO.DirectoryInfo]::new($dir),$sec)
Confirm-Owner $dir 'root' $true
$dest=Join-Path $dir 'ssh_log.py'
$s=[IO.File]::Open($dest,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try {$s.Write($payload,0,$payload.Length);$s.Flush($true)} finally {$s.Dispose()}
Confirm-Owner $dest 'wrapper' $false
Confirm-Value 'copy' (Get-FileHash -LiteralPath $dest).Hash.ToLower() $sha
Confirm-Value 'only wrapper' ((Get-ChildItem -LiteralPath $dir -Force -Name) -join ',') 'ssh_log.py'
Confirm-Value 'posthash' (Get-FileHash -LiteralPath $PSCommandPath).Hash.ToLower() $Expected
Get-Date -Format o
