$ErrorActionPreference='Stop'
$s="$HOME\.codex\sessions\2026\12\13\rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl";
$j=0
$count=0
$hits=0
$first=3351
$activity=Join-Path $PSScriptRoot 'records\commands.jsonl'
"BEGIN $(Get-Date -Format o)"
"Source $(Split-Path -Leaf $s) | PowerShell [IO.File]::ReadLines once | requested lines 3351 through end at read"
'Expected readable through current dispatch. If occupied, stop without retry. Tool input lexical scan only, no execution of captured input.'
try {
    foreach($l in [IO.File]::ReadLines($s)){
        $j++
        if($j -lt $first -or $l -notmatch '"type":"response_item"'){continue}
        $row=$l | ConvertFrom-Json
        $a=$row.payload
        if($j -eq $first){"FROM $j $($row.timestamp)"}
        if($a.type -notin 'custom_tool_call','function_call'){continue}
        $txt=if($a.type -eq 'custom_tool_call'){[string]$a.input}else{[string]$a.arguments}
        $tokens=[regex]::Matches($txt,'(?i)(?<![\w.-])(?:rm|rmdir|del|erase|move|mv|Remove-Item|Move-Item|Clear-Content|kill|Stop-Process|taskkill|ssh|scp|rsync|sudo|chmod|chown|truncate|Set-Content|Out-File|WriteAllText|Add-Content|New-Item|tee-object|>>?)(?![\w.-])')
        $terms=@($tokens | ForEach-Object {$_.Value} | Select-Object -Unique)
        if($terms.Count){$hits++}
        $count++
        [ordered]@{line=$j;utc=$row.timestamp;name=$a.name;tokens=$terms;input=$txt} | ConvertTo-Json -Compress -Depth 4 | Add-Content -LiteralPath $activity -Encoding utf8NoBOM
        "$j $($row.timestamp) $($a.name) review=$($terms -join ',')"
    }
} catch {
    $_ | Out-String -Width 400
    $_.Exception.ToString()
    "STOP $(Get-Date -Format o) | lines obtained=$j | tool calls recorded=$count | no retry, no PASS"
    "Uncovered from $([Math]::Max($first,$j+1)) to current end, all later calls and dynamically expanded commands."
    exit 1
}
"END $(Get-Date -Format o) | last line=$j | tool calls=$count | lexical candidates=$hits"
'Excludes private model fields, outputs, runtime expansion, earlier lines and any later activity. Review lexical candidates manually.'
