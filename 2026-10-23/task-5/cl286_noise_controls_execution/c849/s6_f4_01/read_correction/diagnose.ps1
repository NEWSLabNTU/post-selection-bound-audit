$original=Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot "original.ps1")
Write-Output $original
Write-Output "Template paths: p14_common.py, p14_roles.py, p14_runtime.py, p14_writer.py, p14_prepare_remote.py, p14_entry.py"
