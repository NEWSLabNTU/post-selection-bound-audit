$view = Get-Content -Raw -Encoding utf8 -LiteralPath (Join-Path $PSScriptRoot 'display_first.json') | ConvertFrom-Json
$view.exit
$view.cmd.Split([char]10)[6]
$tok = $null
$err = $null
$raw = [System.Management.Automation.Language.Parser]::ParseInput($view.cmd,[ref]$tok,[ref]$err)
$raw.FindAll({param($a) ($a -is [System.Management.Automation.Language.CommandAst]) -and ($a.Extent.StartLineNumber -eq 7) -and ($a.GetCommandName() -eq 'Select-String')},$true) | ForEach-Object { $_.CommandElements | ForEach-Object { $_.Extent.Text } }
$view.output.Split([char]10) | Where-Object { $_ -like '*cannot be bound*' } | Select-Object -First 1
