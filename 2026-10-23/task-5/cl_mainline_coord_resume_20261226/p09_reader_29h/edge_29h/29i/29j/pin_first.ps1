$ErrorActionPreference='Stop'
$t='cl_mainline_coord_resume_20261226/takeover'
$i='cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i'
$r="$i/next_r2"
$d="$i/claim"
$w='cl1331_wf_nuplan_142'
$f="$w/primary_29a/file29.py"
$g="$t/reg29i/registry29i.py"
$e="$i/../reader_edge29h.py"
$b="$w/evidence_link_pc_1228/service_link.py"
$m="$w/pc_parent_1228/parent.py"
$l="$i/critical"
$j=@('','','',"$d/claim29i.py")
$y="$i/29j"
$k=@("$t/records/verify_primary29j.txt","$l/critical29i.py","$l/check_critical.py","$l/scan_critical.py",$j[3],"$r/supply29i.py","$r/check_supply.py",$g,$e,$f,$b,$m,"C:/Users/12254/.codex/skills/research-core/SKILL.md","C:/Users/12254/.codex/skills/research-analysis/SKILL.md","cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv")
Get-FileHash -LiteralPath (@("$y/PLAN_MUTEX.txt","$y/check_mutex.py","$y/mutex29j.py")+$k[1..2]+$k[4..11]) | ForEach-Object {"$($_.Hash.ToLower()) $($_.Path)"} | Tee-Object -FilePath "$y/records/after.txt" | Select-Object -First 3
