# PS 7. Exactly one private desktop worker. Requires independent permission and the original exclusive slot.
param([Parameter(Mandatory)][ValidateSet('Fixture','Once')][string]$Mode,[Parameter(Mandatory)][string]$ReviewedSha)
$ErrorActionPreference='Stop'
Set-StrictMode -Version Latest
$dir=$PSScriptRoot
$python='C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
$en=[Text.Encoding]::ASCII
$phase='inputs'
function Compute-LocalDigest([byte[]]$Buffer) {
    return [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($Buffer)).ToLowerInvariant()
}
function Write-ExclusivePublicFile([string]$Name,[byte[]]$Buffer) {
    $stream=[IO.File]::Open($Name,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
    try { $stream.Write($Buffer,0,$Buffer.Length);$stream.Flush($true) } finally { $stream.Dispose() }
}
function Check-OwnerCondition([bool]$IsGood,[string]$Label) {
    if($Mode -ceq 'Fixture'){ Write-Host "$Label observed $IsGood expected True" }
    if(-not $IsGood){ throw 'check' }
}
function Read-OwnerBox([string]$Wire,$Private) {
    if($Wire -cnotmatch '\ADONOR_V1 OK rows=1 sha_match=yes box=([0-9a-f]{768})\n\z'){throw 'format'}
    $cipher=[Convert]::FromHexString($Matches[1])
    $plain=$Private.Decrypt($cipher,[Security.Cryptography.RSAEncryptionPadding]::OaepSHA256)
    try {
        if($plain.Length -ne 256){throw 'length'}
        $packet=$en.GetString($plain)
        if($packet -cnotmatch '\AT5-DONOR-v1\x00(diff=[0-9e.,NA+\-]+ A95=[0-9e.,NA+\-]+)\x00+\z'){throw 'framing'}
        return $Matches[1]
    } finally { [Array]::Clear($plain,0,$plain.Length) }
}
function Start-OwnerChild([string]$Name,[string]$Arg) {
    $si=[Diagnostics.ProcessStartInfo]::new()
    $si.FileName=$python
    foreach($part in @('-I','-B','-X','utf8',(Join-Path $dir $Name),$Arg)){ $si.ArgumentList.Add($part) }
    $si.UseShellExecute=$false
    $si.CreateNoWindow=$true
    $si.RedirectStandardInput=$true
    $si.RedirectStandardOutput=$true
    $si.RedirectStandardError=$true
    return [Diagnostics.Process]::Start($si)
}
function Send-OwnerBytes($Proc,[byte[]]$Buffer) {
    try {
        $Proc.StandardInput.BaseStream.Write($Buffer,0,$Buffer.Length)
        $Proc.StandardInput.BaseStream.Flush()
    } finally { [Array]::Clear($Buffer,0,$Buffer.Length) }
}
function Receive-StartMarker($Proc) {
    $signal=$Proc.StandardOutput.ReadLineAsync()
    if(-not $signal.Wait(20000)){throw 'wait'}
    return $signal.Result
}
$viewer=$null
$jobProc=$null
$key=$null
$retrieved=$false
try {
    Check-OwnerCondition ((Compute-LocalDigest ([IO.File]::ReadAllBytes($PSCommandPath))) -ceq $ReviewedSha) 'reviewed_self'
    $pins=@{
        'row241.py'='db13910ba8bcaa6994c7796a8594d521930ed0ecd0a02a027225d5d3ccee9906'
        'request.sh.in'='dfba735f9045777296f77e81d3420174291b8bc3eb662aad274249c7927368b3'
        'synthetic.py'='6d546c1294dfed0e8a9d8890e880df274070b58d9e3e178ec0b10b6ab91494e7'
        'transfer_zero.py'='04ff2cb32110c13cee3e6b2ae877b1f581eadc54443bcff2bce19381803f6700'
        'bridge_r2.py'='9a3e90f0d974ef496142c5b61ebe04c9778bcc5d95a3b2ddf91add51132097bd'
        'display_r2.py'='4cd79de2c501512a8a0c56ff575649fc8ce5a0bbf6c835da7973e7b9bd92512c'
        'synthetic_r2.py'='d99f35a5b6e124a8031a6cb69cfc606da6849cb01cce3f8b0cbb45dfc840abf1'
    }
    foreach($fileName in $pins.Keys) {
        Check-OwnerCondition ((Compute-LocalDigest ([IO.File]::ReadAllBytes((Join-Path $dir $fileName)))) -ceq $pins[$fileName]) $fileName
    }
    if($Mode -ceq 'Fixture') {
        $viewName='synthetic_r2.py';$viewFlag='--mask'
        $runner='synthetic_r2.py';$taskFlag='--box'
    } elseif($Mode -ceq 'Once') {
        if(-not [Environment]::UserInteractive -or [Environment]::UserName -cne '12254'){throw 'session'}
        foreach($leaf in @('request.sh','records/received_r2.json','records/attempt_r2.txt')){
            if(Test-Path -LiteralPath (Join-Path $dir $leaf)){throw 'occupied'}
        }
        $viewName='display_r2.py';$viewFlag='--owner-display'
        $runner='bridge_r2.py';$taskFlag='--released-owner-pipe'
    } else {throw 'mode'}
    $phase='ready'
    $viewer=Start-OwnerChild $viewName $viewFlag
    $viewErr=$viewer.StandardError.ReadToEndAsync()
    Check-OwnerCondition ((Receive-StartMarker $viewer) -ceq 'READY') 'hidden_preflight'
    if($Mode -ceq 'Once'){
        Write-ExclusivePublicFile (Join-Path $dir 'records/attempt_r2.txt') ($en.GetBytes($ReviewedSha))
    }
    $phase='key'
    $key=[Security.Cryptography.RSA]::Create(3072)
    $public=$key.ExportSubjectPublicKeyInfo()
    Check-OwnerCondition ($public.Length -eq 422) 'public_length'
    $hex=[Convert]::ToHexString($public).ToLowerInvariant()
    $text=[IO.File]::ReadAllText((Join-Path $dir 'request.sh.in'))
    $expected=Compute-LocalDigest ($en.GetBytes($text.Replace('__PUBLIC_DER_HEX__',$hex)))
    $phase='wrapper'
    $jobProc=Start-OwnerChild $runner $taskFlag
    $so=$jobProc.StandardOutput.ReadToEndAsync()
    $se=$jobProc.StandardError.ReadToEndAsync()
    Send-OwnerBytes $jobProc ($en.GetBytes($hex))
    $jobProc.StandardInput.Close()
    $jobProc.WaitForExit()
    Check-OwnerCondition ($jobProc.ExitCode -eq 0 -and $se.Result.Length -eq 0) 'audited_exit'
    $phase='receipt'
    $buf=$so.Result
    $idx=$buf.IndexOf([char]10)
    if($idx -le 0){throw 'admin'}
    $header=$buf.Substring(0,$idx)
    $wire=$buf.Substring($idx+1)
    $meta=$header | ConvertFrom-Json
    Check-OwnerCondition ((($meta.PSObject.Properties.Name | Sort-Object) -join ',') -ceq 'end,host,meta_sha256,n,rc,request_sha256,rows,sha_match,start,stdout_sha256') 'admin_scope'
    Check-OwnerCondition ($meta.host -ceq '10.4.42.241' -and $meta.n -is [long] -and $meta.n -gt 0 -and
        $meta.rc -is [long] -and $meta.rc -eq 0 -and $meta.rows -eq 1 -and $meta.sha_match -eq $true -and
        $meta.request_sha256 -ceq $expected -and $meta.meta_sha256 -cmatch '\A[0-9a-f]{64}\z' -and
        $meta.stdout_sha256 -ceq (Compute-LocalDigest ($en.GetBytes($wire))) -and
        $wire -cmatch '\ADONOR_V1 OK rows=1 sha_match=yes box=[0-9a-f]{768}\n\z') 'matching_request_and_record'
    if($Mode -ceq 'Once'){
        Write-ExclusivePublicFile (Join-Path $dir 'records/received_r2.json') ($en.GetBytes($header))
        Write-Host 'RETRIEVED rows=1 sha_match=yes; station returned; viewing separate'
    }
    $retrieved=$true
    $phase='masked'
    if($viewer.HasExited){throw 'view'}
    Send-OwnerBytes $viewer ($en.GetBytes('MASK'+[char]10))
    Check-OwnerCondition ((Receive-StartMarker $viewer) -ceq 'MASKED') 'masked_after_return'
    # No timeout for the owner. There is no live station process or input request here.
    $state=$viewer.StandardOutput.ReadLine()
    if($state -ceq 'REVEAL'){
        $phase='view'
        $answer=Read-OwnerBox $wire $key
        $key.Dispose();$key=$null
        Send-OwnerBytes $viewer ($en.GetBytes($answer))
        $answer=$null
        $viewer.StandardInput.Close()
        Check-OwnerCondition ($viewer.StandardOutput.ReadLine() -ceq 'DRAWN') 'synthetic_or_authorized_draw'
        $state=$viewer.StandardOutput.ReadLine()
    } elseif($Mode -ceq 'Fixture') {throw 'fixture'}
    if($null -ne $key){$key.Dispose();$key=$null}
    $phase='close'
    Check-OwnerCondition ($state -ceq 'CLOSED') 'viewer_end'
    $viewer.WaitForExit()
    Check-OwnerCondition ($viewer.ExitCode -eq 0 -and $viewErr.Result.Length -eq 0 -and
       $viewer.StandardOutput.ReadToEnd().Length -eq 0) 'private_exit'
    if($Mode -ceq 'Fixture'){Write-Host 'PASS synthetic automatic pipes; no live call or GUI'}
    else{Write-Host 'CLOSED. No personal receipt inferred.'}
} catch {
    Write-Host "STOP phase=$phase retrieved=$retrieved"
    exit 1
} finally {
    if($null -ne $key){$key.Dispose()}
    foreach($child in @($jobProc,$viewer)){
        if($null -ne $child){
            try{$child.StandardInput.Close()}catch{}
            $child.Dispose()
        }
    }
}
