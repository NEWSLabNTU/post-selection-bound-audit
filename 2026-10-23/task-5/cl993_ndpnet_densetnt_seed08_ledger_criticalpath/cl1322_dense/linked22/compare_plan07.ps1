$ErrorActionPreference='Stop'
$record="$PSScriptRoot\..\..\n0_entry\records\cl1322_plan07"
$lines=Get-Content -LiteralPath $record -Encoding utf8
function Compare-LaunchValue($name,$observed,$expected){
 Write-Output "$name observed=$observed expected=$expected"
 if($observed -cne $expected){throw "HOLD $name"}
}
Compare-LaunchValue 'PLAN' (Get-FileHash -LiteralPath $record).Hash.ToLower() '9aa65daa700b49027dd9bd20a67ca3d8a5e8caff0ccd8313a8826d2bdfbfa31d'
$parts=($lines | Where-Object { $_.StartsWith('PLANNED ') }).Split(' ')
Compare-LaunchValue 'ID' $parts[1] 'DT-B1-CL1322-07-a01'
Compare-LaunchValue 'manifest' $parts[2] '67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50'
Compare-LaunchValue 'ticket' $parts[3] '20c09a75b2ffbe20cd578b3c694d7d248e4ddda0af7fbfd0e2eed78a6cc20a96'
Compare-LaunchValue 'registry' $parts[4] 'cbccc9ecc6784e1eb2a7857981438097ddb878e6a883be8c49e359180835d455'
Compare-LaunchValue 'binding' $parts[5] '6e5bc7011779a5ca82c9f7ca33b92df41021de7db7fec080cc1732fdf8151a64'
Compare-LaunchValue 'still valid' ([DateTimeOffset]::Now.ToUnixTimeSeconds() -le [long]$parts[6]) $true
$argv=@('/bin/bash','/mnt/renegade/thsxw/DT-B1-CL1322-07-a01/package/issue.sh','B1',$parts[1],$parts[2],$parts[3])
$hash=[System.Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes(($argv -join [char]0)+[char]0))
$cmdline=($lines|Where-Object {$_.StartsWith('CMD ')}).Split(' ')
Compare-LaunchValue 'cmd' $cmdline[1] ([BitConverter]::ToString($hash).Replace('-','').ToLower())
Compare-LaunchValue 'build' $cmdline[3] 'f4b34e5caadeddbb6c8a7d093cc36bca2c13df01e9ab4a09f5cd0b8ad70eb5de'
Compare-LaunchValue 'D1 only' (($lines|Where-Object {$_.StartsWith('SITE ')}).Contains('SPLIT False USED [0, 8896417792]')) $true
