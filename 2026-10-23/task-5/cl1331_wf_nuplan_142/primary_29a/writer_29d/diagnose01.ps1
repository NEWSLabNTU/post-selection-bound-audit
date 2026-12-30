$ErrorActionPreference='Stop'
$src=Join-Path $PSScriptRoot 'inspect01.ps1'
$tokens=$null
$parseErrors=$null
$ast=[System.Management.Automation.Language.Parser]::ParseFile($src,[ref]$tokens,[ref]$parseErrors)
Write-Output $PSVersionTable.PSVersion.ToString()
Write-Output "Parser errors: $($parseErrors.Count)"
foreach ($issue in $parseErrors) {Write-Output $issue.Message;Write-Output $issue.Extent.Text}
Write-Output 'Command names'
foreach ($node in $ast.FindAll({param($x) $x -is [System.Management.Automation.Language.CommandAst]},$true)){Write-Output ($node.GetCommandName())}
Write-Output 'Variable options'
Get-Variable -Name m,pp,dr,df,wd,p,rep,pin,vers,old -ErrorAction SilentlyContinue | Select-Object -Property Name,Options
Write-Output 'Manifest field order and source basename only'
$base=Get-Content -LiteralPath 'cl1331_wf_nuplan_142/evidence_link_pc_1228/VERSIONS.json' -Encoding utf8 -Raw
try {
  $obj=$base | ConvertFrom-Json
  foreach ($member in $obj.PSObject.Properties) {Write-Output ($member.Name+' '+[IO.Path]::GetFileName($member.Value.path))}
} catch {Write-Output $_.Exception.Message}
