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
    $existing = [regex]::Match($text, '(?m)^## 第 (\d+) 条（CL900 ')
    if ($existing.Success) { throw "CL900 access entry already exists: $($existing.Groups[1].Value)" }
    $entries = @([regex]::Matches($text, '(?m)^## 第 (\d+) 条') | ForEach-Object { [int]$_.Groups[1].Value })
    if ($entries.Count -eq 0) { throw 'Could not determine the next access-entry number.' }
    $number = ($entries | Measure-Object -Maximum).Maximum + 1
    $resultHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $PSScriptRoot 'RESULTS_CL900.json')).Hash.ToLowerInvariant()
    $sources = @(
        '  - PER_WINDOW_s20261006.csv，SHA-256 00d8b15f0d658b122447d6b03998dc48e2ef68c5244dcd224d495dc3bef9c341',
        '  - PER_WINDOW_s20261007.csv，SHA-256 a5ced2feb484be1c4e32a3933c5810d31070fbc51303e1f22c8eaf6d58af2ade',
        '  - PER_WINDOW_s20261008.csv，SHA-256 1d36c4ffb6e695a8a481876b904fca2fc01f267b6f126550baf4a1f80d75b517',
        '  - SUMMARY.json，SHA-256 fa78d9fda529a4f5e709f156696712abba6bd14fb72835e96de590d112465bdc',
        '  - WINDOWS_CL891.csv，SHA-256 8b54d3c53cae9e82c4dccdb561e7d90cc6fe83394b92523db576c54442ab9b88',
        '  - RESULTS_CL891.json，SHA-256 5e5639ec78d06b3e4bfbed3e45ddb5bc8d867f0aebcb93cf81ce59464a9afa0a'
    )
    $entry = @(
        '', '', "## 第 $number 条（CL900 未修正基线的超比例收益与登记带；未读真值，未打开标签表）", '',
        '- 用途：CL900。以 CL247 已存逐窗收益及 CL891 已存位移和格，计算位移份额与超比例收益。未构造真值对象，未调用拆分检查，未打开开发集 H5、解锁文件或标签表。',
        '- 读取对象：241 上 `/home/thsxw/cl131/cl887_flip_overlap/cl900/` 下由本机上传并核对摘要的三个 CL247 逐窗 CSV 与存档汇总，另读 CL891 逐窗位移、格与核对汇总。它们来自既有开发集真值分析，故记录本次查看。'
    ) + $sources + @(
        "- 时间：$start 至 $end（241 时钟）。部署 SSH #5648，终态与取回 SSH #$sshNumber，运行退出码 0。",
        "- 取回的内容：三组聚合量、登记带与 Q1–Q4 核对。RESULTS_CL900.json，SHA-256 $resultHash。", ''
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
