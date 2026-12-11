#!/usr/bin/env bash
set -uo pipefail

ROOT=/mnt/disk1/thsxw/unitraj_av2_v1
DATA_ROOT="$ROOT/data/raw/nuplan"
ZIP_DIR="$DATA_ROOT/zips"
MAP_DIR="$DATA_ROOT/maps"
MANIFEST_DIR="$DATA_ROOT/manifest"
REPORT_DIR="$ROOT/reports"
EXPECTED_JSON="$MANIFEST_DIR/SUMMARY.json"
EXPECTED_JSON_SHA=2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5
REPORT="$REPORT_DIR/NUPLAN_DOWNLOAD_2026-10-16.md"
EVENTS="$MANIFEST_DIR/events.tsv"
PIDS="$MANIFEST_DIR/PIDS.tsv"
SHA_FILE="$MANIFEST_DIR/SHA256SUMS.txt"
STOP_REASON=""

mkdir -p "$ZIP_DIR" "$MAP_DIR" "$MANIFEST_DIR" "$REPORT_DIR"

now() { date --iso-8601=seconds; }
disk_avail() { df -B1 --output=avail /mnt/disk1 | tail -n 1 | tr -d ' '; }
disk_line() { df -h /mnt/disk1 | tail -n 1; }

append_report() {
  printf '%s\n' "$*" >> "$REPORT"
}

finish() {
  local rc=$?
  append_report ""
  append_report "## Stop/completion"
  append_report ""
  append_report "- End time: $(now)"
  append_report "- Final disk: \`$(disk_line)\`"
  if [ -n "$STOP_REASON" ]; then
    append_report "- Status: STOPPED"
    append_report "- Reason: $STOP_REASON"
  elif [ "$rc" -eq 0 ]; then
    append_report "- Status: COMPLETED"
  else
    append_report "- Status: STOPPED (unexpected runner exit $rc)"
  fi
  append_report "- No archives were extracted or opened as databases; no SQL, conversion, or training was performed."
  sha256sum "$REPORT" > "$REPORT.sha256" 2>/dev/null || true
}
trap finish EXIT

stop_now() {
  STOP_REASON="$1"
  printf '%s\tSTOP\t%s\n' "$(now)" "$STOP_REASON" >> "$EVENTS"
  exit 1
}

if [ ! -f "$EXPECTED_JSON" ]; then
  stop_now "Expected manifest missing: $EXPECTED_JSON"
fi
actual_manifest_sha=$(sha256sum "$EXPECTED_JSON" | awk '{print $1}')
if [ "$actual_manifest_sha" != "$EXPECTED_JSON_SHA" ]; then
  stop_now "SUMMARY.json SHA256 mismatch: $actual_manifest_sha"
fi

if [ -e "$REPORT" ]; then
  stop_now "Refusing to overwrite existing report: $REPORT"
fi
if [ -e "$EVENTS" ] || [ -e "$PIDS" ] || [ -e "$SHA_FILE" ]; then
  stop_now "Refusing to overwrite existing manifest output"
fi

printf 'timestamp\tevent\tdetail\n' > "$EVENTS"
printf 'object\tpid\tstart_time\tend_time\texit_code\n' > "$PIDS"
: > "$SHA_FILE"

cat > "$REPORT" <<EOF
# nuPlan v1.1 authorized archive download report

