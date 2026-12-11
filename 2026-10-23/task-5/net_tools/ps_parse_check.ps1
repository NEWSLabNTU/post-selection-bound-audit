# Parse each given PowerShell file (no execution); print its SHA-256 and PARSE_OK or the parse errors.
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Paths)
$bad = 0
foreach ($p in $Paths) {
    $tokens = $null; $errors = $null
    [System.Management.Automation.Language.Parser]::ParseFile((Resolve-Path $p).Path, [ref]$tokens, [ref]$errors) | Out-Null
    $sha = (Get-FileHash -Algorithm SHA256 $p).Hash.ToLower()
    if ($errors.Count -eq 0) { Write-Output ('PARSE_OK ' + $sha + ' ' + $p) } else { $bad++; $errors | ForEach-Object { Write-Output ('PARSE_FAIL ' + $p + ' ' + $_.Extent.StartLineNumber + ' ' + $_.Message) } }
}
exit $bad
