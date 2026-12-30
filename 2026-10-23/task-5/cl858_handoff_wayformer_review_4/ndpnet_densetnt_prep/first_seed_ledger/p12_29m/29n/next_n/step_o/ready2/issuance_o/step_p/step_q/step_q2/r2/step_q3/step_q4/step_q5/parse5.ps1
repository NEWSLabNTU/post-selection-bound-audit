$ErrorActionPreference='Stop'
foreach($n in 'dispatch5.ps1','stage5.ps1'){
 $errors5=$null
 $tokens5=$null
 [void][Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot $n),[ref]$tokens5,[ref]$errors5)
 "$n errors observed=$($errors5.Count) expected=0"
 if($errors5.Count){exit 1}
}
'RESULT: PASS'
