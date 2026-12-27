param([switch]$CommitEmpty)
$ErrorActionPreference='Stop'
$root='D:\Codex\2026-10-23\task-5'
$parent='D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226'
$leaf='D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\from_claude_1227'
Write-Output "explicit owner request: remove one empty directory only, commit=$CommitEmpty"
if((Get-Location).ProviderPath -cne $root){throw 'unexpected working directory'}
foreach($source in @($root,$parent,$leaf)){
    if((-not (Test-Path -LiteralPath $source -PathType Container)) -and $source -ceq $leaf){Write-Output 'no such directory; no action';exit 0}
    $item=Get-Item -LiteralPath $source -Force
    $real=(Resolve-Path -LiteralPath $source).ProviderPath
    $link=($item.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0
    Write-Output "expected directory $source with no link. observed $real link=$link"
    if($item.FullName -cne $source -or $source -cne $real -or $link -or -not $item.PSIsContainer){throw 'path validation'}
}
$cnt=@(Get-ChildItem -LiteralPath $leaf -Force -ErrorAction Stop).Count
Write-Output "expected zero children incl hidden, observed $cnt"
if ($cnt -ne 0){Write-Output 'not empty, no action';exit 0}
if ($CommitEmpty){
    [System.IO.Directory]::Delete('D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\from_claude_1227',$false)
    $still=Test-Path -LiteralPath $leaf
    $parentthere=Test-Path -LiteralPath $parent -PathType Container
    Write-Output "post expected leaf False parent True, observed leaf $still parent $parentthere"
    if ($still -or -not $parentthere){throw 'post verification'}
}