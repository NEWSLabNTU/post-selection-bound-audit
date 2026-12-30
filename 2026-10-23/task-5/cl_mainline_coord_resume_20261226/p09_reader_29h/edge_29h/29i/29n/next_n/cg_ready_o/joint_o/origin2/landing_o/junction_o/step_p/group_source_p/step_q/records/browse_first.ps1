Get-Content -LiteralPath "$xroot/junction_o.py"
Get-Content -LiteralPath "$landing/custody2.py"
Get-Content -LiteralPath "$y/transfer_o.py" | Select-String -Pattern '^class|^def|def deliver|sender|receiver|channel|consume|\.close'
