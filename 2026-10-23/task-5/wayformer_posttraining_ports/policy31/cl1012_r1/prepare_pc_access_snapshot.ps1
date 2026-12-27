param(
[Parameter(Mandatory=$true)][string]$ExpectedSha256,
[Parameter(Mandatory=$true)][string]$Destination
)
# Use only under a separately approved deployment. This prepares a PC transfer artifact;
# it never edits the original log and does not connect or launch.
$source='D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md'
if ([IO.File]::Exists($Destination)) { throw 'Refuse existing snapshot path' }
$bytes=[IO.File]::ReadAllBytes($source)
$sha=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($bytes)).Replace('-','').ToLowerInvariant()
if ($sha -ne $ExpectedSha256) { throw 'PC access log digest differs from the approved snapshot' }
$stream=[IO.File]::Open($Destination,[IO.FileMode]::CreateNew)
try {$stream.Write($bytes,0,$bytes.Length)} finally {$stream.Dispose()}
$actual=(Get-FileHash -LiteralPath $Destination).Hash.ToLowerInvariant()
if ($actual -ne $sha) { throw 'PC transfer-copy digest differs' }
Write-Output "$actual $($bytes.Length) $Destination"
