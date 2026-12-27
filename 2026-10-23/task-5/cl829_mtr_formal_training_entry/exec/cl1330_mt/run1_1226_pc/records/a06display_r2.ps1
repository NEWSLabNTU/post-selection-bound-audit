# Display-only PC helper. Original shell display after a06step0.py failed in chunk c90984.
# Reason: run26 added records/ although the supplied name already included it.
# Scope: same saved transcript only. No checks or criteria changed, no rerun of the checker.
# - Get-Content -LiteralPath records/records/a06step0.txt -Encoding UTF8
# + Get-Content -LiteralPath records/a06step0.txt -Encoding UTF8
$ErrorActionPreference = 'Stop'
Get-Content -LiteralPath records/a06step0.txt -Encoding UTF8 | ForEach-Object -Begin { $stream = [System.IO.StreamWriter]::new([System.IO.File]::Open((Join-Path $PSScriptRoot 'a06display_r2.txt'),[System.IO.FileMode]::CreateNew,[System.IO.FileAccess]::Write)) } -Process { $stream.WriteLine($_); $_ } -End { $stream.Dispose() }
