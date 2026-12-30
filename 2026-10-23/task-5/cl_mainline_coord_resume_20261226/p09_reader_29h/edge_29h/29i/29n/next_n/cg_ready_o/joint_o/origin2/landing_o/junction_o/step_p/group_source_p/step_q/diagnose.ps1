Get-Content -LiteralPath "$PSScriptRoot/records/browse_first.ps1"
Select-String -LiteralPath "$PSScriptRoot/../../files_p1/records/ledger_files.txt" -Pattern 'custody2.py|junction_o.py|transfer_o.py' | ForEach-Object {$_.Line}
