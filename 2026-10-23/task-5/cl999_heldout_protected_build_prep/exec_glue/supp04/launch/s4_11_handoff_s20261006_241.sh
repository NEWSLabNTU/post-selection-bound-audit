set -u
umask 077
# CL999A supplement 04 section 1, system 20261006: handoff copy by digest; permissions restored in this call.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{print $4}'); test "$avail" -gt 10485760 || { echo "STOP: disk margin"; exit 4; }
W=/home/thsxw/cl999_ho7b_decision
S=20261006
D=/home/thsxw/cl131/cl449_blindfit/real_fit/s$S/sealed/s$S
F="$D/HANDOFF.bin"
H="$W/inputs/handoffs"
OUT="$H/s$S.bin"
EXP=22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269
FMT='mode %a owner %U size %s mtime %y ctime %z'
test ! -e "$OUT" || { echo "STOP: copy already exists"; exit 4; }
test ! -e "$H" || { echo "STOP: handoffs dir already exists"; exit 4; }; mkdir -m 0700 "$H" || exit 4
test "$(stat -c %a "$H")" = 700 || { echo "STOP: handoffs dir mode"; exit 4; }
echo "handoffs dir: $(stat -c "$FMT" "$H")"
echo "before <SD>: $(stat -c "$FMT" "$D")"
chmod 0500 "$D" || { echo "STOP: chmod dir 0500 failed"; exit 4; }
rc=0; GOT=none
echo "before <SD>/HANDOFF.bin: $(stat -c "$FMT" "$F" 2>&1 | sed "s#$D#<SD>#g")"
chmod 0400 "$F" || rc=5
if test $rc -eq 0; then cp -- "$F" "$OUT" || rc=6; fi
if test $rc -eq 0; then chmod 0400 "$OUT" || rc=7; fi
if test $rc -eq 0; then GOT=$(sha256sum -- "$OUT" | cut -d" " -f1) || rc=8; fi
# step 4: restore whatever happened above
chmod 000 "$F"; r1=$?
echo "after <SD>/HANDOFF.bin: $(stat -c "$FMT" "$F" 2>&1 | sed "s#$D#<SD>#g")"
fm=$(stat -c %a "$F" 2>/dev/null || echo unknown)
chmod 0 "$D"; r2=$?
echo "after <SD>: $(stat -c "$FMT" "$D")"
dm=$(stat -c %a "$D")
echo "restore: chmod file rc $r1, chmod dir rc $r2, file mode $fm, dir mode $dm"
if test "$fm" = 0 && test "$dm" = 0 && test $r1 -eq 0 && test $r2 -eq 0; then echo "RESTORE OK"; else echo "RESTORE FAIL"; fi
echo "copy steps rc $rc"
if test "$GOT" != "$EXP"; then test -e "$OUT" && chmod 000 "$OUT"; echo "DIGEST MISMATCH: got $GOT, receipt $EXP; copy set to mode 000 (the wrapper allows no deletion in W); STOP"; exit 2; fi
echo "copy s$S.bin: sha256 $GOT bytes $(stat -c %s "$OUT") mode $(stat -c %a "$OUT") owner $(stat -c %U "$OUT")"
echo "DIGEST MATCH receipt handoff_sha256"
if test "$fm" = 0 && test "$dm" = 0; then exit 0; else exit 3; fi
