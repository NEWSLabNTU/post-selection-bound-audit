set -u
E=/mnt/d/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec
/usr/bin/python3 -I -S -B $E/mig08_accept_r2_20261213/pause08/resume/tools/$1 --exec $E --work $HOME/$2 ${3:+--only $3}
echo "rc=$?"
