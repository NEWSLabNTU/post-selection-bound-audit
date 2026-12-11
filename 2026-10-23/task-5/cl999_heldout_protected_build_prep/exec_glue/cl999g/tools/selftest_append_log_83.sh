#!/bin/bash
# CL999G supplement 03: self-test of append_log_83.py on synthetic logs only (never the real cl149 log).
# usage: bash selftest_append_log_83.sh TOOL EMPTY_SCRATCH_DIR
set -u
T="$1"; S="$2"
test -z "$(ls -A "$S" 2>/dev/null)" || { echo "scratch dir not empty, stop"; exit 4; }
printf '# x\n\n## 第 82 条（T，p）\n{"event": "reserved_before_open", "number": 82}\n{"event": "closed", "number": 82}\n' > "$S/ok.md"
printf '## 第 81 条（T，p）\n{"event": "closed", "number": 81}\n' > "$S/old.md"
printf '## 第 82 条（T，p）\n{"event": "reserved_before_open", "number": 82}\n' > "$S/open82.md"
pass=0; fail=0
check() {  # file mode expected-substring
    out=$(python -I -B "$T" "$S/$1" "$2" | grep -v sha256)
    case "$out" in *"$3"*) echo "PASS $1 $2: $out"; pass=$((pass+1));; *) echo "FAIL $1 $2: $out"; fail=$((fail+1));; esac
}
check ok.md close "REFUSED: last line is not a reserved_before_open event"
check ok.md reserve "appended"
check ok.md reserve "REFUSED: entry 83 already present"
check ok.md close "appended"
check ok.md close "REFUSED: last line is not a reserved_before_open event"
check old.md reserve "REFUSED: last heading is not entry 82"
check open82.md reserve "REFUSED: last line is not the closed event of entry 82"
echo "SELFTEST $pass/7 $( test $fail -eq 0 && echo PASS || echo FAIL )"
