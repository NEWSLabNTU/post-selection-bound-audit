# W09 second local prerequisite. Never invokes a service or alters a security descriptor.
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
function Test-DenseW09UnusedName([string] $item) {
    try {
        [void][IO.File]::GetAttributes($item)
        return $false
    } catch [System.IO.FileNotFoundException] {
        return $true
    } catch [System.IO.DirectoryNotFoundException] {
        return $true
    }
}
function Get-DenseW09Mask([object] $accessList, [string] $group) {
    [int64]$mask=0
    foreach($rule in $accessList) {
        if (($rule.PropagationFlags -band [Security.AccessControl.PropagationFlags]::InheritOnly) -ne 0) { continue }
        if ($rule.IdentityReference.Value -ne $group) { continue }
        if ($rule.AccessControlType -eq [Security.AccessControl.AccessControlType]::Allow) {
            $mask=$mask -bor [int64]$rule.FileSystemRights
        }
    }
    return $mask
}
function Get-DenseW09Disposition {
    $time=[TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTimeOffset]::UtcNow,'Taipei Standard Time')
    "Taipei "+$time.ToString("yyyy-MM-dd HH:mm:ss zzz")
    $parent=[IO.Path]::Combine([IO.Directory]::GetParent($PSScriptRoot).FullName,'n0_entry')
    $records=[IO.Path]::Combine($parent,'records')
    $id='DENSE118_W09_29B_01'
    $only=[IO.Path]::Combine($records,$id)
    $leaf=$id+'.txt'
    foreach ($dir in @($parent,$records)) {
        $attrs=[IO.File]::GetAttributes($dir)
        if (($attrs -band [IO.FileAttributes]::ReparsePoint) -or -not ($attrs -band [IO.FileAttributes]::Directory)) {
            'fixed parents observed=ambiguous expected=plain'
            'HOLD_IDENTITY'
            return
        }
    }
    'fixed parents observed=plain expected=plain'
    $unusedOld=Test-DenseW09UnusedName ([IO.Path]::Combine($records,$leaf))
    "old unused observed=$unusedOld expected=True"
    if (-not $unusedOld) { 'HOLD_OCCUPIED'; return }
    $notCreated=Test-DenseW09UnusedName $only
    if (-not $notCreated) {
        $attrs=[IO.File]::GetAttributes($only)
        if (($attrs -band [IO.FileAttributes]::ReparsePoint) -or -not ($attrs -band [IO.FileAttributes]::Directory)) { 'HOLD_IDENTITY'; return }
        $unusedNew=Test-DenseW09UnusedName ([IO.Path]::Combine($only,$leaf))
    } else { $unusedNew=$true }
    "new unused observed=$unusedNew expected=True"
    if (-not $unusedNew) { 'HOLD_OCCUPIED'; return }
    $p=(Get-Acl -LiteralPath $parent).GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
    $d=(Get-Acl -LiteralPath $records).GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
    $identity=[Security.Principal.WindowsIdentity]::GetCurrent()
    $owner=$identity.User.Value
    $clear=$true
    $common=$false
    $deny=$false
    $trusted=@($owner,'S-1-5-18','S-1-5-32-544')
    foreach ($rule in @($p)+@($d)) {
        if ($rule.PropagationFlags -band [Security.AccessControl.PropagationFlags]::InheritOnly) { continue }
        if ($rule.AccessControlType -eq [Security.AccessControl.AccessControlType]::Deny) { $deny=$true;continue }
        $group=$rule.IdentityReference.Value
        if ($group -in $trusted) {continue}
        $above=Get-DenseW09Mask $p $group
        $below=Get-DenseW09Mask $d $group
        $canRemove=($below -band 0x10000) -or ($above -band 0x40)
        $canReplace=($above -band 4) -and $canRemove
        if ($canReplace) {
            $clear=$false
            if ($group -in @('S-1-5-11','S-1-1-0','S-1-5-32-545')) { $common=$true }
        }
    }
    "parent replacement protection observed=$clear expected=True"
    if (-not $clear) {
        if ($common -and -not $deny) {'HOLD_PARENT_REPLACEMENT'} else {'HOLD_PARENT_UNPROVED'}
        return
    }
    'ADDITIONAL_PARENT_AND_SENTINEL_VERIFICATION_STILL_NEEDED'
}
try { Get-DenseW09Disposition } catch { 'HOLD_AMBIGUITY'; exit 2 }
