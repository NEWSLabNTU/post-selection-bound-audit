# PowerShell 7, foreground only for the future owner. No SSH call in this file.
param([Parameter(Mandatory)][ValidateSet('Fixture','Attended')][string]$Mode)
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
function Invoke-LocalChild([string]$Name,[string]$Arg,[string]$InputLine) {
    $si=[Diagnostics.ProcessStartInfo]::new()
    $si.FileName=$python
    foreach($item in @('-I','-B','-X','utf8',(Join-Path $dir $Name),$Arg)){ $si.ArgumentList.Add($item) }
    $si.UseShellExecute=$false
    $si.CreateNoWindow=$true
    $si.RedirectStandardInput=$true
    $si.RedirectStandardOutput=$true
    $si.RedirectStandardError=$true
    $child=[Diagnostics.Process]::Start($si)
    try {
        $so=$child.StandardOutput.ReadToEndAsync()
        $se=$child.StandardError.ReadToEndAsync()
        if($InputLine.Length -gt 0) {
            $buf=$en.GetBytes($InputLine)
            try { $child.StandardInput.BaseStream.Write($buf,0,$buf.Length) } finally { [Array]::Clear($buf,0,$buf.Length) }
        }
        $child.StandardInput.Close()
        $child.WaitForExit()
        if($child.ExitCode -ne 0 -or $se.Result.Length -gt 0){throw 'child'}
        return $so.Result
    } finally { $child.Dispose() }
}
function Check-CustodyRecord($Meta,[string]$Seq,[string]$RequestSha,[byte[]]$Stdout,[byte[]]$Stderr) {
    if($Meta.host -cne '10.4.42.241' -or "$($Meta.n)" -cne $Seq -or $Meta.rc -isnot [long] -or $Meta.rc -ne 0){throw 'status'}
    if($Meta.request_sha256 -cne $RequestSha -or $Meta.stdout_sha256 -cne (Compute-LocalDigest $Stdout) -or
       $Stderr.Length -ne 0 -or $Meta.stderr_sha256 -cne (Compute-LocalDigest $Stderr)){throw 'binding'}
}
$key=$null
try {
    $pins=@{'row241.py'='db13910ba8bcaa6994c7796a8594d521930ed0ecd0a02a027225d5d3ccee9906';'request.sh.in'='dfba735f9045777296f77e81d3420174291b8bc3eb662aad274249c7927368b3';'display.py'='ad5cf6183ebeef04031490dcd260b430d792d6b2f40c45e396a4a3a8dcd7a2c8';'synthetic.py'='6d546c1294dfed0e8a9d8890e880df274070b58d9e3e178ec0b10b6ab91494e7'}
    foreach($n in $pins.Keys){
        Check-OwnerCondition ((Compute-LocalDigest ([IO.File]::ReadAllBytes((Join-Path $dir $n)))) -ceq $pins[$n]) $n
    }
    if($Mode -ceq 'Attended'){
        if(-not [Environment]::UserInteractive -or [Console]::IsInputRedirected -or [Console]::IsOutputRedirected -or
           (Read-Host 'Attended owner desktop only, no capture. Type OWNER when ready') -cne 'OWNER'){throw 'attendance'}
        if((Invoke-LocalChild 'display.py' '--ready' '') -ne ''){throw 'viewer'}
    }
    $phase='public'
    $key=[Security.Cryptography.RSA]::Create(3072)
    $public=$key.ExportSubjectPublicKeyInfo()
    Check-OwnerCondition ($public.Length -eq 422) 'public_length'
    $text=[IO.File]::ReadAllText((Join-Path $dir 'request.sh.in'))
    $text=$text.Replace('__PUBLIC_DER_HEX__',[Convert]::ToHexString($public).ToLowerInvariant())
    $request=$en.GetBytes($text)
    $requestSha=Compute-LocalDigest $request
    $empty=[byte[]]::new(0)
    if($Mode -ceq 'Fixture'){
        Write-ExclusivePublicFile (Join-Path $dir 'records/fixture_public.der') $public
        $phase='mock'
        $wire=(Invoke-LocalChild 'synthetic.py' '--fixture-box' '').Replace("`r`n","`n")
        $got=$en.GetBytes($wire)
        $meta=@{n=12;host='10.4.42.241';rc=0;request_sha256=$requestSha;stdout_sha256=(Compute-LocalDigest $got);stderr_sha256=(Compute-LocalDigest $empty)} | ConvertTo-Json | ConvertFrom-Json
        Check-CustodyRecord $meta '12' $requestSha $got $empty
        Check-OwnerCondition ($wire -cmatch '\ADONOR_V1 OK rows=1 sha_match=yes box=[0-9a-f]{768}\n\z') 'only_fixed_record'
        $answer=Read-OwnerBox $wire $key
        Check-OwnerCondition ($answer -ceq 'diff=-7.1250e-05 A95=-2.00,4.500') 'exact_original_text'
        $tampered=$got.Clone()
        $tampered[100]=if($tampered[100] -eq 97){98}else{97}
        $declined=$false
        try { $null=Read-OwnerBox ($en.GetString($tampered)) $key } catch { $declined=$true }
        Check-OwnerCondition $declined 'reject_tamper'
        foreach($name in @('rc','request_sha256','stdout_sha256','host','n')){
            $wrong=$meta.PSObject.Copy()
            $wrong.$name='bad'
            $declined=$false
            try { Check-CustodyRecord $wrong '12' $requestSha $got $empty } catch { $declined=$true }
            Check-OwnerCondition $declined ('reject_'+$name)
        }
        $declined=$false
        try { Check-CustodyRecord $meta '12' $requestSha $got ([byte[]]@(65)) } catch { $declined=$true }
        Check-OwnerCondition $declined 'reject_stderr'
        Write-Host 'PASS synthetic only; no station, no viewer'
    } elseif($Mode -ceq 'Attended'){
        # Separate approval and an authenticated owner-only desktop are external preconditions.
        # The operator must independently approve this exact public request before using the original logger.
        Write-ExclusivePublicFile (Join-Path $dir 'request.sh') $request
        Write-Host "Review this request before any dispatch: $requestSha"
        $phase='receipt'
        $seq=Read-Host 'Verified SSH administrative number (one entry)'
        $expected=Read-Host 'Independently verified meta SHA256 (one entry)'
        if($seq -cnotmatch '\A[1-9][0-9]{3,8}\z' -or $expected -cnotmatch '\A[0-9a-f]{64}\z'){throw 'admin'}
        $root=[IO.Path]::GetFullPath((Join-Path $dir '../../..'))
        $entry=Join-Path $root "cl131_post_seed2_tools/phase_b/ssh_log/${seq}_10.4.42.241"
        $metaBytes=[IO.File]::ReadAllBytes((Join-Path $entry 'meta.json'))
        if((Compute-LocalDigest $metaBytes) -cne $expected){throw 'meta'}
        $meta=$en.GetString($metaBytes)|ConvertFrom-Json
        if($meta.request_sha256 -cne $requestSha){throw 'order'}
        $got=[IO.File]::ReadAllBytes((Join-Path $entry 'stdout.txt'))
        $err=[IO.File]::ReadAllBytes((Join-Path $entry 'stderr.txt'))
        Check-CustodyRecord $meta $seq $requestSha $got $err
        $phase='delivery'
        $answer=Read-OwnerBox ($en.GetString($got)) $key
        if((Invoke-LocalChild 'display.py' '--show-once' $answer) -ne ''){throw 'view'}
        Write-Host 'Viewer closed. Owner receipt not inferred.'
    } else {throw 'mode'}
} catch {
    Write-Host "STOP $phase"
    exit 1
} finally {
    if($null -ne $key){ $key.Dispose() }
}
