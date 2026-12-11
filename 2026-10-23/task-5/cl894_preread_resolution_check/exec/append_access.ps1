param(
    [Parameter(Mandatory = $true)][string]$TerminalReceipt
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$log = Join-Path $root 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
$receipt = Get-Content -Raw -Encoding UTF8 -LiteralPath $TerminalReceipt
$sshNumber = (Split-Path -Leaf (Split-Path -Parent $TerminalReceipt)).Split('_')[0]
$start = [regex]::Match($receipt, '(?m)^started=(\S+)').Groups[1].Value
$end = [regex]::Match($receipt, '(?m)^done=(\S+)').Groups[1].Value
if (!$start -or !$end -or $receipt -notmatch '(?m)^rc=0\r?$') {
    throw 'Expected a completed SSH receipt with a zero run exit code.'
}
$utf8 = [Text.UTF8Encoding]::new($false, $true)
$stream = [IO.File]::Open($log, [IO.FileMode]::Open, [IO.FileAccess]::ReadWrite, [IO.FileShare]::Read)
try {
    $reader = [IO.StreamReader]::new($stream, $utf8, $true, 4096, $true)
    try { $text = $reader.ReadToEnd() } finally { $reader.Dispose() }
    $existing = [regex]::Match($text, '(?m)^## 第 (\d+) 条（CL894 ')
    if ($existing.Success) { throw "CL894 access entry already exists: $($existing.Groups[1].Value)" }
    $entries = @([regex]::Matches($text, '(?m)^## 第 (\d+) 条') | ForEach-Object { [int]$_.Groups[1].Value })
    if ($entries.Count -eq 0) { throw 'Could not determine the next access-entry number.' }
    $number = ($entries | Measure-Object -Maximum).Maximum + 1
    $resultHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $PSScriptRoot 'RESULTS_CL894.json')).Hash.ToLowerInvariant()
    $sources = @(
        '  - PER_WINDOW_s20261006.csv，SHA-256 c8f7b5d6662fb666963ab8eaeb1c34429975c009136ef3ad60d7a4d154bd5b15',
        '  - PER_WINDOW_s20261007.csv，SHA-256 a6c09657bf82675dd78f80c88d6992e273c2baa5ba1063132a39b84f4d8bf025',
        '  - PER_WINDOW_s20261008.csv，SHA-256 9f40002edc5b052acd06bd52d6d9477108cf9eed86279fedd3dc121613c5a6f5',
        '  - SUMMARY.json，SHA-256 937d30047be19ca1a91f6667b22bad515cd0ce3e533841651dec1338ad50361b'
    )
    $entry = @(
        '', '', "## 第 $number 条（CL894 读取前分辨率测算；未读真值，未打开标签表）", '',
        '- 用途：CL894 与 CL895。使用 CL259 已存逐窗增量及假分组，测算登记带半宽。未构造真值对象，未调用拆分检查，未打开开发集 H5、解锁文件或标签表。',
        '- 读取对象：241 上 `/home/thsxw/cl131/cl887_flip_overlap/cl894/` 下由本机上传并核对摘要的三个 CL259 逐窗 CSV 及其存档汇总。它们来自既有开发集真值分析，故记录本次查看。'
    ) + $sources + @(
        "- 时间：$start 至 $end（241 时钟）。部署 SSH #5607，终态与取回 SSH #$sshNumber，运行退出码 0。",
        "- 取回的内容：聚合半宽、派发指定的假分组参照与 Q1–Q5 核对。RESULTS_CL894.json，SHA-256 $resultHash。", ''
    )
    $newline = if ($text.Contains("`r`n")) { "`r`n" } else { "`n" }
    $bytes = $utf8.GetBytes($entry -join $newline)
    [void]$stream.Seek(0, [IO.SeekOrigin]::End)
    $stream.Write($bytes, 0, $bytes.Length)
    $stream.Flush($true)
    Write-Output "ENTRY=$number"
} finally {
    $stream.Dispose()
}
