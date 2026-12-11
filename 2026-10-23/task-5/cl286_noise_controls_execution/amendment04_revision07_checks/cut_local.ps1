param([Parameter(Mandatory=$true)][string]$JobLabel)
function Convert-RecordedUtc($Value) {
    if ($Value -is [datetime]) { return $Value.ToUniversalTime() }
    if ($Value -is [datetimeoffset]) { return $Value.UtcDateTime }
    return [datetimeoffset]::Parse([string]$Value, [Globalization.CultureInfo]::InvariantCulture).UtcDateTime
}
$checksDirectory = $PSScriptRoot
$jobDirectory = Join-Path (Join-Path $checksDirectory 'controller_jobs') $JobLabel
$jobRecord = Get-Content -LiteralPath (Join-Path $jobDirectory 'process.json') -Raw | ConvertFrom-Json
$controllerPid = [int]$jobRecord.pid
$cutDeadline = (Get-Date).AddSeconds(55)
while ((Get-Date) -lt $cutDeadline) {
    $controller = Get-CimInstance Win32_Process -Filter "ProcessId=$controllerPid"
    if (!$controller -or $controller.CommandLine -notlike '*D:\Codex\r242\cl286_noise_controls_execution\amendment04\cl286_controller.py*') { throw 'Recorded controller is absent or differs' }
    $controllerDelta = [math]::Abs(($controller.CreationDate.ToUniversalTime() - (Convert-RecordedUtc $jobRecord.started_utc)).TotalSeconds)
    if ($controllerDelta -gt 3) { throw 'Controller PID was reused or its start time differs' }
    $wrappers = @(Get-CimInstance Win32_Process -Filter "ParentProcessId=$controllerPid" | Where-Object { $_.ExecutablePath -eq 'D:\Codex\r242\priority_ssh.exe' })
    foreach ($wrapper in $wrappers) {
        $wrapperPid = [int]$wrapper.ProcessId
        $children = @(Get-CimInstance Win32_Process -Filter "ParentProcessId=$wrapperPid" | Where-Object { $_.ExecutablePath -eq 'C:\Windows\System32\OpenSSH\ssh.exe' })
        foreach ($sshChild in $children) {
            $sshPid = [int]$sshChild.ProcessId
            $recordPath = "D:\Codex\r242\ssh_processes\${wrapperPid}_${sshPid}.json"
            if (!(Test-Path -LiteralPath $recordPath)) { continue }
            $record = Get-Content -LiteralPath $recordPath -Raw | ConvertFrom-Json
            $delta = [math]::Abs(($sshChild.CreationDate.ToUniversalTime() - (Convert-RecordedUtc $record.started_utc)).TotalSeconds)
            if ($record.wrapper_pid -ne $wrapperPid -or $record.ssh_pid -ne $sshPid -or $delta -gt 3) { throw 'SSH PID identity mismatch' }
            $proof = [ordered]@{ at=(Get-Date -Format o); job=$JobLabel; processes=@($controller,$wrapper,$sshChild) | Select-Object ProcessId,ParentProcessId,CreationDate,ExecutablePath,CommandLine; ssh_record=$record; remote_signals=0 }
            $proof | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $jobDirectory 'cut_identity.json') -Encoding UTF8
            Stop-Process -Id $sshPid -ErrorAction Stop
            Stop-Process -Id $controllerPid -ErrorAction Stop
            Stop-Process -Id $wrapperPid -ErrorAction SilentlyContinue
            [ordered]@{ at=(Get-Date -Format o); controller=$controllerPid; wrapper=$wrapperPid; ssh=$sshPid; remote_signals=0 } | ConvertTo-Json -Compress
            exit 0
        }
    }
    Start-Sleep -Milliseconds 80
}
throw 'No recorded live SSH child was available in the cut window; nothing stopped'
