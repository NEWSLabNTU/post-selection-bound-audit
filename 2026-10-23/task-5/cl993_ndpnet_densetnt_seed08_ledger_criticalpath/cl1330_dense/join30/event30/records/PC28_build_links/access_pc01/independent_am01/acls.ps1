$ErrorActionPreference="Stop"
function Check-Local([string]$label,$a,$b){
  Write-Output "$label observed=$a expected=$b"
  if($a -cne $b){Write-Output "HOLD $label";exit 2}
}
$here=(Get-Item -LiteralPath $PSScriptRoot).Parent
$work=$here.Parent.FullName
$primary=Join-Path $PWD.Path "cl_mainline_coord_resume_20261226/takeover/DENSE241_ACK28_01_INDEPENDENT_AM.md"
Check-Local 'bound release' (Get-FileHash -LiteralPath $primary -Algorithm SHA256).Hash.ToLowerInvariant() 'bde4f8bbbb8ec46ac2babda38cdc2e4dc73535cdc47a2b9532cc278ae8421a26'
$line=Get-Content -LiteralPath $primary -Encoding UTF8|Where-Object {$_ -match "^C1925 \| exec \| "}
$parts=$line -split ' \| '
$wrapper=Join-Path $PWD.Path $parts[2].Substring(3)
Check-Local 'wrapper' (Get-FileHash -LiteralPath $wrapper -Algorithm SHA256).Hash.ToLowerInvariant() $parts[3]
$log=Join-Path (Split-Path -LiteralPath $wrapper) 'ssh_log'
$sid=[System.Security.Principal.SecurityIdentifier]
$me=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
function Test-ParentGuard([string]$label,[string]$path,[bool]$logroot){
  $d=Get-Item -LiteralPath $path -Force
  Check-Local "$label regular directory" ($d.PSIsContainer -and -not ($d.Attributes -band [IO.FileAttributes]::ReparsePoint)) $true
  $acl=Get-Acl -LiteralPath $path
  Check-Local "$label owner" ($acl.GetOwner($sid).Value -eq $me) $true
  $entries=$acl.GetAccessRules($true,$true,$sid)
  $private=$true
  $broad=$false
  foreach($entry in $entries){
    if($entry.IdentityReference.Value -eq $me -or $entry.AccessControlType -ne [Security.AccessControl.AccessControlType]::Allow){continue}
    $kind=switch($entry.IdentityReference.Value){
      'S-1-5-11' {'AuthenticatedUsers'}
      'S-1-1-0' {'Everyone'}
      'S-1-5-32-545' {'Users'}
      'S-1-5-18' {'System'}
      'S-1-5-32-544' {'Admins'}
      'S-1-3-0' {'CreatorOwner'}
      default {'Other'}
    }
    $applies=-not ($entry.PropagationFlags -band [Security.AccessControl.PropagationFlags]::InheritOnly)
    $inherits=[bool]($entry.InheritanceFlags -band [Security.AccessControl.InheritanceFlags]::ContainerInherit)
    $obj=[bool]($entry.InheritanceFlags -band [Security.AccessControl.InheritanceFlags]::ObjectInherit)
    $rights=[long]$entry.FileSystemRights
    $delete=[bool]($rights -band 0x10000)
    $add=[bool]($rights -band 6)
    $r=[bool]($rights -band 1)
    $modify=[bool]($rights -band 0xd0156)
    $denies=@($entries|Where-Object {$_.AccessControlType -eq [Security.AccessControl.AccessControlType]::Deny}).Count
    Write-Output "$label $kind applies=$applies inheritDirectory=$inherits inheritFile=$obj delete=$delete add=$add read=$r modify=$modify denies=$denies"
    if($kind -notin @('CreatorOwner','System','Admins')){
      if(($applies -and ($modify -or (-not $logroot -and $r))) -or (($inherits -or $obj) -and ($r -or $modify))){$private=$false}
      if($kind -in @('AuthenticatedUsers','Everyone','Users') -and (($applies -and ($delete -or $add)) -or ($obj -and $r)) -and !$denies){$broad=$true}
    }
  }
  Check-Local "$label broad unopposed write or inherited read" $broad $false
  Check-Local "$label compatible with original custody" $private $true
}
Test-ParentGuard "custody" $work $false
Test-ParentGuard "records" (Join-Path $work 'records') $false
Test-ParentGuard "logroot" $log $true
Write-Output 'CHECKED parent condition'
