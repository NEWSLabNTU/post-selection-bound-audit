# CL1321 static WF delta only. No candidate imports, tests, site or custody access.
$ErrorActionPreference='Stop'
$root='cl1321_keyan10/candidate'
$prior='cl1320_keyan10'
function Compare-WfStatic([string]$name,[string]$seen,[string]$expected){
    Write-Output "$name observed $seen expected $expected"
    if($seen -cne $expected){throw "HOLD $name"}
}
function Get-WfPin([string]$path){
    (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant()
}
function Get-WfCodePin($code){
    [string[]]$keys=$code.Keys
    [Array]::Sort($keys,[StringComparer]::Ordinal)
    $items=foreach($key in $keys){
        if($key -cnotmatch '^[a-zA-Z0-9_/.]+$' -or $code[$key] -cnotmatch '^[0-9a-f]{64}$'){throw 'invalid map'}
        '"'+$key+'":"'+$code[$key]+'"'
    }
    $raw=[Text.Encoding]::UTF8.GetBytes('{'+($items -join ',')+'}'+[char]10)
    [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($raw)).ToLowerInvariant()
}
Compare-WfStatic 'manifest' (Get-WfPin "$root/MANIFEST.sha256") '4db96ac07e6ddbfda6ec2578ce757c0287efd763953f6c11e113afbf45f840e0'
$selected=@{}
foreach($line in Get-Content "$root/MANIFEST.sha256"){
    $pin,$rel=$line -split '  ',2
    if($rel -cmatch '^(wf/|common/gain20.py$)'){
        if($selected.ContainsKey($rel)){throw 'duplicate manifest member'}
        $selected[$rel]=$pin
        Compare-WfStatic $rel (Get-WfPin "$root/$rel") $pin
    }
}
Compare-WfStatic 'selected count' $selected.Count 6
$basepath="$prior/WF20_CANDIDATE.json"
Compare-WfStatic 'base' (Get-WfPin $basepath) 'cb5682e289a907dfe9d969aeec47430848a2f7a924a81428b503651277a7942d'
$a=Get-Content $basepath -Raw|ConvertFrom-Json -AsHashtable
$b=Get-Content "$root/wf/WF21.json" -Raw|ConvertFrom-Json -AsHashtable
Compare-WfStatic 'base link' $b.base (Get-WfPin $basepath)
Compare-WfStatic 'layout link' $b.layout $selected['wf/LAYOUT21.tsv']
Compare-WfStatic 'old layout' (Get-WfPin "$prior/supplement/WF_LAYOUT.tsv") $a.layout
Compare-WfStatic 'old code' (Get-WfCodePin $a.code) $b.original_code
Compare-WfStatic 'base code pin' $a.plan_code $b.original_code
Compare-WfStatic 'closed' ($b.authority -eq $false -and $b.release -eq $false -and $null -eq $b.A -and $null -eq $b.B -and $null -eq $b.O_receipts) True
$old=Get-Content "$prior/supplement/WF_LAYOUT.tsv"
$new=Get-Content "$root/wf/LAYOUT21.tsv"
Compare-WfStatic 'rows' "$($old.Count),$($new.Count)" '84,85'
$names=[Collections.Generic.HashSet[string]]::new([StringComparer]::Ordinal)
for($i=0;$i -lt $new.Count;$i++){
    $h,$key,$source=$new[$i].Split([char]9)
    if(!$names.Add($key)){throw 'duplicate layout key'}
    if($key -ceq 'wf16/output.py' -or $key -ceq 'wf16/tables21.py'){
        $local=$key.Replace('wf16/','wf/')
        Compare-WfStatic $key $source "$root/$local"
        Compare-WfStatic $key $h $selected[$local]
        if($key -ceq 'wf16/output.py'){Compare-WfStatic 'replace' $old[$i].Split([char]9)[1] $key}
        else{Compare-WfStatic 'append' $i 84}
    }elseif($new[$i] -cne $old[$i]){throw "unexpected layout change $key"}
    if($key.StartsWith('wf16/') -and $b.code[$key] -cne $h){throw "deployment pin $key"}
}
Compare-WfStatic 'review only' @($names|Where-Object { $_.StartsWith('review_only/') }).Count 7
Compare-WfStatic 'runtime only' @($names|Where-Object { $_.StartsWith('wf16/') }).Count 78
Compare-WfStatic 'counts' "$($b.runtime_files),$($b.review_only),$($b.administrative_references)" '78,7,3'
$map=$a.code
$map['wf16/output.py']=$selected['wf/output.py']
$map['wf16/tables21.py']=$selected['wf/tables21.py']
Compare-WfStatic 'old gain equals common' $map['wf16/gain20.py'] $selected['common/gain20.py']
Compare-WfStatic 'original gain bytes' (Get-WfPin "$prior/supplement/gain20.py") $selected['common/gain20.py']
Compare-WfStatic 'expected map' (Get-WfCodePin $map) $b.plan_code
Compare-WfStatic 'supplied map' (Get-WfCodePin $b.code) $b.plan_code
Compare-WfStatic 'deployed count' $b.code.Count 81
foreach($row in $new){
    $h,$key,$source=$row.Split([char]9)
    if($key -cin @('wf16/parent.py','wf16/same_pass.py','wf16/receipt.py','wf16/supervisor.py','wf16/readers39/joint.py','wf16/readers39/dual.py')){
        Compare-WfStatic $key (Get-WfPin $source) $h
    }
}
$before=Get-Content "$prior/supplement/output.py"
$after=Get-Content "$root/wf/output.py"
$patch=Get-Content "$root/wf/call.diff"
$rebuilt=@($before[0..132])
$cursor=133
foreach($line in $patch[3..($patch.Count-1)]){
    $prefix=$line[0]
    if($prefix -ne '+'){
        if($line.Substring(1) -cne $before[$cursor]){throw "diff context $cursor"}
        $cursor++
    }
    if($prefix -ne '-'){$rebuilt+=$line.Substring(1)}
}
if($cursor -lt $before.Count){$rebuilt+=$before[$cursor..($before.Count-1)]}
Compare-WfStatic 'exact output lines after diff' (($rebuilt -join [char]10) -ceq ($after -join [char]10)) True
Write-Output 'PC static delta only. No execution, approval or release.'
