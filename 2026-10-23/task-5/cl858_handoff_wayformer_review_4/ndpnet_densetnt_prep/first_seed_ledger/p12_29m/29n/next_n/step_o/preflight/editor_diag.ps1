$first=Get-Content -Raw "$PSScriptRoot\records\editor.json" |ConvertFrom-Json
$errors0=$null;$tokens0=$null
[void][Management.Automation.Language.Parser]::ParseInput($first.command,[ref]$tokens0,[ref]$errors0)
$errors0|ForEach-Object {"$($_.ErrorId) line=$($_.Extent.StartLineNumber)"}
"editor exit=$($first.exit) raw=[$($first.output)] target present=$(Test-Path -LiteralPath "$PSScriptRoot\audit_local.ps1")"
