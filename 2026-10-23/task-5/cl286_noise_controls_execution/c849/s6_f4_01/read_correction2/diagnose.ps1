Get-Content -LiteralPath (Join-Path $PSScriptRoot "original.ps1")
Write-Output "The argument supplied to rg was -ErrorAction followed by SilentlyContinue."
