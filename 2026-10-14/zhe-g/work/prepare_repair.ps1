$ErrorActionPreference='Stop'
$taskRoot='C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\h_run_v1'
$taskNew=Join-Path $taskRoot 'analysis_code_r2'
if(Test-Path -LiteralPath $taskNew) { throw 'Repair copy already exists' }
New-Item -ItemType Directory -Path $taskNew | Out-Null
foreach($taskName in @('analyze.py','hstats.py','hrecords.py','test_hstats.py')) {
    Copy-Item -LiteralPath (Join-Path (Join-Path $taskRoot 'analysis_code') $taskName) -Destination (Join-Path $taskNew $taskName)
}
$taskOriginal=[IO.File]::ReadAllText((Join-Path $taskNew 'analyze.py'))
$taskInsert=[IO.File]::ReadAllText('C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\work\rank_units_insert.txt').TrimEnd()
$taskAnchor='def diversity(R, cfg, wins):'
if(($taskOriginal.Split($taskAnchor)).Count -ne 2) { throw 'Unexpected function anchor' }
$taskUpdated=$taskOriginal.Replace($taskAnchor,($taskInsert+"`n`n`n"+$taskAnchor))
$taskUpdated=$taskUpdated.Replace("out_dir=OUT / 'analysis',", "out_dir=OUT / 'analysis_r2',")
$taskAnchor="Qs[metric] = Q; tables[metric] = rank_tables(wins, rows, K)"
if(-not $taskUpdated.Contains($taskAnchor)) { throw 'Unexpected run anchor' }
$taskUpdated=$taskUpdated.Replace($taskAnchor, ($taskAnchor+"; add_rank_units(wins, tables[metric], metric)"))
$taskAnchor="        L.append('')`n    L += ['#### %s · top-m"
if(-not $taskUpdated.Contains($taskAnchor)) { throw 'Unexpected rendering anchor' }
$taskUpdated=$taskUpdated.Replace($taskAnchor,"        L.append('')`n        L.extend(render_rank_units(metric, tables[metric]))`n    L += ['#### %s · top-m")
[IO.File]::WriteAllText((Join-Path $taskNew 'analyze.py'),$taskUpdated,[Text.UTF8Encoding]::new($false))
