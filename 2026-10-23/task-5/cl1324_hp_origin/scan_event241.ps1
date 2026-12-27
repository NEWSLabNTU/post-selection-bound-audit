$ErrorActionPreference='Stop'
$p="$HOME/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl"
Write-Output 'Own visible Codex tool inputs after ordinal 5954 through this scan. Lexical only, includes scanner literals. Subsequent transcript hash and final response excluded.'
foreach($line in [System.IO.File]::ReadLines($p)){
 if($line -notmatch '"ordinal":\s*(\d+)' -or [long]$Matches[1] -le 5954 -or $line -notmatch '"custom_tool_call"'){continue}
 $obj=$line | ConvertFrom-Json -AsHashtable -Depth 100
 if($obj.type -ne 'response_item' -or $obj.payload.type -ne 'custom_tool_call'){continue}
 $q=$obj.payload.input
 $h=[Convert]::ToHexString([System.Security.Cryptography.SHA256]::HashData([Text.Encoding]::UTF8.GetBytes($q)))
 $hits=[regex]::Matches($q,'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b')
 Write-Output "$($obj.ordinal) $h $($hits.Value -join ',') PC sources or arithmetic"
}
Write-Output 'Premises and observed/source pins in records/event241_9691.txt. Interface source mapping in records/event241_fields.tsv. Ancillary local files context only. Existing #9691 L7 only, no remote actions.'
