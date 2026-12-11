# CL471 supplement 06 on 142, detached: the candidates' rehearsal, strictly one after the other (pgrep is host-wide).
# usage: bash s06_run_candidates_v2.sh R
R=$1
PY=/home/thsxw/cl464/venv310/bin/python
export PYTHONDONTWRITEBYTECODE=1
set -C
cd "$R" || exit 1
sha256sum h/* payload/* > inputs_before.sha256
"$PY" -B "$R/h/s06_rehearse_start_v2.py" "$R" > "$R/start.log" 2>&1
echo "START_REHEARSAL_EXIT $? $(date -Iseconds)"
"$PY" -B "$R/h/s06_extra_cases_v2.py" "$R" > "$R/extra.log" 2>&1
echo "EXTRA_EXIT $? $(date -Iseconds)"
sha256sum --quiet -c inputs_before.sha256 && echo "INPUTS_UNCHANGED"
echo "RUN_END"
