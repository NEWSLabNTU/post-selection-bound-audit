$ErrorActionPreference='Stop'
$src=Join-Path $PSScriptRoot 'dispatch_r3.ps1'
if((Get-FileHash $src).Hash -ne '88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8'){throw 'dispatch-pin'}
try{
 . $src
 Invoke-NdInstall
 Confirm-Public 'dispatch-pin-after' ((Get-FileHash $src).Hash -eq '88b2645c114faf286d90576a4c28085c95b3027f38d92653852327d79438b8b8')
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
