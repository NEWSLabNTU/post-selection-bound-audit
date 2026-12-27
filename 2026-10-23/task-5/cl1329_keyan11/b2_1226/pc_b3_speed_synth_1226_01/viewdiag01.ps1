$ErrorActionPreference='Stop'
$ops=@(97,(1142..1168),(225..246))
foreach ($z in $ops){$z.GetType().FullName; $z -join ','}
$log='C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl'
$rp='op_'+'Addition'
$patt='97+'+'1142..1168+225..246'
Get-Content -LiteralPath $log -Encoding utf8 -Tail 75 | ForEach-Object {
  if ($_.Contains($rp) -or $_.Contains($patt)) {
     $j=ConvertFrom-Json -InputObject $_ -AsHashtable
     if ($j.type -eq 'response_item' -and $j.payload.type -eq 'custom_tool_call_output' -and $j.payload.output.Contains($rp)) { $j.payload.output }
     if ($j.type -eq 'response_item' -and $j.payload.type -eq 'custom_tool_call' -and $j.payload.input.Contains($patt)) { $j.payload.input }
  }
}
