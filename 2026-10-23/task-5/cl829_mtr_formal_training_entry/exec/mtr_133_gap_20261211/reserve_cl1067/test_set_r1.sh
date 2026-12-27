# PC rehearsal of set_reserve_r1.sh in a throwaway tree under the folder given as $1 (relative paths, Git Bash): normal, different
# content, backup present, our DenseTNT process alive, a set copy made from the old file in between. Uses the real space gate program.
G=$PWD; S=$G/reserve_cl1067/set_reserve_r1.sh; cd "$1" || exit 3; PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe; [ -x "$PY" ] || PY=$(type -P python)
OLDT='{"components": {"dense_08_ledger": 29016860839}}'
tree() { local s d; mkdir "$1"; for s in 06 07 08; do d=$1/thsxw_mtr_womd${s}_133_curves_20261212; mkdir -p $d/reg_0p1m $d/smoke_reg $d/tools $d/runtime/bin $d/full_inputs
    echo "$OLDT" > $d/RESERVE.json; echo "$OLDT" > $d/reg_0p1m/RESERVE.json; echo '{"components": {"smoke": 1}}' > $d/smoke_reg/RESERVE.json; cp "$G/tools/space_gate_r2.py" $d/tools/
    printf '#!/bin/bash\na=(); for x in "$@"; do case "$x" in /*) x=$(cygpath -m "$x");; esac; a+=("$x"); done; exec "%s" "${a[@]}"\n' "$PY" > $d/runtime/bin/python; chmod +x $d/runtime/bin/python
    "$PY" "$(cygpath -m "$G/reserve_cl1067/make_selection_r1.py")" $d/full_inputs/SELECTION.json; done; }
snap() { (cd "$1" && find . -name 'RESERVE*' -type f | sort | xargs sha256sum | sha256sum | cut -d' ' -f1); }
say() { echo "TEST $1 $([ "$2" = 1 ] && echo PASS || echo FAIL)"; }
dense() { echo "${DENSE_N:-0}"; }; export -f dense; export TEST_STUB=1
tree n; bash "$S" "$PWD/n" > n.txt 2>&1; rc=$?; cat n.txt | cut -c1-420
r=0; [ $rc = 0 ] && grep -q '^SET_OK files 6 ' n.txt && [ "$(grep -c '"reserve": 0, .*rc 0$' <(grep -A1 '^GATE_NOW' n.txt | tr '\n' ' ' | sed 's/GATE_NOW/\nGATE_NOW/g;s/ *$//' | sed 's/ -- *$//;s/ *$//' ))" -ge 1 ] && [ "$(find n -name '*.before_cl1067' | wc -l)" = 6 ] && [ "$(find n -name '*.tmp_cl1067' | wc -l)" = 0 ] && [ "$(cat n/*/smoke_reg/RESERVE.json | grep -c smoke)" = 3 ] && r=1; say normal $r
tree d; echo '{"components": {"dense_08_ledger": 29016860839, "x": 5}}' > d/thsxw_mtr_womd08_133_curves_20261212/reg_0p1m/RESERVE.json; a=$(snap d); bash "$S" "$PWD/d" > d.txt 2>&1; rc=$?; r=0; [ $rc = 3 ] && [ "$(snap d)" = "$a" ] && grep -q '^SET_REFUSED nothing' d.txt && r=1; say other_content $r
tree b; echo x > b/thsxw_mtr_womd06_133_curves_20261212/RESERVE.json.before_cl1067; a=$(snap b); bash "$S" "$PWD/b" > b.txt 2>&1; rc=$?; r=0; [ $rc = 3 ] && [ "$(snap b)" = "$a" ] && r=1; say backup_exists $r
tree p; a=$(snap p); DENSE_N=1 bash "$S" "$PWD/p" > p.txt 2>&1; rc=$?; r=0; [ $rc = 3 ] && [ "$(snap p)" = "$a" ] && grep -q 'is alive (1)' p.txt && r=1; say dense_alive $r
tree l; export TEST_RACE='mkdir thsxw_mtr_womd07_133_curves_20261212/reg_n2_0p01m; cp thsxw_mtr_womd07_133_curves_20261212/RESERVE.json.before_cl1067 thsxw_mtr_womd07_133_curves_20261212/reg_n2_0p01m/RESERVE.json'
bash "$S" "$PWD/l" > l.txt 2>&1; rc=$?; unset TEST_RACE; r=0; [ $rc = 0 ] && grep -q '^SET_LATE_COPY .*reg_n2_0p01m' l.txt && grep -q '^SET_OK files 7 ' l.txt && r=1; say late_copy $r
