$ErrorActionPreference='Stop'
$p=Join-Path $PSScriptRoot 'dispatch_live.ps1'
$e=$null
$t=$null
$ast=[System.Management.Automation.Language.Parser]::ParseFile($p,[ref]$t,[ref]$e)
"parse errors observed $($e.Count) expected 0"
if($e.Count -ne 0){throw 'syntax'}
$root=[IO.DirectoryInfo]::new($PSScriptRoot).Parent
for($i=0;$i -lt 12;$i++){$root=$root.Parent}
$ok=(Get-FileHash -LiteralPath (Join-Path $root.FullName 'preflight\hold.ps1')).Hash -eq '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'
"holder program observed $ok expected True"
if(!$ok){throw 'holder'}
