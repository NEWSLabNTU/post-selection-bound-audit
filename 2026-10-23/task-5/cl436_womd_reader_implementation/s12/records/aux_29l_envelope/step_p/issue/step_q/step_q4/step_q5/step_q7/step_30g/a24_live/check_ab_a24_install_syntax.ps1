$ErrorActionPreference = 'Stop'
$bash = 'C:/Program Files/Git/bin/bash.exe'
$boot = Join-Path $PSScriptRoot 'install_ab_a24_30g_241.sh'
$start = Join-Path $PSScriptRoot 'send_ab_a24_supervised_241.ps1'
& $bash -n $boot
Write-Output "install Bash parse expected=0 observed=$LASTEXITCODE"
if ($LASTEXITCODE -ne 0) { exit 1 }
$tokens = $null
$errors = $null
$ast = [Management.Automation.Language.Parser]::ParseFile($start, [ref]$tokens, [ref]$errors)
Write-Output "sender PowerShell parse errors expected=0 observed=$(@($errors).Count)"
if ($errors.Count -ne 0) { exit 1 }
$cmd = @($ast.FindAll({
    param($node)
    $node -is [Management.Automation.Language.StringConstantExpressionAst] -and
    $node.StringConstantType -eq 'SingleQuotedHereString'
}, $true))
if ($cmd.Count -ne 1) { exit 1 }
$script = $cmd[0].Value.Replace('HOLDER_PIN', 'a' * 64).Replace('AUTHORITY_PIN', 'b' * 64)
$script | & $bash -n
Write-Output "start Bash parse expected=0 observed=$LASTEXITCODE"
if ($LASTEXITCODE -ne 0) { exit 1 }
$deny = '\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b'
$blocked = $script -cmatch $deny -or $script -cmatch '\brm\s+'
Write-Output "original wrapper filter expected=False observed=$blocked"
if ($blocked) { exit 1 }
Write-Output 'RESULT: PASS'
