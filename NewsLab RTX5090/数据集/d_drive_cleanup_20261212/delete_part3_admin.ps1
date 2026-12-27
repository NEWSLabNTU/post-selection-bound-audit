#Requires -Version 5.1
#Requires -RunAsAdministrator
[CmdletBinding()]
param()

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$manifest = [IO.Path]::Combine($PSScriptRoot, 'D_DELETABLE_20261212.tsv')
$report = [IO.Path]::Combine($PSScriptRoot, 'CODEX_DELETE_REPORT_20261212_PART3.md')
$expectedHash = '077c90c0abc27a6c13204178cc66a75a14d05f34e73a4a03f5a77fb4089cd7fd'
$files = @(
    'D:\LeStoreDownload\6172-2026-06-08120057-1780891257706.exe'
    'D:\LeStoreDownload\9394-2026-07-02100516-1782957916072.exe'
    'D:\LeStoreDownload\QQ9.9.31.49738_lenovo_x64.exe'
)
$folders = @(
    'D:\3uTools9\Other'
    'D:\Users\12254\Documents\Virtual Machines\hamburger\caches\GuestAppsCache\appData'
    'D:\Users\12254\Documents\Virtual Machines\hamburger\caches\GuestAppsCache\launchMenu'
)

function Assert-DirectoryChain([string]$DirectoryName) {
    $chain = [Collections.Generic.Stack[string]]::new()
    while ($DirectoryName) {
        $chain.Push($DirectoryName)
        $DirectoryName = [IO.Path]::GetDirectoryName($DirectoryName)
    }
    foreach ($node in $chain) {
        $attributes = [IO.File]::GetAttributes($node)
        if (-not ($attributes -band [IO.FileAttributes]::Directory) -or
            ($attributes -band [IO.FileAttributes]::ReparsePoint)) {
            throw "目录类型或重解析点检查失败 $node"
        }
    }
}

function Assert-AllowedFile([string]$FileName) {
    if ($FileName -cnotin $files) { throw '文件超出授权范围' }
    Assert-DirectoryChain ([IO.Path]::GetDirectoryName($FileName))
    $attributes = [IO.File]::GetAttributes($FileName)
    $unsafe = [IO.FileAttributes]::Directory -bor [IO.FileAttributes]::ReparsePoint -bor [IO.FileAttributes]::Device
    if ($attributes -band $unsafe) { throw '目标不是普通文件' }
}

function Assert-FileMatches([string]$FileName) {
    Assert-AllowedFile $FileName
    $row = $matchedRows[$FileName]
    $info = [IO.FileInfo]::new($FileName)
    if ($info.Length -ne [long]$row.bytes) { throw "文件大小不符 $FileName" }
    $digest = (Get-FileHash -Algorithm SHA256 -LiteralPath $FileName).Hash
    if ($digest -ine $row.sha256) { throw "文件 SHA-256 不符 $FileName" }
}

function Assert-Removed([string]$Target) {
    if ($Target -cnotin ($files + $folders)) { throw '路径超出授权范围' }
    try {
        [void][IO.File]::GetAttributes($Target)
    } catch [IO.FileNotFoundException] {
        return
    } catch [IO.DirectoryNotFoundException] {
        return
    }
    throw "删除后路径依然存在 $Target"
}

Assert-DirectoryChain $PSScriptRoot
$actualHash = (Get-FileHash -LiteralPath $manifest -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actualHash -cne $expectedHash) { throw "清单 SHA-256 不符 $actualHash" }
if ([IO.File]::Exists($report) -or [IO.Directory]::Exists($report)) { throw '报告路径已占用' }
$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
if ($identity.IsSystem -or $identity.User.Value -eq 'S-1-5-80-956008885-3418522649-1831038044-1853292631-2271478464') {
    throw '拒绝使用系统服务身份'
}

