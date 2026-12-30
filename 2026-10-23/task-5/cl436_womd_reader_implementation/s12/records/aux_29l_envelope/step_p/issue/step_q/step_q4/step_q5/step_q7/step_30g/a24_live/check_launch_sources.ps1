$ErrorActionPreference = 'Stop'
$bash = 'C:/Program Files/Git/bin/bash.exe'
$shell = Join-Path $PSScriptRoot 'launch_ab_a24_30g.sh'
$sender = Join-Path $PSScriptRoot 'send_ab_a24_30g_once.ps1'
$worker = Join-Path $PSScriptRoot 'run_ab_a24_live.py'
function Check($Name, $Actual, $Expected) {
    Write-Output "$Name expected=$Expected observed=$Actual"
    if ($Actual -cne $Expected) { throw $Name }
}

& $bash -n $shell
Check 'launcher Bash parse' $LASTEXITCODE 0
$tokens = $null
$errors = $null
$ast = [Management.Automation.Language.Parser]::ParseFile($sender, [ref]$tokens, [ref]$errors)
Check 'sender PowerShell parse errors' @($errors).Count 0
$text = @($ast.FindAll({
    param($node)
    $node -is [Management.Automation.Language.StringConstantExpressionAst] -and
    $node.StringConstantType -eq 'SingleQuotedHereString'
}, $true))
Check 'exact remote command templates' $text.Count 1
$remote = $text[0].Value.Replace('LAUNCH_PIN', 'a' * 64).Replace('AUTHORITY_PIN', 'b' * 64)
$remote | & $bash -n
Check 'remote Bash parse' $LASTEXITCODE 0
Check 'original wrapper denies shell token' (
    $remote -cmatch '\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps)\b'
) $false
Check 'silent first device help' ($remote.StartsWith('nvidia-smi --help >/dev/null 2>&1 || exit $?;')) $true
$workerSha = (Get-FileHash -LiteralPath $worker).Hash.ToLowerInvariant()
$shellSha = (Get-FileHash -LiteralPath $shell).Hash.ToLowerInvariant()
Check 'launcher binds worker' ((Get-Content -LiteralPath $shell -Raw).Contains("pin=$workerSha")) $true
Check 'sender binds launcher' ((Get-Content -LiteralPath $sender -Raw).Contains("'$shellSha'")) $true
Write-Output 'RESULT: PASS'
