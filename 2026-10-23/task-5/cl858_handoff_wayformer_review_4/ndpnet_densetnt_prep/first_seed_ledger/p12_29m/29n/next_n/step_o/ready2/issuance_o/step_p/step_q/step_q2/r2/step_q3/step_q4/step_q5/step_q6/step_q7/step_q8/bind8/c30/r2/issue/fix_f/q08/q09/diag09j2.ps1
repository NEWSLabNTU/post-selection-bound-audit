param([string]$Holder)
$ErrorActionPreference='Stop'
if((Get-FileHash $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
. $Holder
$p=Join-Path $PSScriptRoot 'observe09j.sh'
"Length=$($p.Length) exact=$((Get-FileHash -LiteralPath $p).Hash -eq '7336f62073c6ed6a639244cb01cdf2f1b035271f95b049f4c140f8314558c13e')"
try{$hh=[NdpOChain]::Hold($p,$false);$hh.Dispose();'native=ok'}catch{$n=[Runtime.InteropServices.Marshal]::GetLastWin32Error();"native=failed error=$n type=$($_.Exception.GetType().Name) inner=$($_.Exception.InnerException.GetType().Name)"}
Add-Type -TypeDefinition @'
using System;
using Microsoft.Win32.SafeHandles;
using System.Runtime.InteropServices;
public static class NdDiagJ {
[DllImport("kernel32.dll", CharSet=CharSet.Unicode, SetLastError=true)]
static extern SafeFileHandle CreateFileW(string p,uint acc,uint share,IntPtr sa,uint mode,uint flags,IntPtr template);
public static int Native(string p){
 using(var h=CreateFileW(p,128,1,IntPtr.Zero,3,0x02200000,IntPtr.Zero)){
  return h.IsInvalid ? Marshal.GetLastWin32Error() : 0;
 }
}
}
'@
"exact_native_error=$([NdDiagJ]::Native($p))"