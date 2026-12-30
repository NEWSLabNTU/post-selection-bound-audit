param([Parameter(Mandatory=$true)][string]$Holder)
$ErrorActionPreference='Stop'
$stage='source'
try{
 if((Get-FileHash -LiteralPath $Holder).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'holder'}
 $pinQ='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
 . $Holder
 $stage='original'
 Invoke-HeldAudit {
    param($original,$previous)
    $localGuard=$null
    $newHandles=[Collections.Generic.List[object]]::new()
    $qs=[Collections.Generic.List[string]]::new()
    try{
      $homeQ=[IO.Path]::GetDirectoryName($previous)
      $tagQ=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT07|control-supervise'))).Replace('-','').Substring(0,20)
      $domainQ=Join-Path $homeQ $tagQ
      $logQ=Join-Path $domainQ 'ssh_log'
      $copyQ=Join-Path $domainQ 'ssh_log.py'
      $fileQ=Join-Path $domainQ 'scope.txt'
      $guardQ=Join-Path $domainQ 'exclusive'
      $bindingQ=Join-Path $domainQ 'binding'
      $oldTag=[BitConverter]::ToString([Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($sid+'|P12_ND_29Q_AUDIT06|control-supervise'))).Replace('-','').Substring(0,20)
      $prior=Join-Path $homeQ $oldTag
      Confirm-Public 'different' ($prior -ine $domainQ)
      Confirm-PrivateObject $prior $true
      $old=[NdpOChain]::Hold($prior,$true)
      $newHandles.Add($old)
      [void][NdpOChain]::Id($old,$true)
      $oldLock=Join-Path $prior 'exclusive'
      Confirm-PrivateObject $oldLock $false
      $oldHeld=[IO.File]::Open($oldLock,'Open','ReadWrite','None')
      $newHandles.Add($oldHeld)
      [void][NdpOChain]::Id($oldHeld.SafeFileHandle,$false)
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
      Write-ExclusiveBytes $fileQ ([Text.Encoding]::ASCII.GetBytes('NDPNet|control-supervise|P12_ND_29Q07|P12_ND_29Q_AUDIT07|1'))
      foreach($x in @($copyQ,$fileQ)){
        Confirm-PrivateObject $x $false
        $hq=[NdpOChain]::Hold($x,$false)
        $newHandles.Add($hq)
        $qs.Add([NdpOChain]::Id($hq,$false))
      }
      Confirm-Public 'distinct' ((($qs|Sort-Object -Unique).Count -eq 5) -and @($qs|Where-Object {$ids.Contains($_)}).Count -eq 0)
      Confirm-Public 'wrapper-byte-match' ((Get-FileHash -LiteralPath $copyQ).Hash -eq 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
      Confirm-Public 'changed-pin-rejected' ((Get-FileHash -LiteralPath $copyQ).Hash -ne ('0'+$pinQ.Substring(1)))
      Confirm-Public 'current-scope' ([IO.File]::ReadAllText($fileQ) -ceq 'NDPNet|control-supervise|P12_ND_29Q07|P12_ND_29Q_AUDIT07|1')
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
      $stage='reuse'
      foreach($leaf in 'mapped_29q06.json','two_original_29q06.json','ACCESS_Q.md','CLAIMS_ACCESS_Q.txt','ACCESS_Q8.md','CLAIMS_ACCESS_Q8.txt'){
        $srcH=Join-Path $prior $leaf
        $dstH=Join-Path $domainQ $leaf
        Confirm-PrivateObject $srcH $false
        $sourceHandle=[NdpOChain]::Hold($srcH,$false)
        $newHandles.Add($sourceHandle)
        [void][NdpOChain]::Id($sourceHandle,$false)
        Write-ExclusiveBytes $dstH ([IO.File]::ReadAllBytes($srcH))
        Confirm-PrivateObject $dstH $false
        Confirm-Public 'unchanged' ((Get-FileHash -LiteralPath $srcH).Hash -ceq (Get-FileHash -LiteralPath $dstH).Hash)
      }
      Confirm-Chain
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
