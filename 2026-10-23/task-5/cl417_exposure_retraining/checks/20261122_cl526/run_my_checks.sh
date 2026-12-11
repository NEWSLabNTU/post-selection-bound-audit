# CL514 section 6.4, the two M_Y checks: regenerate + compare locally, then the bytes on 241.  Each once; first output kept.
# usage: bash run_my_checks.sh NEW_RECORD_NAME
set -u
set -C
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
D=$C/checks/20261122_cl526
R=$D/records/$1
mkdir "$R" || { echo "STOP: $R exists"; exit 3; }
w() { cygpath -m "$1"; }
cd "$D" || exit 3
sha256sum cl417_lib.py check_my_prestart.py collect_my_241.sh verify_my_241.py send_one.py run_my_checks.sh > "$R/frozen.sha256"
cat "$R/frozen.sha256"
( cd "$C/launch" && sha256sum make_payload_cl417.py placement_241_r2.json ) > "$R/generator.sha256"
grep -q '^d7775971ce0aca338cf1967871f3cf506459abd143103f28e9bcc197f4fd485e ' "$R/generator.sha256" || { echo "STOP: generator SHA"; exit 3; }
grep -q '^13bf6dc35fa23d776dc578ff9aaeaf8651de5c40666a4cde4750072e84c7b458 ' "$R/generator.sha256" || { echo "STOP: placement SHA"; exit 3; }
gen() {
  ( cd "$C/launch" && python -B make_payload_cl417.py --arm my --host 241 --bus 00000000:04:00.0 --by-bus --arm-dir my_r2 --version v1 \
      --placement "$(w "$C/launch/placement_241_r2.json")" --out-root "$(w "$R/regen")" "$@" )
}
{ gen && gen --smoke --smoke-tag b2 && gen --smoke --smoke-tag b3; } > "$R/regen.txt" 2>&1 || { echo "STOP: regeneration"; tail -5 "$R/regen.txt"; exit 3; }
python -I -B "$(w "$D/check_my_prestart.py")" "$(w "$R/regen")" > "$R/prestart.txt" 2>&1
c=$?
echo "rc=$c" > "$R/prestart.rc"
cat "$R/prestart.txt"
[ "$c" -eq 0 ] || { echo "STOP: pre-start check rc=$c; 241 not queried"; exit "$c"; }
bash -n collect_my_241.sh || exit 3
python -I -B "$(w "$D/send_one.py")" "$(w "$D/collect_my_241.sh")" "$(w "$R/collect")" 150 > "$R/send.txt" 2>&1
s=$?
cat "$R/send.txt"
[ "$s" -eq 0 ] || { echo "STOP: send rc=$s"; exit "$s"; }
python -I -B "$(w "$D/verify_my_241.py")" "$(w "$R/collect.stdout.txt")" > "$R/bytes_241.txt" 2>&1
c=$?
echo "rc=$c" > "$R/bytes_241.rc"
cat "$R/bytes_241.txt"
sha256sum -c --quiet "$R/frozen.sha256" || { echo "STOP: a script changed"; exit 9; }
echo scripts_unchanged
exit "$c"