- Start time: $(now)
- Runner PID: $$
- Destination: \`$DATA_ROOT\`
- Initial disk: \`$(disk_line)\`
- Expected manifest: \`$EXPECTED_JSON\`
- Expected/actual manifest SHA256: \`$EXPECTED_JSON_SHA\`
- Download concurrency: 1

## Map package

- Official documentation: https://github.com/motional/nuplan-devkit/blob/master/docs/dataset_setup.md
- Documented map version/layout: \`nuplan-maps-v1.0\` / \`nuplan-maps-v1.0.json\` plus four city map directories.
- Result: **未下载，待用户处理**.
- Reason: the official document directs users to an authenticated download page and does not provide a public anonymous map-package object URL. No URL was guessed and no map HEAD/download was attempted.

## DB archives
EOF

printf '%s\tRUNNER_START\tpid=%s\n' "$(now)" "$$" >> "$EVENTS"

expected_tsv="$MANIFEST_DIR/expected_archives.tsv"
python3 - "$EXPECTED_JSON" > "$expected_tsv" <<'PY'
import json, sys
p=sys.argv[1]
d=json.load(open(p, encoding='utf-8'))['stats']
order=['train_boston','train_pittsburgh','train_singapore','test','train_vegas_1','train_vegas_2','train_vegas_3','train_vegas_4','train_vegas_5','train_vegas_6','val']
for name in order:
    x=d[name]
    size=int(round(float(x['archive_GB'])*1_000_000_000))
    print('\t'.join(map(str,[name,size,x['ETag'],x['source_url'],x['DB_shards'],x['recordings']])))
PY

while IFS=$'\t' read -r name expected_size expected_etag url expected_shards expected_recordings; do
  filename=${url##*/}
  final="$ZIP_DIR/$filename"
  part="$final.part"
  headers="$MANIFEST_DIR/${name}.head.txt"
  curl_stats="$MANIFEST_DIR/${name}.curl_stats.txt"
  curl_stderr="$MANIFEST_DIR/${name}.curl_stderr.txt"

  append_report ""
  append_report "### $name"
  append_report ""
  append_report "- URL: $url"
  append_report "- Expected bytes: $expected_size"
  append_report "- Expected ETag: \`$expected_etag\`"
  append_report "- Expected DB members: $expected_shards"
  append_report "- Expected recordings: $expected_recordings"

  if [ -e "$final" ]; then
    stop_now "$name: refusing to modify existing final file $final"
  fi

  printf '%s\tHEAD_START\t%s\n' "$(now)" "$name" >> "$EVENTS"
  : > "$headers"
  if ! curl --head --location --silent --show-error --dump-header "$headers" --output /dev/null --max-time 180 "$url"; then
    status=$(awk '/^HTTP\// {code=$2} END {print code}' "$headers")
    if [ "$status" = 401 ] || [ "$status" = 403 ]; then
      stop_now "$name: server returned HTTP $status; authentication is forbidden"
    fi
    stop_now "$name: HEAD request failed (last HTTP status ${status:-unknown})"
  fi
  status=$(awk '/^HTTP\// {code=$2} END {print code}' "$headers")
  content_length=$(awk 'BEGIN{IGNORECASE=1} /^content-length:/ {gsub("\\r",""); v=$2} END{print v}' "$headers")
  actual_etag=$(awk 'BEGIN{IGNORECASE=1} /^etag:/ {sub(/^[^:]*:[[:space:]]*/,""); gsub("\\r",""); v=$0} END{print v}' "$headers")
  append_report "- HEAD HTTP status: ${status:-unknown}"
  append_report "- HEAD Content-Length: ${content_length:-missing}"
  append_report "- HEAD ETag: \`${actual_etag:-missing}\`"
  if [ "$status" = 401 ] || [ "$status" = 403 ]; then
    stop_now "$name: server returned HTTP $status; authentication is forbidden"
  fi
  if [ "$status" != 200 ]; then
    stop_now "$name: unexpected HEAD HTTP status ${status:-missing}"
  fi
  if [ "$content_length" != "$expected_size" ]; then
    stop_now "$name: Content-Length mismatch, got ${content_length:-missing}, expected $expected_size"
  fi
  if [ "$actual_etag" != "$expected_etag" ]; then
    stop_now "$name: ETag mismatch, got ${actual_etag:-missing}, expected $expected_etag"
  fi

  free_before=$(disk_avail)
  required=$((expected_size + 1000000000000))
  append_report "- Disk available before download: $free_before bytes"
  append_report "- Required threshold: $required bytes (object + 1 TB)"
  if [ "$free_before" -lt "$required" ]; then
    stop_now "$name: insufficient free space ($free_before < $required)"
  fi

  start_iso=$(now)
  start_epoch=$(date +%s)
  prior_part=0
  if [ -e "$part" ]; then prior_part=$(stat -c %s "$part"); fi
  printf '%s\tDOWNLOAD_START\t%s part_bytes=%s\n' "$start_iso" "$name" "$prior_part" >> "$EVENTS"
  curl --fail --location --continue-at - --output "$part" --silent --show-error \
    --write-out $'http_code=%{http_code}\nsize_download=%{size_download}\ntime_total=%{time_total}\nspeed_download=%{speed_download}\n' \
    "$url" > "$curl_stats" 2> "$curl_stderr" &
  curl_pid=$!
  printf '%s\t%s\t%s\t\t\n' "$name" "$curl_pid" "$start_iso" >> "$PIDS"
  printf '%s\tCURL_PID\t%s pid=%s\n' "$(now)" "$name" "$curl_pid" >> "$EVENTS"
  if wait "$curl_pid"; then curl_rc=0; else curl_rc=$?; fi
  end_iso=$(now)
  end_epoch=$(date +%s)
  printf '%s\t%s\t%s\t%s\t%s\n' "$name" "$curl_pid" "$start_iso" "$end_iso" "$curl_rc" >> "$PIDS"
  if [ "$curl_rc" -ne 0 ]; then
    http_code=$(awk -F= '/^http_code=/{print $2}' "$curl_stats" 2>/dev/null | tail -n1)
    if [ "$http_code" = 401 ] || [ "$http_code" = 403 ]; then
      stop_now "$name: download returned HTTP $http_code; authentication is forbidden"
    fi
    stop_now "$name: curl failed with exit code $curl_rc; .part retained"
  fi

  actual_size=$(stat -c %s "$part")
  elapsed=$((end_epoch-start_epoch))
  [ "$elapsed" -gt 0 ] || elapsed=1
  average_speed=$(( (actual_size-prior_part) / elapsed ))
  append_report "- Download PID: $curl_pid"
  append_report "- Download start/end: $start_iso / $end_iso"
  append_report "- Elapsed: $elapsed seconds"
  append_report "- Average speed for this run: $average_speed bytes/s"
  append_report "- Downloaded file size: $actual_size bytes"
  if [ "$actual_size" != "$expected_size" ]; then
    stop_now "$name: downloaded size mismatch ($actual_size != $expected_size); .part retained"
  fi

  sha=$(sha256sum "$part" | awk '{print $1}')
  append_report "- SHA256: \`$sha\`"

  zip_list="$MANIFEST_DIR/${name}.zip_members.txt"
  if ! zipinfo -1 "$part" > "$zip_list"; then
    stop_now "$name: zipinfo central-directory listing failed; .part retained"
  fi
  member_count=$(awk 'END{print NR}' "$zip_list")
  db_count=$(awk '/\.db$/{n++} END{print n+0}' "$zip_list")
  recording_count=$(python3 - "$zip_list" <<'PY'
import re,sys
s=set()
for line in open(sys.argv[1],encoding='utf-8',errors='surrogateescape'):
    name=line.strip().rsplit('/',1)[-1]
    if not name.endswith('.db'): continue
    s.add(re.sub(r'_\d+_\d+\.db$', '', name))
print(len(s))
PY
)
  append_report "- ZIP central-directory members (all): $member_count"
  append_report "- DB members: $db_count (expected $expected_shards)"
  append_report "- Recordings inferred from DB filenames: $recording_count (expected $expected_recordings)"
  if [ "$db_count" != "$expected_shards" ]; then
    stop_now "$name: DB member count mismatch ($db_count != $expected_shards); .part retained"
  fi
  if [ "$recording_count" != "$expected_recordings" ]; then
    stop_now "$name: recording count mismatch ($recording_count != $expected_recordings); .part retained"
  fi

  mv "$part" "$final"
  printf '%s  %s\n' "$sha" "$final" >> "$SHA_FILE"
  free_after=$(disk_avail)
  append_report "- Disk available after verification: $free_after bytes"
  append_report "- Result: verified and renamed from \`.part\` to final filename."
  printf '%s\tVERIFIED\t%s sha256=%s bytes=%s\n' "$(now)" "$name" "$sha" "$actual_size" >> "$EVENTS"
done < "$expected_tsv"

printf '%s\tALL_COMPLETE\t11 DB archives verified; map skipped per rule\n' "$(now)" >> "$EVENTS"
exit 0
