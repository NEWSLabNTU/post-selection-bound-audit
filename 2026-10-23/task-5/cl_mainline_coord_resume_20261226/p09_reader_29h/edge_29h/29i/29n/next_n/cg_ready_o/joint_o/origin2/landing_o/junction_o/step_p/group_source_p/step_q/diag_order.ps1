Get-Content -LiteralPath "$PSScriptRoot/records/view_order_first.ps1"
Select-String -LiteralPath "$PSScriptRoot/../../../PORT_JUNCTION.txt" -Pattern 'order2.py' | ForEach-Object {$_.Line}
