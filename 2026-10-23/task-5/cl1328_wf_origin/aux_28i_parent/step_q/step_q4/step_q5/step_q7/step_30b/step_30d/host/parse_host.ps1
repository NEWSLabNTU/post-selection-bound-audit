$ErrorActionPreference='Stop'
$root=$PSScriptRoot
$path=Join-Path $root 'invoke30.ps1'
$file=[System.IO.File]::Open((Join-Path $root 'records/parse_host.txt'),'CreateNew')
$writer=[System.IO.StreamWriter]::new($file,[System.Text.UTF8Encoding]::new($false))
try {
    $want='1c6b8eff38fb574efa54e079425b7a074b93db02582b755025121d19dad3d034'
    $seen=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $writer.WriteLine("source expected $want observed $seen")
    if($want -cne $seen){throw 'source'}
    $tok=$null
    $err=$null
    $tree=[System.Management.Automation.Language.Parser]::ParseFile($path,[ref]$tok,[ref]$err)
    $writer.WriteLine("parser errors expected 0 observed $($err.Count)")
    if($err.Count -ne 0){throw 'syntax'}
    $cmd=@($tree.FindAll({param($node) $node -is [System.Management.Automation.Language.CommandAst]},$true))
    $expected='Get-Command,Select-Object,Get-FileHash,$exe,Write-Output'
    $actual=($cmd | ForEach-Object {$_.CommandElements[0].Extent.Text}) -join ','
    $writer.WriteLine("commands expected $expected observed $actual")
    if($expected -cne $actual){throw 'commands'}
    $writer.WriteLine('PASS SYNTAX ONLY')
} finally {
    $writer.Dispose()
    $file.Dispose()
}
