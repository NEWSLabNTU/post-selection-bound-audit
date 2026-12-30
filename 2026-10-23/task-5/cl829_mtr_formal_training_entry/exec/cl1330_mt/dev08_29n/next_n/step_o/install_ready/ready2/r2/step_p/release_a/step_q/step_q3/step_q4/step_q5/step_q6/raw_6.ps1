param([string]$own,[string]$version)
$ErrorActionPreference='Stop'
function Compare-DiagFile6([string]$path,[string]$hash){
    $obs=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    Write-Output "$path observed=$obs expected=$hash"
    if ($obs -ne $hash) {exit 1}
}
Compare-DiagFile6 $PSCommandPath $own
$record=Join-Path $PSScriptRoot 'records\first_6.json'
Compare-DiagFile6 $record $version
$obj=[IO.File]::ReadAllText($record,[Text.Encoding]::UTF8) | ConvertFrom-Json
Write-Output ("event={0} exit={1} output.length={2}" -f $obj.event,$obj.exit,$obj.output.Length)
$tok=$null
$issues=$null
[void][System.Management.Automation.Language.Parser]::ParseInput($obj.cmd,[ref]$tok,[ref]$issues)
Write-Output 'COMMAND TEXT WITH ORIGINAL CHARACTERS'
Write-Output $obj.cmd
Write-Output 'PARSER RECORDS'
foreach ($problem in $issues) {
    Write-Output ("{0} {1} {2} {3}" -f $problem.ErrorId,$problem.Extent.StartLineNumber,$problem.Extent.StartColumnNumber,$problem.Message)
}
Write-Output 'LITERAL DELIMITERS ON EACH SOURCE LINE'
$n=0
foreach ($line in $obj.cmd.Split([char]10)){
   $n++
   Write-Output ("{0} singleQuotes={1} text={2}" -f $n,[regex]::Matches($line,"'").Count,$line)
}
Compare-DiagFile6 $record $version
Compare-DiagFile6 $PSCommandPath $own
