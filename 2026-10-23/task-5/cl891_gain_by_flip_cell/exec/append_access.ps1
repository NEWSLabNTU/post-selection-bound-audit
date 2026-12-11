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
$config = Get-Content -Raw -Encoding UTF8 -LiteralPath (Join-Path $PSScriptRoot 'input_hashes.json') | ConvertFrom-Json
$utf8 = [Text.UTF8Encoding]::new($false, $true)
$stream = [IO.File]::Open($log, [IO.FileMode]::Open, [IO.FileAccess]::ReadWrite, [IO.FileShare]::Read)
try {
    $reader = [IO.StreamReader]::new($stream, $utf8, $true, 4096, $true)
    try { $text = $reader.ReadToEnd() } finally { $reader.Dispose() }
    $existing = [regex]::Match($text, '(?m)^## 第 (\d+) 条（CL891 ')
    if ($existing.Success) { throw "CL891 access entry already exists: $($existing.Groups[1].Value)" }
    $entries = @([regex]::Matches($text, '(?m)^## 第 (\d+) 条') | ForEach-Object { [int]$_.Groups[1].Value })
    if ($entries.Count -eq 0) { throw 'Could not determine the next access-entry number.' }
    $number = ($entries | Measure-Object -Maximum).Maximum + 1
    $resultHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $PSScriptRoot 'RESULTS_CL891.json')).Hash.ToLowerInvariant()
    $sources = foreach ($s in '20261006', '20261007', '20261008') { "  - PER_WINDOW_s$s.csv，SHA-256 $($config.seeds.$s.csv)" }
    $entry = @(
        '', '', "## 第 $number 条（CL891 按翻模态格与位移五组分解兑现收益；未读真值，未打开标签表）", '',
        '- 用途：CL891。由账本预测、已存 CL247 逐窗兑现收益及分解量，计算按格与位移五组的贡献。未构造真值对象，未调用拆分检查，未打开开发集 H5、解锁文件或标签表。',
        '- 读取对象：241 上 `/home/thsxw/cl131/cl247_bias/real/out/` 下三个 CL247 逐窗 CSV。它们来自既有开发集真值分析，故记录本次查看。'
    ) + $sources + @(
        "- 时间：$start 至 $end（241 时钟）。部署 SSH #5580，终态与取回 SSH #$sshNumber，运行退出码 0。",
        "- 取回的内容：匿名聚合贡献与 Q1–Q4 核对结果，另取回无收益列的逐窗标识及三个距离。RESULTS_CL891.json，SHA-256 $resultHash。", ''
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
