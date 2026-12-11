param([ValidateSet("P1","P2")][string]$Property)
$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$outDir = (Get-Item -LiteralPath (Join-Path $PSScriptRoot "..\..")).FullName
$t5 = (Get-Item -LiteralPath (Join-Path $outDir "..\..")).FullName
$inventory = Join-Path $outDir "INVENTORY.csv"
if ($Property -eq "P1") {
    $paths = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    $rowCount = 0
    Import-Csv -LiteralPath $inventory -Encoding UTF8 | ForEach-Object {
        [void]$paths.Add($_.'相对路径')
        $rowCount++
    }
    $pending = [System.Collections.Generic.Stack[System.IO.DirectoryInfo]]::new()
    $pending.Push([System.IO.DirectoryInfo]::new($t5))
    $actual = [System.Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
    while ($pending.Count) {
        $dir = $pending.Pop()
        foreach ($entry in $dir.EnumerateFileSystemInfos()) {
            if ($entry.FullName -eq $outDir) { continue }
            if ($entry.Attributes -band [IO.FileAttributes]::Directory) {
                if (!($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)) { $pending.Push($entry) }
            } else {
                [void]$actual.Add($entry.FullName.Substring($t5.Length+1))
            }
        }
    }
    $isEqual = $actual.SetEquals($paths) -and $rowCount -eq $actual.Count
    Write-Output "Expected independently enumerated files=$($actual.Count); observed CSV rows=$rowCount; unique paths=$($paths.Count); equal=$isEqual"
    if (!$isEqual) {
        foreach ($p in $paths) { if (!$actual.Contains($p)) { Write-Output "INVENTORY_ONLY $p" } }
        foreach ($p in $actual) { if (!$paths.Contains($p)) { Write-Output "FILESYSTEM_ONLY $p" } }
        exit 1
    }
    $first = $null
    foreach ($p in $paths) { $first=$p; break }
    [void]$paths.Remove($first)
    $reject = !($actual.SetEquals($paths))
    Write-Output "Single removed row=$first; expected rejection=True; observed rejection=$reject"
    if (!$reject) { exit 1 }
} else {
    $smallest = [System.Collections.Generic.SortedSet[string]]::new([StringComparer]::Ordinal)
    Import-Csv -LiteralPath $inventory -Encoding UTF8 | ForEach-Object {
        $hash = $_.'SHA-256'
        if ($hash -cmatch '^[a-f0-9]{64}$') {
            $p = $_.'相对路径'
            if ($p -match 'sealed|封存|truth|真值|confirmation|^[^\\]+_s\\|^[^\\]*judgement[^\\]*\\') { throw "Protected row selected as hash candidate" }
            [void]$smallest.Add("$hash|$p")
            if ($smallest.Count -gt 20) { [void]$smallest.Remove($smallest.Max) }
        }
    }
    $pass = $smallest.Count -eq 20
    $sensitivity = $false
    $i = 0
    foreach ($item in $smallest) {
        $hash,$p = $item -split '\|',2
        $file = Join-Path $t5 $p
        $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath $file).Hash.ToLowerInvariant()
        $matched = $actual -ceq $hash
        Write-Output "[$i] $p expected=$hash observed=$actual equal=$matched"
        if (!$matched) { $pass = $false }
        if ($i -eq 0) {
            $digit = if ($hash[0] -eq '0') { '1' } else { '0' }
            $mutant = $digit + $hash.Substring(1)
            $sensitivity = $actual -cne $mutant
            Write-Output "Single replaced digit: expected rejection=True; observed rejection=$sensitivity; altered=$mutant"
        }
        $i++
    }
    Write-Output "Expected sample=20 observed=$i; expected equal=True observed=$pass"
    if (!($pass -and $sensitivity)) { exit 1 }
}
Write-Output "RESULT: PASS"
