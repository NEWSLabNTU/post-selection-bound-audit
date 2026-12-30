# Call 8 looked for code directly below cl286_noise_controls_execution.
# The printed names show stageB/code. Only the relative folder in command 2 changes.
# Full diff of the command body
# - "$pg/cl286_noise_controls_execution/code"
# + "$pg/cl286_noise_controls_execution/stageB/code"
$pg=Split-Path -Parent $i21;Get-ChildItem -LiteralPath "$pg/cl286_noise_controls_execution" -Name; Get-ChildItem -LiteralPath "$pg/cl286_noise_controls_execution/stageB/code" -Filter '*.py' -Name;Read-DocLines $i7; Read-DocLines $i16 26 31;Read-DocLines $i14 23 29;Read-DocLines $i15 10 19;Read-DocLines $i18 49 55; Get-ChildItem -LiteralPath "$wo/aux_parent_direct28" -Filter 'HANDOFF*.md' -Name
