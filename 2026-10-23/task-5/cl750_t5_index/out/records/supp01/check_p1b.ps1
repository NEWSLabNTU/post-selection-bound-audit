$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
$outDir = (Get-Item -LiteralPath (Join-Path $PSScriptRoot "..\..")).FullName
$t5 = (Get-Item -LiteralPath (Join-Path $outDir "..\..")).FullName
$beginLine = Get-Content -LiteralPath (Join-Path $outDir "RUN_LOG.txt") -Encoding utf8 -TotalCount 1
$start = [DateTimeOffset]::Parse($beginLine.Substring(6)).UtcDateTime
$added = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$inIssues = $false
foreach ($line in [IO.File]::ReadLines((Join-Path $outDir "PROBLEMS.md"))) {
    if ($line.StartsWith("## ")) { $inIssues = $line.StartsWith("## unreadable_or_changed") }
    if ($inIssues -and $line.Contains("ADDED_DURING_RUN") -and $line -match '\]\(\.\./\.\./([^)]+)\)') {
        [void]$added.Add([Uri]::UnescapeDataString($Matches[1]).Replace('/','\'))
    }
}
$detail = Join-Path $outDir "problems\unreadable_or_changed.csv"
if (Test-Path -LiteralPath $detail -PathType Leaf) {
    Import-Csv -LiteralPath $detail -Encoding utf8 | ForEach-Object {
        if ($_.'问题'.Contains("ADDED_DURING_RUN")) { [void]$added.Add($_.'相对路径') }
    }
}
$listed = [Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
$count = 0
Import-Csv -LiteralPath (Join-Path $outDir "INVENTORY.csv") -Encoding utf8 | ForEach-Object {
    [void]$listed.Add($_.'相对路径')
    $count++
}
$actual = [Collections.Generic.Dictionary[string,IO.FileInfo]]::new([StringComparer]::Ordinal)
$stack = [Collections.Generic.Stack[IO.DirectoryInfo]]::new()
$stack.Push([IO.DirectoryInfo]::new($t5))
while ($stack.Count) {
    $folder = $stack.Pop()
    foreach ($entry in $folder.EnumerateFileSystemInfos()) {
        if ($entry.FullName -eq $outDir) { continue }
        if ($entry.Attributes -band [IO.FileAttributes]::Directory) {
            if (!($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)) { $stack.Push($entry) }
        } else { $actual.Add($entry.FullName.Substring($t5.Length+1),$entry) }
    }
}
function Get-Reasons($p, $item) {
    if ($added.Contains($p)) { return "ADDED_DURING_RUN" }
    if ($item.CreationTimeUtc -ge $start) { return "CREATED_AFTER_START" }
    if ($item.LastWriteTimeUtc -ge $start) { return "MODIFIED_AFTER_START" }
    return "UNEXPLAINED"
}
function Compare-Paths($candidate, $rowCount, $display) {
    $inventoryOnly=0; $extras=0; $unexplained=0
    foreach ($p in $candidate) {
        if (!$actual.ContainsKey($p)) {
            $inventoryOnly++
            if ($display) { [Console]::WriteLine("INVENTORY_ONLY $p") }
        }
    }
    foreach ($pair in $actual.GetEnumerator()) {
        if (!$candidate.Contains($pair.Key)) {
            $extras++
            $why=Get-Reasons $pair.Key $pair.Value
            if ($why -eq "UNEXPLAINED") { $unexplained++ }
            if ($display) {
                [Console]::WriteLine("FILESYSTEM_ONLY $why $($pair.Key) creation=$($pair.Value.CreationTimeUtc.ToString('o')) modification=$($pair.Value.LastWriteTimeUtc.ToString('o'))")
            }
        }
    }
    [Console]::WriteLine("rows=$rowCount unique=$($candidate.Count) independent=$($actual.Count) inventory_only=$inventoryOnly filesystem_only=$extras unexplained=$unexplained")
    return ($rowCount -eq $candidate.Count -and $inventoryOnly -eq 0 -and $unexplained -eq 0)
}
[Console]::WriteLine("expected inventory_only=0, unexplained=0, unique=rows; start=$($start.ToString('o'))")
if (!(Compare-Paths $listed $count $true)) { Write-Output "RESULT: FAIL"; exit 1 }
$chosen=$null
foreach ($p in $listed) {
    if ((Get-Reasons $p $actual[$p]) -eq "UNEXPLAINED") { $chosen=$p; break }
}
if ($null -eq $chosen) { throw "No eligible old file for negative control" }
[void]$listed.Remove($chosen)
$rejected=!(Compare-Paths $listed ($count-1) $false)
[Console]::WriteLine("single omitted pre-snapshot file=$chosen expected_rejection=True observed_rejection=$rejected")
if (!$rejected) { Write-Output "RESULT: FAIL"; exit 1 }
Write-Output "RESULT: PASS"

