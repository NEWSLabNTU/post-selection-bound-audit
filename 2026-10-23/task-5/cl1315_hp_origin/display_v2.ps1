# PC viewer only. Parse the complete JSON object instead of the lines.
$manifest = Get-Content -Raw -LiteralPath cl1312_hp_origin/files.json | ConvertFrom-Json
$manifest.PSObject.Properties | Where-Object {$_.Name -match 'join|dispatch|entry|workers|controller|parent_r2|runner|transport|interface|hp07_fd|receipt|ledger.py'} | ForEach-Object {$_.Name+' '+$_.Value}
