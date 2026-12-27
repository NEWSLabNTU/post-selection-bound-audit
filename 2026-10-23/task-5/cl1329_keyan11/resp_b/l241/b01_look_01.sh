# Read-only look at /home/thsxw/cl1329_resp_dt_b01 on 241 (research 11, 2026-12-26; coordinator request relayed by the
# owner: list every file with name, size and time, say what each is and which run left it).  The folder was made by
# resp_dt_b_02.sh (ssh #12247, 2026-12-25 22:35).  Lists every entry (type, mode, owner, size, modification time), the
# SHA-256 of each regular file, the small text files the launch wrote under admin/ (commands, times, exit code), and
# the program's own stdout file admin/dt.txt without its self-test pass lines (stage names, probes and the stop line by
# its design).  Checks that no process runs from the folder.  Writes nothing, changes nothing, deletes nothing.
set -u
W=/home/thsxw/cl1329_resp_dt_b01
date '+DATE %F %T %z'
stat -c 'SELF type=%F mode=%a owner=%U bytes=%s mtime=%y' "$W"
find "$W" -mindepth 1 -printf 'ENTRY %P type=%y mode=%m owner=%u bytes=%s mtime=%TY-%Tm-%Td %TT %Tz\n' | sort
echo "COUNT entries $(find "$W" -mindepth 1 | wc -l) files $(find "$W" -type f | wc -l) dirs $(find "$W" -mindepth 1 -type d | wc -l)"
find "$W" -type f -printf '%P\n' | sort | while read -r F; do echo "SHA $(sha256sum "$W/$F" | awk '{print $1}') $F"; done
for F in admin/run.sh admin/start_ns admin/end_ns admin/dt_rc.txt admin/run.txt; do
  if [ -f "$W/$F" ]; then echo "--- $F"; head -c 3000 "$W/$F"; echo; fi
done
if [ -f "$W/admin/dt.txt" ]; then
  echo "--- admin/dt.txt lines $(wc -l < "$W/admin/dt.txt"), without SELFTEST PASS lines:"
  grep -v '^SELFTEST PASS' "$W/admin/dt.txt" | head -40 | cut -c1-200
fi
echo "PROCS_FROM_FOLDER $(ps -eo args | grep -F "$W/" | grep -v grep | wc -l)"
date '+DATE %F %T %z'
