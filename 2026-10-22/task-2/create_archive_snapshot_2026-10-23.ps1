$ErrorActionPreference = 'Stop'

$archiveRoot = 'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\archive_snapshot_2026-10-23'
$maxBytes = 10MB
$allowedExtensions = @('.md','.py','.json','.jsonl','.csv','.gz','.txt','.log','.patch','.sha256','.zip')
$selectedTask2Dirs = @(
  'headroom_rank_calibration_screen_2026-10-22',
  'audit_input_contract_candidate_2026-10-23',
  'audit_headroom_alignment_candidate_2026-10-23',
  'headroom_ordinal_synthetic_candidate_2026-10-22',
  'headroom_pigeonhole_candidate_2026-10-22',
  'review_snapshot'
)

$sources = New-Object System.Collections.Generic.List[object]
function Add-Candidate([string]$path, [string]$base, [string]$prefix) {
  $item = Get-Item -LiteralPath $path
  if ($item.Length -gt $maxBytes) { return }
  if ($allowedExtensions -notcontains $item.Extension.ToLowerInvariant()) { return }
  $relative = [IO.Path]::GetRelativePath($base, $item.FullName)
  $sources.Add([pscustomobject]@{ Source=$item.FullName; Relative=(Join-Path $prefix $relative) })
}

$stage = 'D:\Codex\2026-10-22\task\stage_peak_ledger_review_2026-10-22'
Get-ChildItem -LiteralPath $stage -File | ForEach-Object { Add-Candidate $_.FullName $stage 'stage_peak_ledger_review_2026-10-22' }

$headroom = 'D:\Codex\2026-10-22\task\headroom_design_alignment_2026-10-22'
Get-ChildItem -LiteralPath $headroom -Recurse -File | ForEach-Object { Add-Candidate $_.FullName $headroom 'headroom_design_alignment_2026-10-22' }

$task2 = 'D:\Codex\2026-10-22\task-2'
Get-ChildItem -LiteralPath $task2 -File | Where-Object { $_.Name -ne 'create_archive_snapshot_2026-10-23.ps1' } | ForEach-Object {
  Add-Candidate $_.FullName $task2 'task-2\root_files'
}
foreach ($name in $selectedTask2Dirs) {
  $dir = Join-Path $task2 $name
  if (Test-Path -LiteralPath $dir) {
    Get-ChildItem -LiteralPath $dir -Recurse -File | Where-Object { $_.FullName -notmatch '\\__pycache__\\' } | ForEach-Object {
      Add-Candidate $_.FullName $task2 'task-2'
    }
  }
}

if (Test-Path -LiteralPath $archiveRoot) {
  # Existing destination is supported only through same-hash skip/versioning below.
} else {
  New-Item -ItemType Directory -Path $archiveRoot | Out-Null
}

