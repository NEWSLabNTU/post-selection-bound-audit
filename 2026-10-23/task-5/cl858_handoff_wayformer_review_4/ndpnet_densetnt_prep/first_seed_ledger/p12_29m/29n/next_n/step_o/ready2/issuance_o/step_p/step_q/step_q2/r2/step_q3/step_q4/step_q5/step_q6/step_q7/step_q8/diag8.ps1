param([string]$Holder)
$ErrorActionPreference='Stop'
if((Get-FileHash -LiteralPath $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
if((Get-FileHash -LiteralPath "$PSScriptRoot\hold8.ps1").Hash -ne '11db774c93ca6eaa3166244d0c7b30688794e47141e0efb62009fb93f7b7dffe'){throw 'source'}
. $Holder
(Get-Content -LiteralPath "$PSScriptRoot\hold8.ps1")[81..86]
[NdpOChain].GetMethod('Id').ToString()
[NdpOChain].GetMethod('Hold').ReturnType.FullName
[IO.File].GetMethod('Open',[type[]]@([string],[IO.FileMode],[IO.FileAccess],[IO.FileShare])).ReturnType.FullName
[IO.FileStream].GetProperty('SafeFileHandle').PropertyType.FullName
(Get-Content -LiteralPath "$PSScriptRoot\records\hold8.txt")[-1]
'RESULT: PASS'
