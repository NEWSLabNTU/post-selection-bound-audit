param([switch]$ExecuteOnce)
Set-StrictMode -Version Latest
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$journalPath=Join-Path $root 'cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md'
$recordFile=Join-Path $PSScriptRoot 'OLD_CL1303_RELEASE_r2.json'
$target=Join-Path $PSScriptRoot 'NEW_CL1303_RECONCILIATION.json'
$marker=Join-Path $PSScriptRoot 'NEW_CL1303_APPEND_INTENT.json'
$utf8=[Text.UTF8Encoding]::new($false,$true)
function Get-TaipeiMoment { [DateTimeOffset]::Now.ToOffset([TimeSpan]::FromHours(8)).ToString('o') }
function Get-DigestBytes([byte[]]$Bytes){[Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($Bytes)).ToLowerInvariant()}
function Assert-Reconciled([bool]$ok){if(-not $ok){throw 'Unresolved'}}
function Get-UnitDigest([byte[]]$B,[int]$from,[int]$n){Assert-Reconciled ($from -ge 0 -and $n -gt 0 -and ($from+$n) -le $B.Length);$u=[byte[]]::new($n);[Array]::Copy($B,$from,$u,0,$n);Get-DigestBytes $u}
function Confirm-Tail([byte[]]$B) {
 $maximum=0.0
 foreach($m in [regex]::Matches($utf8.GetString($B),'(?m)^##[ \t]+(?:第[ \t]*|#)?(?<n>\d+(?:\.\d+)?)(?:[ \t]*(?:-|~|–|—|至|到|～)[ \t]*(?<n>\d+(?:\.\d+)?))?')){
  foreach($g in $m.Groups['n'].Captures){$maximum=[Math]::Max([double]$maximum,[double]$g.Value)}
 }
 Assert-Reconciled ($maximum -gt 0 -and $maximum -eq $j.actualLast)
}
function Write-PrivateRecord([string]$Destination,$Object){
 $b=$utf8.GetBytes(($Object|ConvertTo-Json -Depth 15)+"$([char]10)")
 $s=[IO.File]::Open($Destination,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
 try{$s.Write($b,0,$b.Length);$s.Flush($true)}finally{$s.Dispose()}
 Assert-Reconciled ((Get-DigestBytes ([IO.File]::ReadAllBytes($Destination))) -ceq (Get-DigestBytes $b))
 $null=$utf8.GetString($b)|ConvertFrom-Json -DateKind String
}
function Confirm-SignalAndReceipt {
 $chk=python -I -B (Join-Path $PSScriptRoot 'successor_check.py')
 Assert-Reconciled ($LASTEXITCODE -eq 0 -and $chk -ceq $oldHash)
}
$step='permissions'
try{
 Assert-Reconciled ($ExecuteOnce -and !(Test-Path -LiteralPath $target) -and !(Test-Path -LiteralPath $marker))
 $acl=Get-Acl -LiteralPath $PSScriptRoot
 $me=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
 foreach($ace in $acl.Access){if($ace.AccessControlType -eq 'Allow'){Assert-Reconciled ($ace.IdentityReference.Translate([Security.Principal.SecurityIdentifier]).Value -in @($me,'S-1-5-18'))}}
 $oldBytes=[IO.File]::ReadAllBytes($recordFile)
 $oldHash=Get-DigestBytes $oldBytes
 $record=$utf8.GetString($oldBytes)|ConvertFrom-Json -DateKind String
 $j=$record.journal
 Assert-Reconciled ($journalPath -eq $j.path)
 $ended=Join-Path $record.b3.attemptDirectory 'ENDED.json'
 $eb=[IO.File]::ReadAllBytes($ended)
 Assert-Reconciled ((Get-DigestBytes $eb) -ceq $record.b3.endedSHA256)
 $ending=($utf8.GetString($eb)|ConvertFrom-Json -DateKind String).log_after
 $transactions=@()
 foreach($pass in 1,2){
  $step="signal$pass"
  $access=if($pass -eq 1){[IO.FileAccess]::ReadWrite}else{[IO.FileAccess]::Read}
  $start=Get-TaipeiMoment
  $watch=[Diagnostics.Stopwatch]::StartNew()
  Confirm-SignalAndReceipt
  Assert-Reconciled ($watch.Elapsed.TotalSeconds -lt 10)
  $step="open$pass"
  $s=[IO.File]::Open($journalPath,[IO.FileMode]::Open,$access,[IO.FileShare]::None)
  try{
   $acquired=Get-TaipeiMoment
   $step="identity$pass"
   $expected=if($pass -eq 1){$j.length}else{$j.length+$delta.Length}
   Assert-Reconciled ($s.Length -eq $expected)
   $body=[byte[]]::new($expected)
   $s.ReadExactly($body,0,$expected)
   Assert-Reconciled ((Get-UnitDigest $body 0 $j.length) -ceq $j.sha256)
   Assert-Reconciled ((Get-UnitDigest $body 0 $ending.bytes) -ceq $ending.sha256)
   foreach($item in $j.verifiedChain){
    $prior=[IO.File]::ReadAllBytes($item.path)
    Assert-Reconciled ((Get-DigestBytes $prior) -ceq $item.sha256)
    $a=$utf8.GetString($prior)|ConvertFrom-Json -DateKind String
    Assert-Reconciled ((Get-UnitDigest $body 0 $a.beforeLen) -ceq $a.beforeSha256 -and (Get-UnitDigest $body 0 $a.afterLen) -ceq $a.afterSha256 -and (Get-UnitDigest $body $a.beforeLen $a.deltaLen) -ceq $a.deltaSha256)
   }
   $step="number$pass"
   Confirm-Tail $body
   if($pass -eq 1){
    $step='prepare'
    Assert-Reconciled (!$utf8.GetString($body).Contains('CL1303-WF241-CUSTODY'))
    $at=Get-TaipeiMoment
    $note=@"

 
## 行政接续 CL1303-WF241-CUSTODY · $at
负责人于台北 2026-12-15T23:36:27+08:00 确认 OWNER_CL1303.txt 第 12–31 行（T5\cl1303_keyan10_mainlines，SHA-256 $($record.owner.source[1])），签 T5\cl1302_keyan10_preparation\site\SIGN_CL1302_CUSTODY_r2.md（SHA-256 $($record.owner.signed[1])）。补充登记索引 T5\cl1303_keyan10_mainlines\RULINGS_CL1303.tsv（SHA-256 $($record.owner.decisionIndex[1])）。外部时间戳另核，未在此办理。
仅就 Wayformer nuPlan 241 本次开发盲终拟合，科研（9）已于 $($record.old.authorityRelinquished) 解除独占。科研（10）会话 $($record.successor.thread) 以同锁核对 B3、旧方受限回执、既有前缀、实尾、尝试及待核一致。回读无误并获交接确认后，按签字稿第 10–19 行前瞻承接唯一桌面日志保管、获准凭据核对及回读。原 CL1210、O4、B 范围及后续在岗称谓相应衔接，既往事实原样保留。
本记录仅为职责接续。不编访问号或尝试号，不预约，不作启动、访问、评分或实验放行，不改变既往计数、首成锁、待核与退出未知处置。无签发、下发、启动、独审或其他实验权限转移。三颗启动继续暂缓。交接确认前不作后续动作。

"@
    $delta=$utf8.GetBytes("`n`n"+$note.Trim()+"`n")
    $after=[byte[]]::new($j.length+$delta.Length)
    [Array]::Copy($body,$after,$body.Length)
    [Array]::Copy($delta,0,$after,$body.Length,$delta.Length)
    $afterHash=Get-DigestBytes $after
    $deltaHash=Get-DigestBytes $delta
    $receipt=[ordered]@{scope='CL1303-WF241-CUSTODY';localOnly=$true;oldFile=$recordFile;oldSha256=$oldHash;owner=$record.owner;oldReleased=$record.old.authorityRelinquished;successor=$record.successor.thread;journal=$journalPath;beforeLen=$j.length;beforeSha256=$j.sha256;priorLast=$j.actualLast;deltaLen=$delta.Length;deltaSha256=$deltaHash;afterLen=$after.Length;afterSha256=$afterHash;appendTaipei=$at;preAppendChecks='B3, release, prior chain segments, exclusive full prefix, number, reservations, attempts, first success, outstanding, authority, 26 identities matched';externalTimestamp='not performed';execution='none'}
    Write-PrivateRecord $marker $receipt
    $step='write'
    Assert-Reconciled ($watch.Elapsed.TotalSeconds -lt 15 -and $s.Position -eq $body.Length -and $s.Length -eq $body.Length)
    $s.Write($delta,0,$delta.Length)
    $s.Flush($true)
    Assert-Reconciled ($s.Length -eq $after.Length)
   }else{
    $step='freshReadback'
    Assert-Reconciled ((Get-DigestBytes $body) -ceq $afterHash -and (Get-UnitDigest $body $j.length $delta.Length) -ceq $deltaHash)
    Assert-Reconciled ([System.Linq.Enumerable]::SequenceEqual[byte]($body,$after))
    Assert-Reconciled ([regex]::Matches($utf8.GetString($body),'CL1303-WF241-CUSTODY').Count -eq 1)
   }
  }finally{$s.Dispose();$closed=Get-TaipeiMoment;$watch.Stop()}
  Assert-Reconciled ($watch.Elapsed.TotalSeconds -lt 60 -and !$s.CanRead)
  $transactions+=@([ordered]@{start=$start;acquired=$acquired;disposed=$closed;seconds=$watch.Elapsed.TotalSeconds;mode='Open';access=$access.ToString();share='None';signal='B3 r5 passed before open'})
 }
 $step='receipt'
 $receipt['transactions']=$transactions
 foreach($k in 'prefixUnchanged','bodyExact','tailVerified','exclusive','verifiedReopen','closed','noAttemptNumberAllocated','oldRecordValidated','noInterveningChange','requestConfirmation'){$receipt[$k]=$true}
 $receipt['afterLast']=$j.actualLast
 $receipt['currentState']='Successor accepts only this limited custody, effective on confirmation. All new reservations on hold.'
 Write-PrivateRecord $target $receipt
 'RECONCILED_APPEND_AND_INDEPENDENT_READBACK_VERIFIED'
}catch{Write-Output ("HOLD step=$step line="+$_.InvocationInfo.ScriptLineNumber+' type='+$_.Exception.GetType().Name);exit 1}
