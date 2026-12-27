# No GUI or station calls. Observe launch conditions on this machine, no other sessions.
$ErrorActionPreference='Stop'
"PS=$($PSVersionTable.PSVersion)"
"Console visible to managed runtime observed $([Environment]::UserInteractive) required for future Once True"
"Profile matches launch identity observed $([Environment]::UserName -ceq '12254') required for future Once True"
foreach($leaf in @('request.sh','records/received_r2.json','records/attempt_r2.txt')){
    "PC occupancy $leaf observed $(Test-Path -LiteralPath (Join-Path $PSScriptRoot $leaf)) required before future Once False"
}
$exe='C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
"Python available observed $(Test-Path -LiteralPath $exe -PathType Leaf) required True"
"Paths checked only for PC readiness. No live authorization."
