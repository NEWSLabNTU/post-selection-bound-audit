set -u
# CL992-S3 phase B delivery record (coordinator ruling 2026-12-08: attach the CL807 07 hourly commit rate for the step
# 6-8 period).  Read-only, names and mtimes only (owner rule for the CL807 share folders).  For each share folder of
# production_s20261007_r1/data_production whose name passes the task's name rule (the BAD pattern and the lower-case
# folder rule of s3_throttle_r4a.py), the window pairs <id>.json + <id>.npz (HEADER.json and INDEX.json excluded), as
# s3_throttle_r4a.window_pairs counts them, binned by the clock hour (+0800) of the .json mtime, from 2026-12-07 22:00
# +0800 to now.  Per hour: total pairs and pairs per share; the last hour is marked partial.  Writes nothing.
# No here-documents.
export LC_ALL=C
B=/tmp3/thsxw_wf/cl807/production_s20261007_r1/data_production
FROM=$(date -d '2026-12-07 22:00:00 +0800' +%s)
NOW=$(date +%s)
echo "CLOCK $(date '+%F %T %z') from=$(date -d @$FROM '+%F %T %z') now_epoch=$NOW"
SH=$(find $B -mindepth 1 -maxdepth 1 -type d -printf '%f\n' | grep -viE 'truth|sealed|confirmation|judgement|真值|封存' | grep -vE '(_s$|[0-9]s)' | sort)
echo "share folders (name rule applied): $(echo $SH)"
for n in $SH; do
  find $B/$n -maxdepth 1 -type f \( -name '*.json' -o -name '*.npz' \) -printf '%T@ %f\n' \
    | grep -viE 'truth|sealed|confirmation|judgement|真值|封存' \
    | awk -v share="$n" -v from="$FROM" '
        { f = $2
          if (f == "HEADER.json" || f == "INDEX.json") next
          if (f ~ /\.json$/) { jt[substr(f, 1, length(f) - 5)] = $1 }
          else if (f ~ /\.npz$/) { nz[substr(f, 1, length(f) - 4)] = 1 } }
        END { for (s in jt) if ((s in nz) && jt[s] >= from) print int(jt[s] / 3600) * 3600, share }'
done | sort | uniq -c | awk -v now="$NOW" '
  { h = $2; c = $1; tot[h] += c; per[h] = per[h] " " $3 ":" c; if (!(h in seen)) { seen[h] = 1; hs[++k] = h } }
  END { for (i = 1; i <= k; i++) { h = hs[i]; p = (now - h < 3600) ? sprintf(" partial_minutes=%.1f", (now - h) / 60) : ""
          print h, tot[h], p, "|" per[h] } }' \
  | sort -n | while read -r h t rest; do echo "$(date -d @$h '+%F %H:00 %z') pairs=$t $rest"; done
echo "CLOCK_END $(date '+%F %T %z')"