$results = [ordered]@{}
$audits = @{}
$matchedRows = @{}
$actions = @{}
foreach ($target in ($files + $folders)) {
    $results[$target] = '未执行'
}
foreach ($file in $files) {
    $actions[$file] = [Collections.Generic.List[string]]::new()
}
$drive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($files[0]))
$freeBefore = $drive.AvailableFreeSpace
$failure = ''
$currentTarget = ''
$stage = '清单和文件核对'
try {
    $rows = @(Import-Csv -LiteralPath $manifest -Encoding UTF8 -Delimiter ([char]9))
    foreach ($file in $files) {
        $currentTarget = $file
        $matchesForPath = @($rows | Where-Object { $_.path -ceq $file })
        if ($matchesForPath.Count -ne 1) { throw '没有唯一匹配的清单行' }
        $row = $matchesForPath[0]
        if ($row.bytes -cnotmatch '^[0-9]+$' -or $row.sha256 -notmatch '^[a-f0-9]{64}$') {
            throw '清单行的大小或 SHA-256 无效'
        }
        $matchedRows[$file] = $row
        Assert-FileMatches $file
        $acl = Get-Acl -LiteralPath $file
        $audits[$file] = [pscustomobject]@{
            Owner = $acl.Owner
            Sddl = $acl.Sddl
            Access = $acl.AccessToString
        }
        $results[$file] = '大小和 SHA-256 一致，已记录所有者和 ACL，尚未删除'
    }
    foreach ($folder in $folders) {
        $currentTarget = $folder
        if ($folder -cnotin $folders) { throw '目录超出授权范围' }
        Assert-DirectoryChain $folder
    }

    $freeBefore = $drive.AvailableFreeSpace
    foreach ($file in $files) {
        $currentTarget = $file
        $stage = '删除前复核文件'
        Assert-FileMatches $file
        $stage = '首次删除'
        try {
            [IO.File]::Delete($file)
        } catch {
            $exception = $_.Exception.GetBaseException()
            if ($exception -isnot [UnauthorizedAccessException] -or $exception.HResult -ne -2147024891) {
                throw
            }
            $actions[$file].Add('首次删除被拒绝，错误码 0x80070005。')
            $stage = '变更所有者前复核'
            Assert-FileMatches $file
            $stage = 'takeown'
            $actions[$file].Add('仅对本文件执行 takeown /F。')
            $takeown = [IO.Path]::Combine([Environment]::SystemDirectory, 'takeown.exe')
            $commandOutput = & $takeown /F $file
            $code = $LASTEXITCODE
            $actions[$file].Add("takeown 退出码 $code。")
            if ($code -ne 0) { throw ($commandOutput -join ' ') }
            $stage = 'icacls'
            Assert-AllowedFile $file
            $actions[$file].Add('仅对本文件执行 icacls /grant Administrators:F。')
            $icacls = [IO.Path]::Combine([Environment]::SystemDirectory, 'icacls.exe')
            $commandOutput = & $icacls $file /grant 'Administrators:F'
            $code = $LASTEXITCODE
            $actions[$file].Add("icacls 退出码 $code。")
            if ($code -ne 0) { throw ($commandOutput -join ' ') }
            $stage = '权限变更后复核'
            Assert-FileMatches $file
            $updatedAcl = Get-Acl -LiteralPath $file
            $actions[$file].Add('重试前所有者 '+$updatedAcl.Owner+'，SDDL '+$updatedAcl.Sddl)
            $stage = '第二次删除'
            [IO.File]::Delete($file)
        }
        $stage = '确认文件已不存在'
        Assert-Removed $file
        $results[$file] = '大小和 SHA-256 一致，已删除并确认路径不存在'
    }
    foreach ($folder in $folders) {
        $currentTarget = $folder
        $stage = '空目录核对'
        if ($folder -cnotin $folders) { throw '目录超出授权范围' }
        Assert-DirectoryChain $folder
        $count = [IO.Directory]::GetFileSystemEntries($folder).Length
        if ($count -ne 0) {
            $results[$folder] = "含 $count 项，已跳过"
            continue
        }
        $stage = '删除空目录'
        [IO.Directory]::Delete($folder, $false)
        $stage = '确认目录已不存在'
        Assert-Removed $folder
        $results[$folder] = '删除前 0 项，已非递归删除并确认路径不存在'
    }
} catch {
    $reason = $_.Exception.GetBaseException()
    $failure = "$stage 失败，"+$reason.Message+'（0x'+$reason.HResult.ToString('X8')+'）'
    if ($results.Contains($currentTarget)) { $results[$currentTarget] = $failure }
}
$freeAfter = $drive.AvailableFreeSpace
$lines = [Collections.Generic.List[string]]::new()
$lines.Add('# D 盘清理 · 管理员补删记录 · 2026-12-12')
$lines.Add('')
$lines.Add('清单 SHA-256 核对一致，值为 '+$actualHash+'。')
if ($failure) { $lines.Add('已按停止条件中止。'+$failure) }
foreach ($file in $files) {
    $lines.Add('')
    $lines.Add('## '+$file)
    $lines.Add('')
    $lines.Add('- 结果为'+$results[$file]+'。')
    if ($matchedRows.ContainsKey($file)) {
        $row = $matchedRows[$file]
        $lines.Add('- 清单大小为 '+$row.bytes+' 字节，SHA-256 为 '+$row.sha256+'。')
    }
    if ($audits.ContainsKey($file)) {
        $a = $audits[$file]
        $lines.Add('- 删除前所有者为 '+$a.Owner+'。')
        $lines.Add('- 删除前 ACL（SDDL）为 '+$a.Sddl)
        $lines.Add('')
        $lines.Add('~~~text')
        $lines.Add([string]$a.Access)
        $lines.Add('~~~')
        $lines.Add('')
    }
    if ($actions[$file].Count -eq 0) { $lines.Add('- 未调用 takeown 或 icacls。') }
    foreach ($action in $actions[$file]) { $lines.Add('- '+$action) }
}
$lines.Add('')
$lines.Add('## 目录')
$lines.Add('')
foreach ($folder in $folders) { $lines.Add('- '+$folder+' — '+$results[$folder]) }
$lines.Add('')
$lines.Add('## D 盘可用空间')
$lines.Add('')
$lines.Add('- 删除前 '+$freeBefore+' 字节')
$lines.Add('- 操作后、写报告前 '+$freeAfter+' 字节')
$lines.Add('- 净变化 '+($freeAfter-$freeBefore)+' 字节')
Assert-DirectoryChain $PSScriptRoot
$payload = [Text.UTF8Encoding]::new($false).GetBytes(($lines -join [char]10)+[char]10)
$stream = [IO.File]::Open($report,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
try { $stream.Write($payload,0,$payload.Length) } finally { $stream.Dispose() }
if ($failure) { exit 2 }
exit 0