$sha = [Security.Cryptography.SHA256]::Create()
function Bytes-Hash([byte[]]$bytes) {
  return ([BitConverter]::ToString($sha.ComputeHash($bytes))).Replace('-','').ToLowerInvariant()
}
function File-Hash([string]$path) {
  return (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
}

$records = New-Object System.Collections.Generic.List[object]
foreach ($candidate in ($sources | Sort-Object Relative,Source -Unique)) {
  $source = $candidate.Source
  $hashBefore = File-Hash $source
  $bytes = [IO.File]::ReadAllBytes($source)
  $capturedHash = Bytes-Hash $bytes
  $hashAfterRead = File-Hash $source
  if ($hashBefore -ne $capturedHash -or $hashBefore -ne $hashAfterRead) {
    $records.Add([pscustomobject]@{source=$source;target=$null;size=$bytes.Length;sha256=$hashBefore;status='deferred';reason='source_changed_while_snapshotting'})
    continue
  }
  $target = Join-Path $archiveRoot $candidate.Relative
  $targetDir = Split-Path -Parent $target
  New-Item -ItemType Directory -Path $targetDir -Force | Out-Null
  $status = 'copy'
  if (Test-Path -LiteralPath $target) {
    if ((File-Hash $target) -eq $hashBefore) {
      $status = 'identical'
    } else {
      $stem = [IO.Path]::GetFileNameWithoutExtension($target)
      $ext = [IO.Path]::GetExtension($target)
      $target = Join-Path $targetDir ($stem + '.source-' + $hashBefore.Substring(0,12) + $ext)
      if (Test-Path -LiteralPath $target) {
        if ((File-Hash $target) -eq $hashBefore) { $status = 'identical' }
        else { throw "Version target collision with different content: $target" }
      }
    }
  }
  if ($status -eq 'copy') {
    [IO.File]::WriteAllBytes($target, $bytes)
  }
  $sourceFinal = File-Hash $source
  $targetFinal = File-Hash $target
  if ($sourceFinal -ne $hashBefore -or $targetFinal -ne $hashBefore) {
    $records.Add([pscustomobject]@{source=$source;target=$target;size=$bytes.Length;sha256=$hashBefore;status='deferred';reason='post_copy_hash_changed_or_mismatch'})
  } else {
    $records.Add([pscustomobject]@{source=$source;target=$target;size=$bytes.Length;sha256=$hashBefore;status=$status;reason=$null})
  }
}

$manifest = [ordered]@{
  snapshot='archive_snapshot_2026-10-23'
  scope='bounded local small-artifact snapshot; not server/model/cache backup'
  created_utc=[DateTime]::UtcNow.ToString('o')
  run_history=@('initial pass copied 149 stable files but stopped before controls because of a local manifest serialization type error','recovery pass re-hashed those 149 targets as identical and generated controls')
  source_roots=@($stage,$headroom,$task2)
  excluded=@(
    'stage source subdirectories _test_tmp, _integration_tmp, _rev3_regression_tmp, __pycache__',
    'task-2 rev3_final, rev4, rev4_final2, .library-upload-helper*, __pycache__',
    'native_h5_baseline_2026-10-23 already persisted separately',
    'files over 10 MiB, model data, caches, large binaries and secrets',
    'future outputs created after this snapshot'
  )
  google_docs=[ordered]@{status='URLs_NOT_PRESENT_IN_SCOPED_LOCAL_SOURCES';action='index note only; no download performed'}
  records=@($records | ForEach-Object { $_ })
}
$manifestPath = Join-Path $archiveRoot 'ARCHIVE_MANIFEST.json'
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $manifestPath -Encoding utf8

$ok = @($records | Where-Object {$_.status -in @('copy','identical')})
$deferred = @($records | Where-Object {$_.status -eq 'deferred'})
$copied = @($records | Where-Object {$_.status -eq 'copy'})
$identical = @($records | Where-Object {$_.status -eq 'identical'})
$totalBytes = ($ok | Measure-Object size -Sum).Sum
$index = @"
# Archive snapshot 2026-10-23

Status: bounded local small-artifact snapshot. This is a verified copy, not deletion of originals and not a backup of all server data.

- Archive root: `$archiveRoot`
- Copied: $($copied.Count) files
- Already identical: $($identical.Count) files
- Deferred because source stability/hash could not be proven: $($deferred.Count) files
- Verified artifact bytes: $totalBytes
- Run recovery note: the initial pass copied 149 stable files but stopped before writing controls due to a local manifest serialization type error; this recovery pass re-hashed all 149 as identical and generated the control files. No source was changed.
- Source roots: the three explicitly authorized local roots recorded in `ARCHIVE_MANIFEST.json`
- Exclusions: test/integration temp trees, revision snapshot duplicates, upload helpers, pycache, native H5 baseline already persisted separately, files over 10 MiB, model/cache/large binary/secret material, and future outputs.
- Google Docs: no existing URLs or last-updated chapter metadata were present in the scoped local source files; no Docs resource was downloaded. The main thread may append known URLs without downloading document bodies.

Every included source was hashed before capture and again after capture; every target was re-hashed. A changed source is marked `deferred` rather than represented as a stable snapshot. Existing same-hash targets are skipped; a same-name/different-hash target is preserved under a source-hash versioned name. No source was moved, overwritten, or deleted.
"@
$indexPath = Join-Path $archiveRoot 'ARCHIVE_INDEX.md'
$index | Set-Content -LiteralPath $indexPath -Encoding utf8

$shaLines = $ok | Sort-Object target | ForEach-Object {
  $relative = [IO.Path]::GetRelativePath($archiveRoot, $_.target).Replace('\','/')
  "$($_.sha256)  $relative"
}
$shaPath = Join-Path $archiveRoot 'ARCHIVED_FILES_SHA256.txt'
$shaLines | Set-Content -LiteralPath $shaPath -Encoding utf8

$controlPath = Join-Path $archiveRoot 'ARCHIVE_CONTROL_SHA256.txt'
@($indexPath,$manifestPath,$shaPath) | ForEach-Object {
  "$(File-Hash $_)  $([IO.Path]::GetFileName($_))"
} | Set-Content -LiteralPath $controlPath -Encoding utf8

[pscustomobject]@{
  archive_root=$archiveRoot
  copied=$copied.Count
  identical=$identical.Count
  deferred=$deferred.Count
  verified_bytes=$totalBytes
  index_sha256=(File-Hash $indexPath)
  manifest_sha256=(File-Hash $manifestPath)
  files_sha256_list_sha256=(File-Hash $shaPath)
  control_sha256=(File-Hash $controlPath)
} | ConvertTo-Json -Depth 4
