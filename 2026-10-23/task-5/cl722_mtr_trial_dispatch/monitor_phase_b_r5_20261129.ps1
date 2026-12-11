param(
    [ValidateSet('R1r5', 'R2r5', 'R3r5', 'R4', 'R5')]
    [string]$StartAt = 'R1r5'
)

$ErrorActionPreference = 'Stop'
$env:PYTHONIOENCODING = 'utf-8'
$requests = Join-Path $PSScriptRoot 'records/phase_b_20261129'
$wrapper = Join-Path (Split-Path -Parent $PSScriptRoot) 'cl447_wayformer_train_h5_build/remote/ssh142.py'
$expected = @{
    R1r5_pre = '534be060d69fb625bfc5bd7d5ec4167d5a229ec211b77af35432d96bf9332da0'
    R1r5_launch = '0246f1c28664b533c9971b9868ad6f8449cee831f24ad09abeca64d7a8c71c6b'
    R1r5_poll = '5d837cb1ee18444a2f02d3f9ee403bebb7c0f44f1b7add60586e06bc27206186'
    R1r5_post = '993bb448f93f7870d23fdc026707674ef703c60dd7b13abc91a96795861e777a'
    R2r5_pre = '50ab806b805246ee7d8cf1ce625afebc4ea9c458512f55eb68d7fcea72404cc5'
    R2r5_launch = '5c8145e12310f215943b984ec5b3948aa184910e6728b75dba13a77a4e53d2f9'
    R2r5_poll = '30188bfb2eaa35f1983bfcb81df614a7b386e920cc1895ac11e22fd7a950ad17'
    R2r5_post = '2d34fb8bc70048d9416b87bc36060cc469b272091334f5d136df56280f88d1d0'
    R3r5_pre = 'b8ded2739f05558471d50b95f5f56213ad4a48380c807051f94b4959f8fe5853'
    R3r5_launch = '928da84361287d54ea63e697ebe48f942c4f85f1a7086a868bc8a16536c1eb69'
    R3r5_poll = 'ed4f32f4efedf02fb51acdde09c090fd28267f06b243630b6203fe6b9cc955d9'
    R3r5_post = '82a4b0ed84e634d46f264d077a49db5d710a44a97c3c6c12527e43d829913971'
    R4_pre = '290ff3b46ac75fcdc6e9df24593a9f18c2fdaa210b2dceef194b6727b5a1a460'
    R4_launch = '97b814f74dba6d5890c17660cec5a8e013fe7a3e69fdae5a356d28c260b5f4f9'
    R4_poll = 'f5407bb472e106eb59d8de014810801f608f2e64d2d61d72245c4e2e05ea066a'
    R4_post = 'ed7bb7212875ad517228147b3f20ae17dcae6432688d0b94f578c53b69930901'
    R5_pre = '60939ee2c218b952400f798ca5521a2cbdc1774eeb65874cd4b7bcc9d2ff9dfe'
    R5_launch = 'fc0f8a8003b315c9d18ebc34dd46d32d72f1e5591a9488f0f2f02954d34595cf'
    R5_poll = '904661b62c328d1eb6c0828215b6fe024cde7b69d06025347ee655fb309a3a2d'
    R5_post = 'e6ef63eefc4f700ac7c609efa238548eab853aa4d3ab7ddf8dfb62810fba4b62'
}

function Invoke-Readback([string]$Name, [string]$Marker) {
    $fileName = $Name + '.sh'
    if ($Name -eq 'R4_pre') { $fileName = 'R4_pre_after_revision_r5.sh' }
    $path = Join-Path $requests $fileName
    if ((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $expected[$Name]) {
        throw "Request digest differs for $Name"
    }
    $lines = @(python -B $wrapper 10.2.15.142 --script $path --timeout 60)
    if ($LASTEXITCODE -or -not ($lines -match '^\[ssh_log\] #\d+ host=10\.2\.15\.142 rc=0$') -or -not ($lines -match $Marker)) {
        $lines | ForEach-Object { Write-Host $_ }
        throw "Readback or submission stopped at $Name"
    }
    $lines -match '^(\[ssh_log\]|WAYFORMER \{|GPU0 \{|TASK_WORKLOAD_PROCESSES |PAGE_CACHE |PAGE_CACHE_UNAVAILABLE |CL722_PHASE_B_|CONTENT trial_.*_terminal.txt |ARTIFACT .*\.json |MISSING |\s+"status"|\s+"peak_allocated_bytes"|\s+"peak_reserved_bytes")' |
        ForEach-Object { Write-Host $_ }
    return $lines
}

$segments = @('R1r5', 'R2r5', 'R3r5', 'R4', 'R5')
foreach ($segment in $segments[[Array]::IndexOf($segments, $StartAt)..($segments.Length - 1)]) {
    $null = Invoke-Readback "${segment}_pre" "^CL722_PHASE_B_READBACK_PASS $segment pre$"
    $null = Invoke-Readback "${segment}_launch" "^CL722_PHASE_B_SUBMITTED $segment$"
    $deadline = [Diagnostics.Stopwatch]::StartNew()
    do {
        $polled = Invoke-Readback "${segment}_poll" "^CL722_PHASE_B_(PENDING|TERMINAL) $segment\b"
        $terminal = $polled -match "^CL722_PHASE_B_TERMINAL $segment "
    } until ($terminal -or $deadline.Elapsed.TotalSeconds -gt 1230)
    if (-not $terminal) { throw "No terminal file after the wall cap for $segment" }

    $post = Invoke-Readback "${segment}_post" "^CL722_PHASE_B_READBACK_PASS $segment post$"
    if ($terminal -notmatch ' rc=0$' -or $post -match '^MISSING ') {
        $post | ForEach-Object { Write-Host $_ }
        throw "Segment $segment has a nonzero terminal status or missing artifact"
    }
}
Write-Host 'CL722_PHASE_B_SEQUENCE_COMPLETE'
