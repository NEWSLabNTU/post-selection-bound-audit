$ErrorActionPreference='Stop'
$hold=Join-Path (Split-Path $PSScriptRoot) 'preflight\hold.ps1'
if((Get-FileHash $hold).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'hold'}
. $hold
try{
 Invoke-HeldAudit {
  param($instance,$domain)
  $folder=Split-Path $instance
  $output=Join-Path $folder 'gate-output.txt'
  Confirm-PrivateObject $output $false
  $lines=Get-Content -LiteralPath $output
  foreach($l in $lines){
   if($l -match '^(REFUS|P\d+|SUMMARY|flags:|RESULT|Traceback|[a-zA-Z]+Error|line \d+|FLAG|[A-Z]+ —|checked|bad|STOP)' -or $l -match 'refusals=|failed|unbound|^  - '){
    $safe=$l.Replace($folder,'[domain]').Replace((Split-Path $folder),'[parent]')
    $safe=$safe -replace '(?i)[a-f0-9]{16,}','[private]' -replace '(?:D:\\|T5\\|/home/|/mnt/)[^ ]+','[path]' -replace '\d+\.\d+\.\d+\.\d+','[host]'
    $safe.Substring(0,[math]::Min(230,$safe.Length))
   }
  }
  "adjacent-receipt="+(Test-Path -LiteralPath (Join-Path $folder 'CLAIMS_ACCESS_ND.txt'))
 }
}catch{'diagnostic unavailable';exit 1}
