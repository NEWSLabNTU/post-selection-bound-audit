set -eu
old=amendment04_revision10_candidate/amendment04
new=amendment04_revision11_candidate/amendment04
out=cl827_unit_s1
python3 -B "$new/tests/test_child_exit_revision10.py" "$out/old_checks" > "$out/old_checks.stdout" 2> "$out/old_checks.stderr" || { echo $? > "$out/old_checks.rc"; exit 1; }
echo 0 > "$out/old_checks.rc"
python3 -B "$new/tests/test_exit_evidence_revision11.py" "$old" "$new" "$out" > "$out/new_checks.stdout" 2> "$out/new_checks.stderr" || { echo $? > "$out/new_checks.rc"; exit 1; }
echo 0 > "$out/new_checks.rc"