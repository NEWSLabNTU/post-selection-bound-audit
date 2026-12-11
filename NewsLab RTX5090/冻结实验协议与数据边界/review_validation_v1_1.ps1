$ErrorActionPreference = 'Stop'
$protocolRoot = 'D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界'
$splitRoot = 'D:\Codex\NewsLab RTX5090\数据集\split_registration_v2'
$v1Root = 'D:\Codex\NewsLab RTX5090\数据集\split_registration_v1'
$extractRoot = 'D:\Codex\NewsLab RTX5090\数据集\nuplan_v2_selective_extraction'
$checks = [System.Collections.Generic.List[object]]::new()
function Check([string]$name, [bool]$ok, $detail) {
    $checks.Add([pscustomobject]@{name=$name;passed=$ok;detail=$detail})
}
function Digest([string]$s) {
    $alg=[System.Security.Cryptography.SHA256]::Create()
    try { return (($alg.ComputeHash([Text.Encoding]::UTF8.GetBytes($s)) | ForEach-Object {$_.ToString('x2')}) -join '') }
    finally {$alg.Dispose()}
}
function FileDigest([string]$path) {
    return (Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant()
}
function Csv([string]$root,[string]$rel) { return @(Import-Csv -LiteralPath (Join-Path $root $rel)) }
function SameSet($a,$b) {
    $left=@($a | Sort-Object -Unique)
    $right=@($b | Sort-Object -Unique)
    return (@(Compare-Object -ReferenceObject $left -DifferenceObject $right).Count -eq 0)
}
function Total($rows,[string]$field) {
    [long]$sum=0
    foreach($r in $rows){$sum += [long]$r.$field}
    return $sum
}
function CheckSums([string]$root,[string]$file) {
    foreach($line in Get-Content -LiteralPath (Join-Path $root $file)){
        if([string]::IsNullOrWhiteSpace($line) -or $line.StartsWith('#')){continue}
        if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw "Invalid checksum line: $file"}
        $expected=$Matches[1]; $rel=$Matches[2]
        Check "hash:$root/$rel" ((FileDigest (Join-Path $root $rel)) -eq $expected) $expected
    }
}
CheckSums $splitRoot 'SHA256SUMS.txt'
CheckSums $protocolRoot 'FROZEN_SHA256SUMS_V1.txt'
CheckSums $extractRoot 'FROZEN_SHA256SUMS_V1.txt'
CheckSums $v1Root 'SHA256SUMS.txt'
$oldManifestChecks=@(
    @($protocolRoot,'FROZEN_MANIFEST_V1.json','b568694d85bc85fb83eee185d6bb73c73f7d7e3bff1fa82a71a4799f03d8344e'),
    @($extractRoot,'FROZEN_MANIFEST_V1.json','4e870061312254fbc02f00f5015844c7a2a9c196b928bcca8201637fffc939ef')
)
foreach($item in $oldManifestChecks){
    Check "parent_manifest:$($item[0])" ((FileDigest (Join-Path $item[0] $item[1])) -eq $item[2]) $item[2]
}
$registration=Get-Content -Raw -LiteralPath (Join-Path $splitRoot 'split_registration_v2.json') | ConvertFrom-Json
$allow=Csv $splitRoot 'splits/train_development_full_db_extraction_allowlist.csv'
$train=Csv $splitRoot 'splits/train_pool_v2_recordings.csv'
$dev=Csv $splitRoot 'splits/development_v2_full_recordings.csv'
$matched=Csv $splitRoot 'splits/development_v2_matched_recordings.csv'
$conf=Csv $splitRoot 'splits/confirmation_recordings.csv'
$sealed=Csv $splitRoot 'splits/sealed20_recordings.csv'
$class=Csv $splitRoot 'audit/all_recordings_v2_classification.csv'
$v1Conf=Csv $v1Root 'splits/confirmation_recordings.csv'
$catalog=Csv $v1Root 'catalog/all_db_members.csv'
$recordings=Csv $v1Root 'catalog/all_recordings.csv'
Check 'full_catalog_counts' ($catalog.Count -eq 15910 -and $recordings.Count -eq 1649) @{db= $catalog.Count;recording=$recordings.Count}
Check 'allowlist_counts' ($allow.Count -eq 6887 -and @($allow.member_path | Sort-Object -Unique).Count -eq 6887 -and @($allow.recording_id | Sort-Object -Unique).Count -eq 710 -and @($allow.vehicle_day | Sort-Object -Unique).Count -eq 179) @{rows=$allow.Count}
Check 'allowlist_bytes' ((Total $allow 'uncompressed_db_bytes') -eq 784557981696 -and (Total $allow 'compressed_member_bytes') -eq 466668421030) @{uncompressed=(Total $allow 'uncompressed_db_bytes');compressed=(Total $allow 'compressed_member_bytes')}
Check 'allowlist_exact_train_dev_recording_union' (SameSet $allow.recording_id @($train.recording_id+$dev.recording_id)) $null
$catalogMap=@{}; foreach($r in $catalog){$catalogMap[$r.archive+'|'+$r.member_path]=$r}
$recordingMap=@{}; foreach($r in @($train+$dev)){$recordingMap[$r.recording_id]=$r}
$memberErrors=[System.Collections.Generic.List[string]]::new()
foreach($r in $allow){
    $src=$catalogMap[$r.archive+'|'+$r.member_path]
    $parts=$r.member_path.Split('/')
    $pathSafe=($parts -notcontains '' -and $parts -notcontains '.' -and $parts -notcontains '..' -and -not $r.member_path.Contains('\') -and -not $r.member_path.Contains([char]0))
    $expectedPrefix='data/cache/'+$r.archive+'/'+$r.recording_id+'_'
    $identityValid=$r.recording_id -match '^(\d{4}\.\d{2}\.\d{2})\.\d{2}\.\d{2}\.\d{2}_veh-(\d+)$'
    $dayMatches=$identityValid -and ($Matches[1]+'_veh-'+$Matches[2]) -eq $r.vehicle_day
    $rec=$recordingMap[$r.recording_id]
    if(-not $pathSafe -or -not $dayMatches -or -not $r.member_path.StartsWith($expectedPrefix) -or -not $r.member_path.EndsWith('.db') -or
       $null -eq $src -or $src.recording_id -ne $r.recording_id -or $src.vehicle_day -ne $r.vehicle_day -or
       [long]$src.file_size -ne [long]$r.uncompressed_db_bytes -or [long]$src.compress_size -ne [long]$r.compressed_member_bytes -or
       $rec.split -ne $r.split){$memberErrors.Add($r.member_path)}
}
Check 'every_allowlist_member_identity_source_bytes_split' ($memberErrors.Count -eq 0) @{errors=$memberErrors.Count;examples=@($memberErrors|Select-Object -First 3)}
foreach($group in ($allow|Group-Object recording_id)){
    $r=$recordingMap[$group.Name]
    $ok=$group.Count -eq [int]$r.db_shards -and (Total $group.Group 'uncompressed_db_bytes') -eq [long]$r.uncompressed_db_bytes -and (Total $group.Group 'compressed_member_bytes') -eq [long]$r.compressed_member_bytes
    if(-not $ok){Check "recording_member_total:$($group.Name)" $false $null}
}
$summary=Csv $extractRoot 'EXPECTED_ALLOWLIST_SUMMARY_V1.csv'
foreach($r in ($summary|Where-Object {$_.archive -ne 'TOTAL'})){
    $rows=@($allow|Where-Object {$_.archive -eq $r.archive})
    $ok=$rows.Count -eq [int]$r.expected_members -and @($rows.recording_id|Sort-Object -Unique).Count -eq [int]$r.expected_recordings -and @($rows.vehicle_day|Sort-Object -Unique).Count -eq [int]$r.expected_vehicle_days -and (Total $rows 'uncompressed_db_bytes') -eq [long]$r.expected_uncompressed_bytes -and (Total $rows 'compressed_member_bytes') -eq [long]$r.expected_compressed_bytes
    Check "archive_allowlist:$($r.archive)" $ok $rows.Count
}
$sets=@{train=@($train.vehicle_day|Sort-Object -Unique);dev=@($dev.vehicle_day|Sort-Object -Unique);confirmation=@($conf.vehicle_day|Sort-Object -Unique);sealed=@($sealed.vehicle_day|Sort-Object -Unique)}
$setNames=@('train','dev','confirmation','sealed')
for($a=0;$a -lt 4;$a++){for($b=$a+1;$b -lt 4;$b++){
    $overlap=@($sets[$setNames[$a]]|Where-Object {$sets[$setNames[$b]] -contains $_})
    Check "day_disjoint:$($setNames[$a]):$($setNames[$b])" ($overlap.Count -eq 0) $overlap.Count
}}
Check 'matched_subset_dev' (@($matched.recording_id|Where-Object {$dev.recording_id -notcontains $_}).Count -eq 0) $matched.Count
Check 'all_recordings_unique_classified' ($class.Count -eq 1649 -and @($class.recording_id|Sort-Object -Unique).Count -eq 1649 -and (SameSet $class.recording_id $recordings.recording_id)) $class.Count
foreach($g in ($class|Group-Object v2_category)){Check "category:$($g.Name)" ($g.Count -eq $registration.category_counts.($g.Name)) $g.Count}
$quotaRows=@($v1Conf|Group-Object city|ForEach-Object {[pscustomobject]@{city=$_.Name;n=$_.Count;base=[int][Math]::Floor(40*$_.Count/283);remainder=(40*$_.Count)%283}})
$quota=@{}; foreach($q in $quotaRows){$quota[$q.city]=$q.base}
$remaining=40-($quotaRows|Measure-Object base -Sum).Sum
foreach($q in @($quotaRows|Sort-Object @{Expression='remainder';Descending=$true},city|Select-Object -First $remaining)){$quota[$q.city]++}
$chosenDays=[System.Collections.Generic.List[string]]::new()
foreach($group in ($v1Conf|Group-Object city)){
    $ranked=@($group.Group|ForEach-Object {[pscustomobject]@{day=$_.vehicle_day;hash=(Digest $_.vehicle_day)}}|Sort-Object hash,day)
    foreach($r in @($ranked|Select-Object -First $quota[$group.Name])){$chosenDays.Add($r.day)}
}
Check 'development_exact_hash_and_largest_remainder' (SameSet $chosenDays $dev.vehicle_day) $quota
$byDay=@{}; foreach($r in $class){if(-not $byDay.ContainsKey($r.vehicle_day)){$byDay[$r.vehicle_day]=[System.Collections.Generic.List[string]]::new()};$byDay[$r.vehicle_day].Add($r.recording_id)}
$v1Selected=@{};foreach($r in $v1Conf){$v1Selected[$r.vehicle_day]=$r.recording_id}
$selectionErrors=0
foreach($r in @($matched+$conf)){
    $ranked=@($byDay[$r.vehicle_day]|ForEach-Object {[pscustomobject]@{rid=$_;hash=(Digest $_)}}|Sort-Object hash,rid)
    if($ranked[0].rid -ne $r.recording_id -or $v1Selected[$r.vehicle_day] -ne $r.recording_id){$selectionErrors++}
}
Check 'all_283_recording_min_hash_and_v1_identity' ($selectionErrors -eq 0) @{checked=283;errors=$selectionErrors}
$expected=Csv $extractRoot 'EXPECTED_ARCHIVES_V1.csv'
$downloadManifest='D:\Codex\2026-10-16\referenced-chatgpt-conversation-this-is-an\outputs\nuplan_download_result\SHA256SUMS.txt'
$downloadHashes=@{}
foreach($line in Get-Content -LiteralPath $downloadManifest){if($line -match '^([0-9a-f]{64})  (.+)$'){$downloadHashes[($Matches[2].Split('/')[-1])]=$Matches[1]}}
foreach($r in $expected){Check "download_sha:$($r.archive)" ($downloadHashes[$r.zip_filename] -eq $r.expected_sha256) $r.expected_sha256}
Check 'zip_total_bytes' ((Total $expected 'expected_bytes') -eq 1210154842352) (Total $expected 'expected_bytes')
$indexFailures=0; $indexCases=0
foreach($cap in @(20,500)){foreach($n in @($cap,($cap+1),(2*$cap),(10*$cap),100000)){
    $indices=@(for($i=0;$i -lt $cap;$i++){[long][Math]::Floor(((2*$i+1)*[double]$n)/(2*$cap))})
    $indexCases++
    if(@($indices|Sort-Object -Unique).Count -ne $cap -or $indices[0] -lt 0 -or $indices[-1] -ge $n){$indexFailures++}
}}
Check 'integer_cap_formula_cases' ($indexFailures -eq 0) @{cases=$indexCases;failures=$indexFailures}
$protocol=Get-Content -Raw -LiteralPath (Join-Path $protocolRoot 'EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_1.md')
$executor=Get-Content -Raw -LiteralPath (Join-Path $extractRoot 'EXECUTOR_PROMPT_NUPLAN_V2_SELECTIVE_EXTRACTION_V1_1.md')
Check 'executor_binds_current_protocol' ($executor.Contains((FileDigest (Join-Path $protocolRoot 'EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_1.md')))) $null
Check 'research_statistical_gate_explicit' ($protocol.Contains('STAT-INFERENCE') -and $protocol.Contains('不声称名义95%覆盖率')) $null
Check 'executor_global_precheck_and_no_overwrite' ($executor.Contains('全部11个ZIP') -and $executor.Contains('RENAME_NOREPLACE')) $null
$failed=@($checks|Where-Object {-not $_.passed})
$result=[ordered]@{
    audit_date='2026-10-21';timezone='Asia/Shanghai';scope='Local metadata, document and integrity checks only; no SSH, ZIP payload or DB access'
    check_count=$checks.Count;failed_count=$failed.Count;passed=($failed.Count -eq 0)
    allowlist_summary=@{members=6887;recordings=710;vehicle_days=179;uncompressed_bytes=784557981696;compressed_bytes=466668421030}
    known_design_limitations=@('STAT-INFERENCE still required before training','No actual server resource or source ZIP state checked','Revision package requires user review; not execution authorization')
    checks=@($checks)
}
$result|ConvertTo-Json -Depth 8
if($failed.Count -gt 0){exit 1}

