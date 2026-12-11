export LC_ALL=C
date -Is; hostname
p="$HOME/mtr_formal_118/smoke_v1/entry"
v="$HOME/cl820/cl823/venv/bin/python"
sha256sum "$p/train_entry.py" "$p/entry_launcher.py"
if test -x "$v" && test "$(sha256sum "$p/train_entry.py"|cut -d' ' -f1)" = 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0; then
 timeout 20 bwrap --ro-bind / / --dev /dev --unshare-net --setenv CUDA_VISIBLE_DEVICES '' --setenv PYTHONDONTWRITEBYTECODE 1 --chdir "$p" "$v" -B -c 'import train_entry;print("CPU_IMPORT_ONLY_OK",train_entry.__file__)'
 rc=$?; echo "CPU_IMPORT_ATTEMPT_RC=$rc"
else
 echo CPU_IMPORT_NOT_RUN
fi
date -Is
