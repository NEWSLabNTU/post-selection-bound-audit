$ErrorActionPreference='Stop'
$tokens=$null
$errors=$null
[void][System.Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'dispatch3.ps1'),[ref]$tokens,[ref]$errors)
Write-Output "dispatch syntax observed=$($errors.Count) expected=0"
if($errors.Count){throw 'syntax'}
'RESULT: PASS'
