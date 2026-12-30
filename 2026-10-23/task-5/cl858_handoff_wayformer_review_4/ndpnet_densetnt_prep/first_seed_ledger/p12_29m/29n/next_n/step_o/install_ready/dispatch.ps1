# Dot-source only in a fresh trusted PowerShell. No default action, ticket or dispatch.
$ErrorActionPreference='Stop'
$pkgRoot=$PSScriptRoot
$protectedScript=Join-Path (Split-Path $pkgRoot) 'preflight\hold.ps1'
if((Get-FileHash -LiteralPath $protectedScript).Hash -ne '86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'){throw 'hold'}
. $protectedScript
function Invoke-NdInstall {
 [CmdletBinding()]
 param([string]$OrderName,[string]$OrderSha,[string]$ReceiptSha,[switch]$Issue)
 $py=(Get-Command python -CommandType Application|Select-Object -First 1).Source
 $entry=Join-Path $pkgRoot 'local_bound.py'
 $requestPin='994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374'
 $wrapperPin='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
 $binding=@('NDPNet','install55','ND29O-SW01','ND29O-local',1,$requestPin,$wrapperPin,'10.4.42.241',180)
 function Confirm-Stage($operation,$status){
   if((Get-FileHash -LiteralPath $entry).Hash -ne '786ec4a82874e1c4f0b8a6618be071fd97531c98881578343de109059a55f30c'){throw 'local'}
   $inputJson=ConvertTo-Json -InputObject @($operation,$instance,$domain,$scriptPath,$binding,$status) -Depth 4 -Compress
   $inputJson | & $py -I -B -X utf8 $entry *> $null
   if($LASTEXITCODE -ne 0){throw 'stage'}
 }
 Invoke-HeldAudit {
   param($instance,$domain)
   $scriptPath=Join-Path (Split-Path $instance) 'install55.sh'

   $requestHandle=[NdpOChain]::Hold($scriptPath,$false)
   try{
    $id0=[NdpOChain]::Id($requestHandle,$false)
    Confirm-PrivateObject $scriptPath $false
    Confirm-Stage 'before' $null
    Confirm-Public 'slot-0001-free' ([IO.Directory]::GetFileSystemEntries($domain).Length -eq 0)
    Confirm-Public 'request-exact' ((Get-FileHash -LiteralPath $scriptPath).Hash -eq $requestPin)
    $auditRoot=Split-Path $instance
    $annex=Join-Path $auditRoot 'ACCESS_ND.md'
    $ack=Join-Path $auditRoot 'CLAIMS_ACCESS_ND.txt'
    $marker=Join-Path $auditRoot 'ND29O-SW01.consumed'
    if(Test-Path -LiteralPath $marker){throw 'spent'}
    Confirm-PrivateObject $annex $false
    Confirm-PrivateObject $ack $false
    $r0=Get-Content -LiteralPath $ack
    $annexSha=(Get-FileHash -LiteralPath $annex).Hash.ToLower()
    $program=(Get-FileHash -LiteralPath (Join-Path $pkgRoot 'dispatch.ps1')).Hash.ToLower()
    if($r0[-1] -cne 'RESULT: PASS' -or $r0[1] -cne "draft sha256 after fill: $annexSha" -or
        !(Select-String -LiteralPath $annex -SimpleMatch "dispatch.ps1 | $program")){throw 'access'}
    if($Issue){
     $auth=Join-Path $pkgRoot 'order.py'
     if((Get-FileHash $auth).Hash -ne '9a29223de38ebb38530cb947f4e38e4b999f6aaa305bc832eeb96b033b1463cf'){throw 'authority-code'}
     $proof=ConvertTo-Json -InputObject @($OrderName,$OrderSha,$ReceiptSha) -Compress
     $until=$proof | & $py -I -B -X utf8 $auth
     if($LASTEXITCODE -ne 0 -or $until -notmatch '^\d+ -I -B -X utf8 $instance '10.4.42.241' --script $scriptPath --timeout 180 *> $null
     $exited=$LASTEXITCODE
     Confirm-Stage 'after' $exited
     Confirm-Public 'post-identity' ([NdpOChain]::Id($requestHandle,$false) -ceq $id0)
     Confirm-Public 'request-after' ((Get-FileHash -LiteralPath $scriptPath).Hash -eq $requestPin)
     Confirm-Public 'wrapper-after' ((Get-FileHash -LiteralPath $instance).Hash -eq $wrapperPin)
    }
   }finally{$requestHandle.Dispose()}
 }
}){throw 'authority'}
     Confirm-Stage 'before' $null
     Confirm-Chain
     $record=ConvertTo-Json -InputObject @($binding,$OrderName,$OrderSha,$ReceiptSha,$annexSha,$program) -Depth 4 -Compress
     Write-ExclusiveBytes $marker ([Text.Encoding]::UTF8.GetBytes($record))
     if([DateTimeOffset]::UtcNow.ToUnixTimeSeconds() -ge [long]$until){throw 'expired'}
     & $py -I -B -X utf8 $instance '10.4.42.241' --script $scriptPath --timeout 180 *> $null
     $exited=$LASTEXITCODE
     Confirm-Stage 'after' $exited
     Confirm-Public 'post-identity' ([NdpOChain]::Id($requestHandle,$false) -ceq $id0)
     Confirm-Public 'request-after' ((Get-FileHash -LiteralPath $scriptPath).Hash -eq $requestPin)
     Confirm-Public 'wrapper-after' ((Get-FileHash -LiteralPath $instance).Hash -eq $wrapperPin)
    }
   }finally{$requestHandle.Dispose()}
 }
}
