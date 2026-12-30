# Exact directories only. Never list children. Stop on the first insecure or unknown boundary.
$ErrorActionPreference='Stop'
$log='D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log'
$evidence=Join-Path $PSScriptRoot 'records\parent.txt'
$outfile=[System.IO.File]::Open($evidence,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
$w=[System.IO.StreamWriter]::new($outfile,[Text.UTF8Encoding]::new($false))
$w.AutoFlush=$true
function Get-Role39([string]$who,[string]$current){
    if($who -ceq $current){return 'original_user'}
    switch($who) {
        'S-1-5-32-544' {return 'local_admins'}
        'S-1-5-18' {return 'system'}
        'S-1-5-11' {return 'authenticated_users'}
        'S-1-5-32-545' {return 'users'}
        'S-1-1-0' {return 'everyone'}
        'S-1-3-0' {return 'creator_owner'}
        'S-1-3-4' {return 'owner_rights'}
        default {return 'other_unconfirmed'}
    }
}
function Test-Parent39([int64]$bits){
    return [ordered]@{
        add_file=[bool]($bits -band 0x50000002L)
        add_directory=[bool]($bits -band 0x50000004L)
        delete_self=[bool]($bits -band 0x10010000L)
        delete_child=[bool]($bits -band 0x10000040L)
        write_dacl=[bool]($bits -band 0x10040000L)
        take_owner=[bool]($bits -band 0x10080000L)
        write_attributes=[bool]($bits -band 0x50000100L)
    }
}
try {
    $w.WriteLine('Read-only scope. Expected trusted ownership and no unrelated delete, replace, redirect or create rights. Any incompatible/uncertain boundary ends this branch.')
    $me=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
    $volume=[System.IO.DriveInfo]::new([System.IO.Path]::GetPathRoot($log))
    $w.WriteLine('volume type expected local fixed observed '+[string]$volume.DriveType+' format expected ACL capable observed '+[string]$volume.DriveFormat)
    $cur=[System.IO.DirectoryInfo]::new($log)
    $depth=0
    while ($null -ne $cur) {
        $attrs=$cur.Attributes
        if(($attrs -band [System.IO.FileAttributes]::ReparsePoint) -or !($attrs -band [System.IO.FileAttributes]::Directory)){
            $w.WriteLine("depth=$depth expected directory without redirection observed unsupported. HOLD")
            break
        }
        $acl=Get-Acl -LiteralPath $cur.FullName
        $sd=[System.Security.AccessControl.RawSecurityDescriptor]::new($acl.GetSecurityDescriptorBinaryForm(),0)
        $owner=Get-Role39 $sd.Owner.Value $me
        $w.WriteLine("depth=$depth expected trusted owner observed $owner redirect=False")
        if($null -eq $sd.DiscretionaryAcl -or $owner -notin @('original_user','system','local_admins')){
            $w.WriteLine('owner or DACL unconfirmed HOLD')
            break
        }
        $risk=$false
        $uncertain=$false
        $deny=$false
        foreach($ace in $sd.DiscretionaryAcl){
            if(([int]$ace.AceFlags -band 8) -ne 0){continue}
            if($ace.AceType -eq [System.Security.AccessControl.AceType]::AccessDenied){$deny=$true;continue}
            if($ace.AceType -ne [System.Security.AccessControl.AceType]::AccessAllowed){$uncertain=$true;continue}
            $who=Get-Role39 $ace.SecurityIdentifier.Value $me
            if ($who -in @('original_user','local_admins','system','owner_rights')){continue}
            $flags=Test-Parent39 ([int64]$ace.AccessMask)
            $w.WriteLine("depth=$depth role=$who expected all false observed "+(ConvertTo-Json -InputObject $flags -Compress))
            if($flags.Values -contains $true){$risk=$true}
        }
        $w.WriteLine("depth=$depth applicable deny=$deny unknown_ace=$uncertain unrelated_mutation_allow=$risk")
        if($risk -or $uncertain -or $deny){
            $w.WriteLine("HOLD depth=$depth. Stop before further ancestors. No actual token exercise.")
            break
        }
        $cur=$cur.Parent
        $depth+=1
    }
    if ($null -eq $cur){$w.WriteLine('No listed granting ACE found. Not an effective access guarantee.')}
} finally {
    $w.Dispose()
}
