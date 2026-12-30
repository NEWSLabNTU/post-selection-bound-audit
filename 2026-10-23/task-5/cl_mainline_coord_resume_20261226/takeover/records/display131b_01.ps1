$ErrorActionPreference='Stop'
Get-Content -LiteralPath 'cl131_post_seed2_tools/SHA256SUMS_CL131_B.txt' -Encoding utf8|Select-Object -First 15|ForEach-Object {$_.Substring(66)}
