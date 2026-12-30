param([Parameter(Mandatory=$true)][string]$Holder)
$ErrorActionPreference='Stop'
$stage='source'
try{
 if((Get-FileHash -LiteralPath $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 $dirQ=Split-Path $PSScriptRoot
 $pinQ='db94c0e288b9758b755ab072780fad53713abe91292a3c221024fef05378e6df'
 $requestQ=[IO.File]::ReadAllBytes((Join-Path $dirQ 'side_only.sh'))
 function Test-QBytes([byte[]]$value,[string]$pin){
    return ([BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($value)).Replace('-','') -eq $pin)
 }
 . $Holder
 Confirm-Public 'candidate-request' (Test-QBytes $requestQ $pinQ)
 Confirm-Public 'single-change-rejected' (-not (Test-QBytes $requestQ ('0'+$pinQ.Substring(1))))
 $stage='original'
 Invoke-HeldAudit {
    param($original,$previous)
    $localGuard=$null
    $newHandles=[Collections.Generic.List[object]]::new()
    $qs=[Collections.Generic.List[string]]::new()
    try{
      $homeQ=[IO.Path]::GetDirectoryName($previous)
      $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|ND29Q5|side-only'))).Replace('-','').Substring(0,20)
      $domainQ=Join-Path $homeQ $tagQ
      $logQ=Join-Path $domainQ 'ssh_log'
      $copyQ=Join-Path $domainQ 'ssh_log.py'
      $fileQ=Join-Path $domainQ 'side_only.sh'
      $guardQ=Join-Path $domainQ 'exclusive'
      $bindingQ=Join-Path $domainQ 'binding'
      $stage='vacant'
      Confirm-Public 'new-domain-vacant' (-not (Test-Path -LiteralPath $domainQ))
      $aclQ=[Security.AccessControl.DirectorySecurity]::new()
      $aclQ.SetSecurityDescriptorSddlForm("O:$($sid)D:P(A;OICI;FA;;;$sid)")
      $sdQ=$aclQ.GetSecurityDescriptorBinaryForm()
      $stage='create'
      foreach($x in @($domainQ,$logQ)){
        [NdpOChain]::Create($x,$sdQ)
        Confirm-PrivateObject $x $true
        $hq=[NdpOChain]::Hold($x,$true)
        $newHandles.Add($hq)
        $qs.Add([NdpOChain]::Id($hq,$true))
      }
      $localGuard=[IO.File]::Open($guardQ,[IO.FileMode]::CreateNew,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None)
      $qs.Add([NdpOChain]::Id($localGuard.SafeFileHandle,$false))
      Confirm-PrivateObject $guardQ $false
      $stage='wrapper'
      Write-ExclusiveBytes $copyQ ([IO.File]::ReadAllBytes($original))
      Write-ExclusiveBytes $fileQ $requestQ
      foreach($x in @($copyQ,$fileQ)){
        Confirm-PrivateObject $x $false
        $hq=[NdpOChain]::Hold($x,$false)
        $newHandles.Add($hq)
        $qs.Add([NdpOChain]::Id($hq,$false))
      }
      Confirm-Public 'distinct' ((($qs|Sort-Object -Unique).Count -eq 5) -and @($qs|Where-Object {$ids.Contains($_)}).Count -eq 0)
      Confirm-Public 'wrapper-byte-match' ((Get-FileHash -LiteralPath $copyQ).Hash -eq 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
      Confirm-Public 'request-byte-match' ((Get-FileHash -LiteralPath $fileQ).Hash -eq $pinQ)
      $stage='binding'
      $chainQ=[Text.Encoding]::UTF8.GetBytes((@($ids)+@($qs)) -join [char]10)
      Write-ExclusiveBytes $bindingQ $chainQ
      Confirm-PrivateObject $bindingQ $false
      Confirm-Public 'saved-binding' ((Get-FileHash -LiteralPath $bindingQ).Hash -eq [BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash($chainQ)).Replace('-',''))
      $iQ=0
      foreach($x in @($domainQ,$logQ,$copyQ,$fileQ)){
        $dirFlag=$iQ -lt 2
        $hq=[NdpOChain]::Hold($x,$dirFlag)
        try{Confirm-Public 'handle-stable' ([NdpOChain]::Id($hq,$dirFlag) -ceq $qs[@(0,1,3,4)[$iQ]])}finally{$hq.Dispose()}
        $iQ++
      }
      Confirm-Public 'new-exclusive' (!$localGuard.SafeFileHandle.IsInvalid)
      Confirm-Public 'empty-log' ([IO.Directory]::GetFileSystemEntries($logQ).Length -eq 0)
    }finally{
      foreach($hq in $newHandles){$hq.Dispose()}
      if($null -ne $localGuard){$localGuard.Dispose()}
    }
 }
 'RESULT: PASS'
}catch{
 Write-Output "STOP stage=$stage line=$($_.InvocationInfo.ScriptLineNumber) type=$($_.Exception.GetType().Name)"
 exit 1
}
