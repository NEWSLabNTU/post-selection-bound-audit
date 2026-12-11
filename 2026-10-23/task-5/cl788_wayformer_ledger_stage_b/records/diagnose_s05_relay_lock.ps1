$ErrorActionPreference = 'Stop'
$path = Join-Path $PSScriptRoot 's05_full_01\history_cache.tar'
$info = Get-Item -LiteralPath $path
Write-Output ('CL788_LOCAL_PARTIAL bytes={0} mtime={1}' -f $info.Length,$info.LastWriteTime.ToString('o'))
try {
    $sharing = [IO.FileShare]::ReadWrite -bor [IO.FileShare]::Delete
    $handle = [IO.File]::Open($path, [IO.FileMode]::Open, [IO.FileAccess]::Read, $sharing)
    $handle.Dispose()
    Write-Output 'CL788_LOCAL_READ_HANDLE opened=True bytes_read=0'
} catch {
    $cause = $_.Exception.GetBaseException()
    Write-Output ('CL788_LOCAL_READ_HANDLE opened=False bytes_read=0 hresult=0x{0:X8} message={1}' -f $cause.HResult,$cause.Message)
}
