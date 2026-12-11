$archiveSource = Join-Path $PSScriptRoot 'records\pc_real_checkpoint_118\checkpoint.ckpt'
$archiveParent = Join-Path $PSScriptRoot 'checkpoint_archive\smoke_compatibility'
$archiveTarget = Join-Path $archiveParent 'epoch=001-b38e54188312d4819.ckpt'
foreach ($archivePath in @($archiveSource, $archiveParent)) {
    Get-Item -LiteralPath $archivePath | Select-Object FullName,Attributes,LinkType,Target,Length | ConvertTo-Json -Compress
    Get-Acl -LiteralPath $archivePath | Select-Object Path,Owner,AccessToString | ConvertTo-Json -Compress
}
$archiveVolume = [System.IO.DriveInfo]::new('D:\')
$archiveVolume | Select-Object Name,DriveFormat,DriveType,AvailableFreeSpace | ConvertTo-Json -Compress
Write-Output ('TARGET_EXISTS=' + (Test-Path -LiteralPath $archiveTarget))
