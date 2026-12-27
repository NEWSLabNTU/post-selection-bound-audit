# Local test with a stand-in reader: T1 one reading per interval and the time limit; T2 one reading after SQ_DONE, then the end; T3 a reader that fails still leaves its output and the loop goes on. r2: longer limits only (this PC needs about 5 s per turn); observe_r1.sh unchanged.
d="$1"; mkdir -p "$d"/{t1,t2,t3}; for t in t1 t2 t3; do cp observe_r1.sh "$d/$t/"; echo "now SQ_WAIT x" > "$d/$t/q.log"; echo 'echo body' > "$d/$t/reader_r1.sh"; done; echo 'echo body; exit 7' > "$d/t3/reader_r1.sh"
go() { OBS_QUEUE_LOG="$d/$1/q.log" OBS_EVERY=1 OBS_LIMIT_S=$2 bash "$d/$1/observe_r1.sh" > "$d/$1/o.log" 2>&1; }
go t1 25; a=$(grep -c '^OBS_READ' "$d/t1/o.log"); b=$(grep -c '^SNAPSHOT_END' "$d/t1/snapshots.log"); [ "$a" -ge 2 ] && [ "$a" = "$b" ] && grep -q 'OBS_END time limit' "$d/t1/o.log" && echo "T1 PASS" || echo "T1 FAIL $a $b"
go t2 60 & read -t 3 < <(sleep 3); echo "now SQ_DONE y" >> "$d/t2/q.log"; wait; tail -n 1 "$d/t2/o.log" | grep -q 'OBS_END queue done' && echo "T2 PASS" || echo "T2 FAIL"
go t3 25; [ "$(grep -c 'rc 7' "$d/t3/snapshots.log")" -ge 2 ] && echo "T3 PASS" || echo "T3 FAIL"
