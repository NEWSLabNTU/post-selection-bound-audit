$d="cl286_noise_controls_execution/c827_go/p14_small_payload_cl562"
foreach($f in "p14_common.py","p14_roles.py","p14_runtime.py","p14_writer.py","p14_prepare_remote.py","p14_entry.py"){ Write-Output "==== $f"; Get-Content -Encoding utf8 -LiteralPath (Join-Path $d $f) -ErrorAction Stop }
