$ErrorActionPreference='Stop'
$s10Root=$PSScriptRoot
$scriptPath=Join-Path $s10Root 'run_s10.ps1'
$tokens=$null
$parseErrors=$null
$ast=[System.Management.Automation.Language.Parser]::ParseFile($scriptPath,[ref]$tokens,[ref]$parseErrors)
if ($parseErrors.Count -ne 0) { throw ($parseErrors | Out-String) }
$observed='unexpected acceptance'
try { & $scriptPath -DispatchSha ('0'*64) } catch { $observed=$_.Exception.Message }
if ($observed -ne 'User forwarding is required; preparation is not approval.') { throw $observed }
if ((Test-Path -LiteralPath (Join-Path $s10Root 'execution_records')) -or (Test-Path -LiteralPath (Join-Path $s10Root 'AUTHORIZATION_S10_ACTIVE.json'))) { throw 'Unexpected activation artifact' }
$result=[ordered]@{passed=$true;parse_errors=$parseErrors.Count;without_user_forwarding=$observed;active_file_created=$false;script_sha256=(Get-FileHash -LiteralPath $scriptPath -Algorithm SHA256).Hash.ToLower()}
$out=Join-Path $s10Root 'WRAPPER_CHECKS.json'
if(Test-Path -LiteralPath $out){throw 'Check output occupied'}
[IO.File]::WriteAllText($out,($result | ConvertTo-Json),[Text.UTF8Encoding]::new($false))
$result | ConvertTo-Json -Compress
