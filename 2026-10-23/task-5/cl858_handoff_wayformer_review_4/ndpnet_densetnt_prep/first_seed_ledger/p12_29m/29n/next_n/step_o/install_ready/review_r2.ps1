$ErrorActionPreference='Stop'
$src=Join-Path $PSScriptRoot 'dispatch_r2.ps1'
if((Get-FileHash $src).Hash -ne 'cf38d2f25eca9c75a3271cf97a419c1714d9ba2e632f411c4a96e01a054d24c0'){throw 'dispatch-pin'}
try{
 . $src
 Invoke-NdInstall
 Confirm-Public 'dispatch-pin-after' ((Get-FileHash $src).Hash -eq 'cf38d2f25eca9c75a3271cf97a419c1714d9ba2e632f411c4a96e01a054d24c0')
 'RESULT: PASS'
}catch{"STOP line=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)";exit 1}
