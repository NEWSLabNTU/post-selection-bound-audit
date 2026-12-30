[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('Assemble', 'Review')]
    [string]$Mode
)
$ErrorActionPreference = 'Stop'

# Acceptance: original and administrative binding mismatches refuse before a
# draft is written. Creation requires the original Windows principal and an
# owner-only DACL. Assemble creates the draft exclusively. Review is a separate
# invocation that verifies the pending bytes and emits no source values.
function Get-Sha([byte[]]$Bytes) {
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($Bytes)).ToLowerInvariant()
}
function Get-BoundText([string]$Path, [string]$Pin) {
    $bytes = [IO.File]::ReadAllBytes($Path)
    if ((Get-Sha $bytes) -cne $Pin) { throw 'binding' }
    [Text.Encoding]::UTF8.GetString($bytes)
}
function Assert-Private([string]$Path, [Security.Principal.SecurityIdentifier]$Sid) {
    $object = Get-Item -LiteralPath $Path -Force
    $acl = Get-Acl -LiteralPath $Path
    $rules = @($acl.GetAccessRules($true, $true, [Security.Principal.SecurityIdentifier]))
    if (($object.Attributes -band [IO.FileAttributes]::ReparsePoint) -or
        $acl.GetOwner([Security.Principal.SecurityIdentifier]).Value -cne $Sid.Value -or
        -not $acl.AreAccessRulesProtected -or $rules.Count -ne 1 -or
        $rules[0].IdentityReference.Value -cne $Sid.Value -or
        $rules[0].AccessControlType -ne [Security.AccessControl.AccessControlType]::Allow -or
        ($rules[0].FileSystemRights -band [Security.AccessControl.FileSystemRights]::FullControl) -ne
            [Security.AccessControl.FileSystemRights]::FullControl) { throw 'private-acl' }
}
function New-PrivateSecurity([bool]$Directory, [Security.Principal.SecurityIdentifier]$Sid) {
    if ($Directory) {
        $acl = [Security.AccessControl.DirectorySecurity]::new()
        $inherit = [Security.AccessControl.InheritanceFlags]::ContainerInherit -bor
            [Security.AccessControl.InheritanceFlags]::ObjectInherit
        $rule = [Security.AccessControl.FileSystemAccessRule]::new(
            $Sid, 'FullControl', $inherit, 'None', 'Allow')
    } else {
        $acl = [Security.AccessControl.FileSecurity]::new()
        $rule = [Security.AccessControl.FileSystemAccessRule]::new($Sid, 'FullControl', 'Allow')
    }
    $acl.SetOwner($Sid)
    $acl.SetAccessRuleProtection($true, $false)
    $acl.AddAccessRule($rule)
    return $acl
}

