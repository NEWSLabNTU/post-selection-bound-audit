$ErrorActionPreference='Stop'
$z=$PSScriptRoot
$prior=Split-Path -Parent $z
$record=Join-Path $z 'records'
$enc=[System.Text.UTF8Encoding]::new($false)
$w=[System.IO.StreamWriter]::new([System.IO.File]::Open((Join-Path $record 'diagnose_local.txt'),[System.IO.FileMode]::CreateNew),$enc)
try{
 $line=[System.IO.File]::ReadAllText((Join-Path $prior 'records/verify_admin.pre'),$enc).Trim()
 $pairs=$line.Split(' ')
 $w.WriteLine($line)
 $k=0
 foreach ($part in 'verify_admin.py','verify_admin.plan'){
   $value=(Get-FileHash -LiteralPath (Join-Path $prior $part) -Algorithm SHA256).Hash.ToLowerInvariant()
   $a=$pairs[$k].Split('=');$k++
   $w.WriteLine("raw $part $value")
   $msg="$part expected prior pre token $($a[0]) observed equality "+($a[1] -ceq $value)
   $w.WriteLine($msg);Write-Output $msg
 }
 $w.WriteLine(([System.IO.File]::ReadAllText((Join-Path $prior 'records/verify_admin.post'),$enc)))
 $w.WriteLine(([System.IO.File]::ReadAllText((Join-Path $prior 'verify_admin.plan'),$enc)))
 $w.WriteLine(([System.IO.File]::ReadAllText((Join-Path $z 'step0.py'),$enc)))
}finally{$w.Dispose()}