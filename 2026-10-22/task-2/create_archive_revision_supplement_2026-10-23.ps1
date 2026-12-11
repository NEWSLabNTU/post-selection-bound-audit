$ErrorActionPreference = 'Stop'
$archiveRoot = 'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\archive_snapshot_2026-10-23'
$supplementRoot = Join-Path $archiveRoot 'SUPPLEMENT_REVISION_HISTORY_2026-10-23'
$roots = @(
  'D:\Codex\2026-10-22\task-2\rev3_final',
  'D:\Codex\2026-10-22\task-2\rev4',
  'D:\Codex\2026-10-22\task-2\rev4_final2'
)
$maxBytes = 10MB
$allowed = @('.md','.py','.json','.jsonl','.csv','.gz','.txt','.log','.patch','.sha256','.zip')
New-Item -ItemType Directory -Path $supplementRoot -Force | Out-Null

function File-Hash([string]$path) { (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant() }
$sha = [Security.Cryptography.SHA256]::Create()
function Bytes-Hash([byte[]]$bytes) { ([BitConverter]::ToString($sha.ComputeHash($bytes))).Replace('-','').ToLowerInvariant() }

$records = @()
foreach ($root in $roots) {
  $version = Split-Path -Leaf $root
  $files = Get-ChildItem -LiteralPath $root -Recurse -File | Where-Object {
    $_.Length -le $maxBytes -and
    $allowed -contains $_.Extension.ToLowerInvariant() -and
    $_.FullName -notmatch '\\(_test_tmp|_integration_tmp|_rev3_regression_tmp|__pycache__)\\'
  }
  foreach ($file in $files) {
    $before = File-Hash $file.FullName
    $bytes = [IO.File]::ReadAllBytes($file.FullName)
    $captured = Bytes-Hash $bytes
    $afterRead = File-Hash $file.FullName
    $relative = [IO.Path]::GetRelativePath($root, $file.FullName)
    $target = Join-Path (Join-Path $supplementRoot $version) $relative
    if ($before -ne $captured -or $before -ne $afterRead) {
      $records += [pscustomobject]@{source=$file.FullName;target=$null;size=$file.Length;sha256=$before;status='deferred';reason='source_changed_while_snapshotting'}
      continue
    }
    New-Item -ItemType Directory -Path (Split-Path -Parent $target) -Force | Out-Null
    if (Test-Path -LiteralPath $target) {
      if ((File-Hash $target) -eq $before) { $status='identical' }
      else { throw "Existing supplement target has different content: $target" }
    } else {
      [IO.File]::WriteAllBytes($target,$bytes)
      $status='copy'
    }
    $sourceFinal = File-Hash $file.FullName
    $targetFinal = File-Hash $target
    if ($sourceFinal -ne $before -or $targetFinal -ne $before) {
      $records += [pscustomobject]@{source=$file.FullName;target=$target;size=$file.Length;sha256=$before;status='deferred';reason='post_copy_hash_changed_or_mismatch'}
    } else {
      $records += [pscustomobject]@{source=$file.FullName;target=$target;size=$file.Length;sha256=$before;status=$status;reason=$null}
    }
  }
}

$ok = @($records | Where-Object {$_.status -in @('copy','identical')})
$deferred = @($records | Where-Object {$_.status -eq 'deferred'})
$manifest = [ordered]@{
  snapshot='revision_history_supplement_2026-10-23'
  created_utc=[DateTime]::UtcNow.ToString('o')
  purpose='preserve distinct rev3/rev4/rev4_final2 source, report and test history; duplicates are retained under version-specific paths'
  source_roots=$roots
  exclusions=@('temporary test and integration trees','__pycache__','files over 10 MiB','model data, caches, binaries and secrets')
  authoritative_logs=[ordered]@{
    research=[ordered]@{url='https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit';last_verified_updates=@('§39 stop/coverage','§38 second-round mode results');verification='API write and fresh-read verified per controlling thread'}
    data=[ordered]@{url='https://docs.google.com/document/d/1jdg-eRN-tp7-cEwqMXCtAbfDXeORJulXuwrO9g5VHjA/edit';last_verified_updates=@('2026-10-23 stop acceptance','V3/V4 records');verification='API write and fresh-read verified per controlling thread'}
    action='links indexed only; no Google Docs body downloaded or modified'
  }
  records=@($records | ForEach-Object {$_})
}
$manifestPath = Join-Path $archiveRoot 'ARCHIVE_SUPPLEMENT_MANIFEST.json'
$manifest | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $manifestPath -Encoding utf8

$sumBytes = ($ok | Measure-Object size -Sum).Sum
$index = @"
# Archive snapshot index V2 — revision-history supplement

This file supplements, and does not overwrite, `ARCHIVE_INDEX.md` and its original control hashes.

- Revision supplement: `$supplementRoot`
- Stable revision files: $($ok.Count)
- Deferred changing files: $($deferred.Count)
- Verified revision bytes: $sumBytes
- Preserved roots: rev3_final, rev4, rev4_final2.
- Version policy: files are kept below their revision-specific paths even when byte-identical, because the historical bundle membership is evidence. Temporary test/integration trees and pycache remain excluded.

## Authoritative logs (links only; no download or edit)

- Research log: https://docs.google.com/document/d/13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk/edit — latest verified additions in this round: §39 stop/coverage and §38 second-round mode results.
- Data log: https://docs.google.com/document/d/1jdg-eRN-tp7-cEwqMXCtAbfDXeORJulXuwrO9g5VHjA/edit — latest verified additions: 2026-10-23 stop acceptance and V3/V4 records.
- The controlling thread reports both were written through the API and fresh-read verified. This supplement only indexes those facts.

This remains a bounded local artifact snapshot, not a backup of server datasets, model weights, caches, or future outputs.
"@
$indexPath = Join-Path $archiveRoot 'ARCHIVE_INDEX_V2.md'
$index | Set-Content -LiteralPath $indexPath -Encoding utf8

$shaPath = Join-Path $archiveRoot 'ARCHIVE_SUPPLEMENT_SHA256.txt'
$ok | Sort-Object target | ForEach-Object {
  $rel=[IO.Path]::GetRelativePath($archiveRoot,$_.target).Replace('\','/')
  "$($_.sha256)  $rel"
} | Set-Content -LiteralPath $shaPath -Encoding utf8

$controlPath = Join-Path $archiveRoot 'ARCHIVE_SUPPLEMENT_CONTROL_SHA256.txt'
@($indexPath,$manifestPath,$shaPath) | ForEach-Object {
  "$(File-Hash $_)  $([IO.Path]::GetFileName($_))"
} | Set-Content -LiteralPath $controlPath -Encoding utf8

[pscustomobject]@{
  supplement_root=$supplementRoot
  stable_files=$ok.Count
  copied=@($records|Where-Object status -eq 'copy').Count
  identical=@($records|Where-Object status -eq 'identical').Count
  deferred=$deferred.Count
  verified_bytes=$sumBytes
  index_v2_sha256=(File-Hash $indexPath)
  supplement_manifest_sha256=(File-Hash $manifestPath)
  supplement_list_sha256=(File-Hash $shaPath)
  supplement_control_sha256=(File-Hash $controlPath)
} | ConvertTo-Json -Depth 4