$phase = 'origin-identity'
try {
    if (-not $IsWindows) { throw 'desktop' }
    $root = (Get-Location).ProviderPath
    $sid = [Security.Principal.WindowsIdentity]::GetCurrent().User
    $presign = Join-Path $root 'cl436_womd_reader_implementation/s12/records/cl436_formal_presign'
    $terminal = Join-Path $presign 'FORMAL_TERMINAL_241.json'
    if ((Get-Acl -LiteralPath $terminal).GetOwner([Security.Principal.SecurityIdentifier]).Value -cne $sid.Value -or
        ((Get-Item -LiteralPath $terminal -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw 'origin-owner'
    }

    $phase = 'private-domain'
    $idBytes = [Text.Encoding]::UTF8.GetBytes("$($sid.Value)|$root|A24-AB-30G-01|30M")
    $private = Join-Path ([IO.Path]::GetTempPath()) ('cl436-review-' + (Get-Sha $idBytes).Substring(0, 24))
    $pending = Join-Path $private 'authority.pending.json'
    if ($Mode -eq 'Assemble') {
        if (Test-Path -LiteralPath $private) { throw 'private-occupied' }
        [IO.FileSystemAclExtensions]::Create([IO.DirectoryInfo]::new($private), (New-PrivateSecurity $true $sid))
    }
    Assert-Private $private $sid
    if ($Mode -eq 'Review') { Assert-Private $pending $sid }

    Push-Location -LiteralPath $private
    try {
        $phase = 'approved-records'
        $takeover = Join-Path $root 'cl_mainline_coord_resume_20261226/takeover'
        $null = Get-BoundText (Join-Path $takeover 'A24_W06_HOLDERS_30M.md') '41fce85103694b0020711ca0b890a231662d9ec0aa2c409927b6506c91bced57'
        $scope = Get-BoundText (Join-Path $takeover 'W06_A24_SCOPE_30K.md') 'de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286'
        if (-not $scope.Contains('原三包无其他整读禁令')) { throw 'scope' }
        $axisNote = Get-BoundText (Join-Path $takeover 'records/A24_12808_REF_30L.json') '2a982ed0bcf10eddcdafc48a69aea45337328f845d6494473a41a8aef2ec84ec'
        if (-not ($axisNote.Contains('AUX29L-ND01') -and $axisNote.Contains('#12808') -and
                   $axisNote.Contains('original-common-axis'))) { throw 'axis' }
        $report = Get-BoundText (Join-Path $presign 'REPORT_CL436_FORMAL_TERMINAL_241.md') '7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a'
        $receipt = Get-BoundText (Join-Path $presign 'CLAIMS_REPORT_CL436_FORMAL_TERMINAL_241.txt') '10b4fb3582312b14ad7b29fe7265ebd2056cb9bc72388817a7b86568fe3643ef'
        $claim = [regex]::Matches($report, '(?m)^C02 \| sha \| [^\r\n|]+/FORMAL_TERMINAL_241\.json \| ([0-9a-f]{64})\r?$')
        if ($claim.Count -ne 1 -or -not $receipt.TrimEnd().EndsWith('RESULT: PASS') -or
            -not $receipt.Contains('7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a')) {
            throw 'formal-receipt'
        }
        $preparer = Get-BoundText (Join-Path $PSScriptRoot 'prepare_ab_a24_origin.py') '92668382d1b70d628b131463dece85ed5990de1855fe5c75f680a53f08bb89d5'
        $run = [regex]::Matches($preparer, '(?m)^RUN = "([^"\r\n]+)"\r?$')
        if ($run.Count -ne 1) { throw 'original-run' }
        $originalRun = $run[0].Groups[1].Value

        $phase = 'private-status'
        $record = ConvertFrom-Json -AsHashtable -InputObject (Get-BoundText $terminal $claim[0].Groups[1].Value)
        $state = $record.run_state
        if ($record.terminal -isnot [bool] -or -not $record.terminal -or $record.reader_exit -ne 0 -or
            $state.path -cne "$originalRun/run/STATUS.json" -or $state.sha256 -cnotmatch '^[a-f0-9]{64}$') {
            throw 'original-status'
        }

        $phase = 'private-draft'
        $draft = ConvertFrom-Json -AsHashtable -InputObject (Get-BoundText (Join-Path $PSScriptRoot 'AUTHORITY_AB_A24_ORIGIN_PARTIAL.json') '281ca08a458b37c4d33f8c349ba1c3d927f06967aacaf4106d00ca6a1423629e')
        if ($draft.attempt -cne 'A24-AB-30G-01' -or $draft.release_ref -cne $draft.attempt -or
            $draft.purpose -cne 'CL436-A24-AutoBot') { throw 'draft-scope' }
        $status = $draft.control_roots.'original-status'
        $draw = $draft.control_roots.'original-draw-receipt'
        $axis = $draft.control_roots.'original-common-axis'
        if ($status.evidence_ref -cnotmatch '/FORMAL_TERMINAL_241\.json#/run_state/sha256$' -or
            $null -ne $status.sha256 -or -not $draw.evidence_ref -or
            $null -ne $draw.sha256 -or $null -ne $axis.sha256 -or $null -ne $axis.evidence_ref) {
            throw 'original-controls'
        }
        $status.sha256 = $state.sha256
        $axis.evidence_ref = 'AUX29L-ND01 #12808'
        foreach ($seed in @('20261006', '20261007', '20261008')) {
            $seedPhase = $record.phases[$seed]
            $member = $record.products["seed/$seed/SHA256SUMS.txt"]
            $score = $draft.scores[$seed]
            $forecast = $draft.forecasts[$seed]
            if ($seedPhase.state.state -cne 'complete' -or $seedPhase.exit.exit_code -ne 0 -or
                $member.sha256 -cnotmatch '^[a-f0-9]{64}$' -or
                $seedPhase.state.products_sha256 -cne $member.sha256 -or
                $score.writer_manifest_sha256 -cne $seedPhase.manifest_match.manifest.sha256 -or
                $score.same_original_writer -ne $true -or $score.no_truth_payload -ne $true -or
                $score.columns.Count -ne 6 -or $null -ne $score.physical_read_prohibited -or
                -not $score.evidence_ref -or -not $forecast.evidence_ref -or $forecast.label_free -ne $true) {
                throw 'original-seed-provenance'
            }
            $score.physical_read_prohibited = $false
        }
        $packet = [Text.UTF8Encoding]::new($false).GetBytes(($draft | ConvertTo-Json -Depth 15) + [char]10)

        if ($Mode -eq 'Assemble') {
            $phase = 'exclusive-pending-write'
            $file = [IO.FileSystemAclExtensions]::Create(
                [IO.FileInfo]::new($pending), [IO.FileMode]::CreateNew, [Security.AccessControl.FileSystemRights]::Write,
                [IO.FileShare]::None, 4096, [IO.FileOptions]::WriteThrough, (New-PrivateSecurity $false $sid))
            try { $file.Write($packet, 0, $packet.Length); $file.Flush($true) } finally { $file.Dispose() }
            Assert-Private $pending $sid
            [Console]::WriteLine('A24-AB-30G-01 PENDING-READY')
        } else {
            $phase = 'independent-pending-review'
            if ((Get-Sha ([IO.File]::ReadAllBytes($pending))) -cne (Get-Sha $packet)) { throw 'pending-mismatch' }
            [Console]::WriteLine('A24-AB-30G-01 PENDING-MATCH')
        }
    } finally {
        Pop-Location
    }
} catch {
    [Console]::WriteLine("A24-AB-30G-01 HELD $phase")
    exit 1
}
