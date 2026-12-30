# Only the named, pre-existing PC log directory's own ACL. No child lookup or listing.
$ErrorActionPreference='Stop'
$log=Join-Path ([string]$PWD) 'cl131_post_seed2_tools\phase_b\ssh_log'
$node=Get-Item -LiteralPath $log -Force
$acl=Get-Acl -LiteralPath $log
$sid=[System.Security.Principal.SecurityIdentifier]
$me=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
function ConvertTo-TrustCategory([string]$who){
    if ($who -eq $me){return 'current_user'}
    switch ($who){
        'S-1-5-18' {return 'system'}
        'S-1-5-32-544' {return 'local_admins'}
        'S-1-3-0' {return 'creator_owner'}
        'S-1-3-4' {return 'owner_rights'}
        'S-1-5-11' {return 'authenticated_users'}
        'S-1-5-32-545' {return 'users'}
        'S-1-1-0' {return 'everyone'}
        default {return 'other_unconfirmed'}
    }
}
$rows=@(foreach($ace in $acl.GetAccessRules($true,$true,$sid)){
    $mask=[int64]$ace.FileSystemRights
    [ordered]@{
        who=(ConvertTo-TrustCategory $ace.IdentityReference.Value)
        effect=[string]$ace.AccessControlType
        inherited=[bool]$ace.IsInherited
        to_file=[bool]([int]$ace.InheritanceFlags -band 1)
        to_directory=[bool]([int]$ace.InheritanceFlags -band 2)
        no_propagate=[bool]([int]$ace.PropagationFlags -band 1)
        inherit_only=[bool]([int]$ace.PropagationFlags -band 2)
        read_data=[bool]($mask -band 0x90000001L)
        change_data=[bool]($mask -band 0x500D0146L)
    }
})
$observation=[ordered]@{
    named_directory=[bool]($node.PSIsContainer -and $node.FullName -eq $log)
    redirect=[bool]($node.Attributes -band [System.IO.FileAttributes]::ReparsePoint)
    current_process_same_thread=[bool]($env:CODEX_THREAD_ID -ceq '01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
    owner_category=(ConvertTo-TrustCategory $acl.GetOwner($sid).Value)
    protected_dacl=[bool]$acl.AreAccessRulesProtected
    rule_summary=$rows
}
ConvertTo-Json -InputObject $observation -Depth 5 -Compress
