$ErrorActionPreference='Stop'
$ProgressPreference='SilentlyContinue'
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
using Microsoft.Win32.SafeHandles;
public static class NdpOChain {
 [StructLayout(LayoutKind.Sequential)]
 public struct SA {public int size; public IntPtr sd; public int inherit;}
 [StructLayout(LayoutKind.Sequential)]
 public struct INF { public uint attr,c1,c2,a1,a2,w1,w2,vol,s1,s2,links,hi,lo; }
 [DllImport("kernel32.dll", CharSet=CharSet.Unicode, SetLastError=true)]
 static extern bool CreateDirectoryW(string p,ref SA sa);
 [DllImport("kernel32.dll", CharSet=CharSet.Unicode, SetLastError=true)]
 static extern SafeFileHandle CreateFileW(string p,uint acc,uint share,IntPtr sa,uint mode,uint flags,IntPtr template);
 [DllImport("kernel32.dll", SetLastError=true)]
 static extern bool GetFileInformationByHandle(SafeFileHandle h,out INF info);
 public static void Create(string p,byte[] sd) {
  GCHandle x=GCHandle.Alloc(sd,GCHandleType.Pinned);
  try{ SA sa=new SA(); sa.size=Marshal.SizeOf(sa);sa.sd=x.AddrOfPinnedObject();
       if(!CreateDirectoryW(p,ref sa))throw new Exception("create");}
  finally{x.Free();}
 }
 public static SafeFileHandle Hold(string p,bool dir) {
  var h=CreateFileW(p,128,dir?3u:1u,IntPtr.Zero,3,0x02200000,IntPtr.Zero);
  if(h.IsInvalid)throw new Exception("hold");return h;
 }
 public static bool Safe(uint a,bool dir){return (a&1024)==0 && ((a&16)!=0)==dir;}
 public static string Id(SafeFileHandle h,bool d) {
  INF f;if(!GetFileInformationByHandle(h,out f)||!Safe(f.attr,d)||(!d&&f.links!=1))throw new Exception("identity");
  return f.vol+"."+f.hi+"."+f.lo;
 }
}
"@
function Confirm-Public($k,$ok){
 Write-Output "$k observed=$ok expected=True"
 if(!$ok){throw $k}
}
function Test-SoleOwner($who,$trust,$n,$allow,$full){
 return ($who -ceq $trust -and $n -eq 1 -and $allow -and $full)
}
function Confirm-PrivateObject($path,$directory){
 $a=Get-Acl -LiteralPath $path
 $r=$a.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])
 $owner=$a.GetOwner([Security.Principal.SecurityIdentifier]).Value
 $ok=Test-SoleOwner $owner $sid $r.Count ($r[0].AccessControlType -eq 'Allow' -and $r[0].IdentityReference.Value -ceq $sid) ($r[0].FileSystemRights -eq 'FullControl')
 if($directory){$ok=$ok -and $a.AreAccessRulesProtected -and [int]$r[0].InheritanceFlags -eq 3}
 Confirm-Public 'sole-owner-acl' $ok
}
function Write-ExclusiveBytes($path,$bytes){
 $f=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
 try{$f.Write($bytes,0,$bytes.Length);$f.Flush($true)}finally{$f.Dispose()}
}
function Get-DomainRoot {
 $seed=[Text.Encoding]::UTF8.GetBytes($sid+'|P12-NDPNet-29O01|audit')
 $tag=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($seed)).Replace('-','').Substring(0,20)
 return [IO.Path]::Combine($PSScriptRoot,$tag)
}
$handles=[Collections.Generic.List[object]]::new()
$names=[Collections.Generic.List[string]]::new()
$ids=[Collections.Generic.List[string]]::new()
function Add-Handle($path,$directory){
 $h=[NdpOChain]::Hold($path,$directory)
 $handles.Add($h)
 $key=[NdpOChain]::Id($h,$directory)
 if($ids.Contains($key)){throw 'alias'}
 $names.Add($path)
 $ids.Add($key)
}
function Confirm-Chain {
 for($j=0;$j -lt $names.Count;$j++){
  $dir=$j -ne ($names.Count-1)
  $h=[NdpOChain]::Hold($names[$j],$dir)
  try{if([NdpOChain]::Id($h,$dir) -cne $ids[$j]){throw 'changed'}}finally{$h.Dispose()}
 }
 Confirm-Public 'held-chain-stable' ($names.Count -eq $handles.Count)
}
function Invoke-HeldAudit([scriptblock]$approved){
 $sid=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
 $top=Get-DomainRoot
 $logdir=Join-Path $top 'ssh_log'
 $copy=Join-Path $top 'ssh_log.py'
 $guard=$null
 try{
  $chain=[Collections.Generic.Stack[string]]::new()
  for($d=[IO.DirectoryInfo]::new($logdir);$null -ne $d;$d=$d.Parent){$chain.Push($d.FullName)}
  foreach($p in $chain){Add-Handle $p $true}
  Add-Handle $copy $false
  Confirm-PrivateObject $top $true
  Confirm-PrivateObject $logdir $true
  Confirm-PrivateObject $copy $false
  $lock=Join-Path $top 'exclusive'
  $base=Join-Path $top 'binding'
  foreach($p in @($base,$lock)){
   if(([IO.File]::GetAttributes($p) -band [IO.FileAttributes]::ReparsePoint) -ne 0){throw 'link'}
   Confirm-PrivateObject $p $false
  }
  $guard=[IO.File]::Open($lock,[IO.FileMode]::Open,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
  $key=[NdpOChain]::Id($guard.SafeFileHandle,$false)
  $bh=[NdpOChain]::Hold($base,$false)
  try{
   $baseId=[NdpOChain]::Id($bh,$false)
   if($key -eq $baseId -or $ids.Contains($key) -or $ids.Contains($baseId)){throw 'alias'}
   $priorIds=[IO.File]::ReadAllBytes($base)
   Confirm-Public 'pinned-parent-identities' ([Text.Encoding]::UTF8.GetString($priorIds) -ceq ($ids -join "`n"))
   Confirm-Chain
   Confirm-Public 'C3895' ((Get-FileHash -LiteralPath $copy).Hash -eq 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
   if($null -ne $approved){& $approved $copy $logdir}
   Confirm-Chain
  }finally{$bh.Dispose()}
 }finally{
  if($null -ne $guard){$guard.Dispose()}
  foreach($h in $handles){$h.Dispose()}
 }
}
