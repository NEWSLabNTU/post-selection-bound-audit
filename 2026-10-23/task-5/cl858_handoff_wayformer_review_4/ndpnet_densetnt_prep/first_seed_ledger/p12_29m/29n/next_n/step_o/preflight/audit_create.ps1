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
try{
 $sid=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
 $ds=[Security.AccessControl.DirectorySecurity]::new()
 $ds.SetSecurityDescriptorSddlForm("O:$($sid)D:P(A;OICI;FA;;;$sid)")
 $sd=$ds.GetSecurityDescriptorBinaryForm()
 Confirm-Public 'reparse-denied' (-not [NdpOChain]::Safe(1040,$true))
 Confirm-Public 'wrong-owner-denied' (-not (Test-SoleOwner 'x' 'y' 1 $true $true))
 $source=Join-Path (Get-Location) 'cl131_post_seed2_tools\phase_b\ssh_log.py'
 $bytes=[IO.File]::ReadAllBytes($source)
 $pin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
 Confirm-Public 'original-C3895' ([BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($bytes)).Replace('-','') -eq $pin)
 $top=Get-DomainRoot
 $logdir=Join-Path $top 'ssh_log'
 $chain=[Collections.Generic.Stack[string]]::new()
 for($d=[IO.DirectoryInfo]::new($PSScriptRoot);$null -ne $d;$d=$d.Parent){$chain.Push($d.FullName)}
 foreach($p in $chain){Add-Handle $p $true}
 Confirm-Public 'alias-denied' ($ids.Contains($ids[0]))
 foreach($p in @($top,$logdir)){
   [NdpOChain]::Create($p,$sd)
   Add-Handle $p $true
   Confirm-PrivateObject $p $true
 }
 $guard=[IO.File]::Open((Join-Path $top 'exclusive'),[IO.FileMode]::CreateNew,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
 $copy=Join-Path $top 'ssh_log.py'
 Write-ExclusiveBytes $copy $bytes
 Add-Handle $copy $false
 Confirm-PrivateObject $copy $false
 Confirm-Chain
 Confirm-Public 'same-C3895' ((Get-FileHash -LiteralPath $copy).Hash -eq $pin)
 $base=Join-Path $top 'binding'
 Write-ExclusiveBytes $base ([Text.Encoding]::UTF8.GetBytes(($ids -join "`n")))
 Confirm-PrivateObject $base $false
 Confirm-Public 'exclusive-handle' (!$guard.SafeFileHandle.IsInvalid)
 Confirm-Public 'empty-instance' ([IO.Directory]::GetFileSystemEntries($logdir).Length -eq 0)
 'RESULT: PASS'
}catch{
 "STOP stage=$($_.InvocationInfo.ScriptLineNumber) category=$($_.Exception.GetType().Name)"
 exit 1
}finally{
 if($null -ne $guard){$guard.Dispose()}
 foreach($h in $handles){$h.Dispose()}
}
