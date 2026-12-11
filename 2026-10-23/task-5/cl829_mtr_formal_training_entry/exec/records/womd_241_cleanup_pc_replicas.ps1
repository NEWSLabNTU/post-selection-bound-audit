$ErrorActionPreference = 'Stop'
$execRoot = (Resolve-Path -LiteralPath '.\cl829_mtr_formal_training_entry\exec').ProviderPath
$archiveRoot = (Resolve-Path -LiteralPath "$execRoot\checkpoint_archive\womd_241\accept_20261202_01").ProviderPath
$recordsRoot = (Resolve-Path -LiteralPath "$execRoot\records").ProviderPath
if ($archiveRoot -ne "$execRoot\checkpoint_archive\womd_241\accept_20261202_01" -or $recordsRoot -ne "$execRoot\records") { throw 'Task cleanup paths changed' }
$proofFile = "$recordsRoot\womd_241_pc_archive_cleanup.json"
if (Test-Path -LiteralPath $proofFile) { throw 'Cleanup receipt already exists' }
$checkpoints = @(Get-ChildItem -LiteralPath $archiveRoot -File -Filter '*.ckpt')
if ($checkpoints.Count -ne 11) { throw "Expected 11 acknowledged WOMD snapshots, found $($checkpoints.Count)" }
$verified = [Collections.Generic.List[object]]::new()
$removals = [Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
$logicalBytes = 0L
$payloadBytes = 0L
foreach ($checkpoint in $checkpoints) {
    if ($checkpoint.Name -notmatch '^epoch=00[12]-b[a-f0-9]{16}\.ckpt$') { throw 'Unexpected checkpoint name' }
    if ($checkpoint.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Unexpected reparse point' }
    $receipt = Get-Content -Raw -LiteralPath "$($checkpoint.FullName).tensor_digests.json" | ConvertFrom-Json
    if ($receipt.per_tensor_equal -ne $true -or $receipt.archive_host -ne $env:COMPUTERNAME -or
        $receipt.archive_root -ne $archiveRoot -or $receipt.archive_checkpoint -ne $checkpoint.FullName) {
        throw "Replica identity mismatch for $($checkpoint.Name)"
    }
    if ($receipt.request_sha256 -notmatch '^[0-9a-f]{64}$' -or $receipt.checkpoint_sha256 -notmatch '^[0-9a-f]{64}$') { throw 'Missing receipt digest' }
    $record = (Resolve-Path -LiteralPath "$recordsRoot\pc_archive_one_$($receipt.request_sha256)").ProviderPath
    if ($record -ne "$recordsRoot\pc_archive_one_$($receipt.request_sha256)") { throw 'Transfer record leaves task directory' }
    $logicalBytes += $checkpoint.Length
    $verified.Add([PSCustomObject]@{name=$checkpoint.Name;size=$checkpoint.Length;checkpoint_sha256=$receipt.checkpoint_sha256;components_sha256=$receipt.components_sha256;request_sha256=$receipt.request_sha256})
    [void]$removals.Add($checkpoint.FullName)
    $rawFiles = @()
    Get-ChildItem -LiteralPath "$record\ssh_log" -Directory | Where-Object Name -match '^\d{4}_10\.4\.42\.241$' | ForEach-Object {
        $request = "$($_.FullName)\request.txt"
        if ((Test-Path -LiteralPath $request) -and (Select-String -Quiet -LiteralPath $request -SimpleMatch 'sys.stdout.buffer.write(block)')) {
            $rawFiles += Get-Item -LiteralPath "$($_.FullName)\stdout.txt"
        }
    }
    $reassembled = "$record\reassembled_checkpoint\stdout.txt"
    if (Test-Path -LiteralPath $reassembled -PathType Leaf) { $rawFiles += Get-Item -LiteralPath $reassembled }
    if (-not $rawFiles) { throw 'Binary transfer record missing' }
    $foundFull = $false
    foreach ($raw in $rawFiles) {
        if ($raw.Attributes -band [IO.FileAttributes]::ReparsePoint) { throw 'Unexpected reparse point' }
        $path = (Resolve-Path -LiteralPath $raw.FullName).ProviderPath
        if (-not $path.StartsWith("$record\",[StringComparison]::OrdinalIgnoreCase) -or $path -ne $raw.FullName) { throw 'Payload escapes transfer directory' }
        if ($raw.Length -eq $checkpoint.Length) {
            $foundFull = $true
            $expectedSha = $receipt.checkpoint_sha256
        } else {
            $expectedSha = (Get-Content -Raw -LiteralPath "$($raw.DirectoryName)\meta.json" | ConvertFrom-Json).stdout_sha256
        }
        if ($path -eq $reassembled) {
            $recorded = (Get-Content -Raw -LiteralPath "$record\reassembled_checkpoint\reassembly.json" | ConvertFrom-Json).checkpoint_sha256
        } else {
            $recorded = (Get-Content -Raw -LiteralPath "$($raw.DirectoryName)\meta.json" | ConvertFrom-Json).stdout_sha256
        }
        if ($recorded -ne $expectedSha) { throw "Transfer digest record differs for $path" }
        if ($removals.Add($path)) { $payloadBytes += $raw.Length }
    }
    if (-not $foundFull) { throw 'Full checkpoint transfer record missing' }
}
$freeBefore = (Get-PSDrive -Name D).Free
foreach ($path in $removals) {
    Remove-Item -LiteralPath $path
    if (Test-Path -LiteralPath $path) { throw "Payload remains at $path" }
}
$proof = [ordered]@{
    verification_basis='Completed per-tensor receipts and original transfer metadata; raw payloads were verified by the receivers before cleanup'
    archive_root=$archiveRoot
    removed_archive_checkpoints=$checkpoints.Count
    removed_checkpoint_payload_paths=$removals.Count
    logical_archive_bytes=$logicalBytes
    binary_transfer_bytes=$payloadBytes
    free_bytes_before=$freeBefore
    free_bytes_after=(Get-PSDrive -Name D).Free
    checkpoints=$verified
    removed_payload_paths=@($removals | Sort-Object)
    observed_at=(Get-Date -Format o)
}
$proof | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $proofFile -Encoding utf8
$proof | Select-Object removed_archive_checkpoints,removed_checkpoint_payload_paths,logical_archive_bytes,binary_transfer_bytes,free_bytes_before,free_bytes_after | ConvertTo-Json