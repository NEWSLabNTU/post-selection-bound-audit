$ErrorActionPreference='Stop'
$scriptBefore=(Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash.ToLowerInvariant()
$reportPath=Join-Path (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent) 'REPORT_CL286_AMENDMENT_04_REVISION_07.md'
$reportHash=(Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$scriptAfter=(Get-FileHash -LiteralPath $PSCommandPath -Algorithm SHA256).Hash.ToLowerInvariant()
$record=[ordered]@{at=(Get-Date -Format o);report=$reportPath;sha256=$reportHash;script=$PSCommandPath;script_sha_before=$scriptBefore;script_sha_after=$scriptAfter;same_script=($scriptBefore -eq $scriptAfter)} | ConvertTo-Json
$recordPath=Join-Path $PSScriptRoot 'records\STOP_REPORT_HASH.json'
$stream=[System.IO.File]::Open($recordPath,[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)
try { $bytes=[System.Text.UTF8Encoding]::new($false).GetBytes($record+[Environment]::NewLine); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
$record
