Get-Content -LiteralPath "$jroot/joint_o.py" | Select-Object -Last 66
Select-String -LiteralPath "$xroot/PORT_JUNCTION.txt","$xroot/HANDOFF_CG_JUNCTION_O.md" -Pattern 'order2.py|source_batch.py|五|launch|deliver|Channels|^C.*child_o.py' | ForEach-Object {$_.Line}
Get-Content -LiteralPath "$landing/order2.py" | Select-Object -First 55
