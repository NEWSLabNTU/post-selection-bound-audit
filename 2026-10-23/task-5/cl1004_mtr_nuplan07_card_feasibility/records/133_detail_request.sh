export LC_ALL=C
date -Is; hostname; uname -m
printf 'NO_WRITE_IMPORT_CAPABILITY '; command -v bwrap || true
sha=1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
for p in /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry "$HOME/mtr_formal_118/smoke_v1/entry" "$HOME/mtr_formal_241/evo_nas_s08_a0002/entry_evo" /var/tmp/thsxw_mtr_womd07_139_20261210/shared/entry_evo; do
 if test -f "$p/train_entry.py"; then
  sha256sum "$p/train_entry.py" "$p/entry_launcher.py" 2>/dev/null
 fi
done
for p in /mnt/renegade /mnt/renegade/thsxw /mnt/evo/thsxw /mnt/p5plus/thsxw "/var/tmp" "/mnt/wd/thsxw"; do
 if test -d "$p"; then printf 'DATA_DEST %s can_write=' "$p"; test -w "$p" && echo yes || echo no; timeout 4 df -B1 -P "$p" | tail -1; fi
done
for p in "$HOME/labdrive_home/mtr_formal" "$HOME/labdrive_home/mtr_formal/nuplan"; do
 if test -d "$p"; then printf 'ARCHIVE_PARENT %s can_write=' "$p"; test -w "$p" && echo yes || echo no; fi
done
echo 'BINARY_ATTESTATION'
tool=$(command -v cuobjdump || true); test -n "$tool" || tool=/usr/local/cuda/bin/cuobjdump
for r in "$HOME/cl820" "$HOME/cl870_mtr_5090_short" /mnt/evo/thsxw/unitraj_av2_v1/src /mnt/p5plus/thsxw/mtr_womd06_certificate_133_replay_20261210 /var/tmp/thsxw_mtr_womd07_139_20261210/shared /var/tmp/thsxw_mtr_womd07_139_20261210/runtime; do
 test -d "$r" || continue
 find "$r" -maxdepth 14 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' \) -prune -o \( -name 'attention_cuda*.so' -o -name 'knn_cuda*.so' \) -print 2>/dev/null | head -8 | while IFS= read -r p; do
  sha256sum "$p"; file -Lb "$p"
  if test -x "$tool"; then
   "$tool" --list-elf "$p" 2>&1 | head -12
   "$tool" --list-ptx "$p" 2>&1 | head -10
  fi
 done
done
p=/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry
if test -f "$p/train_entry.py" && test "$(sha256sum "$p/train_entry.py"|cut -d' ' -f1)" = "$sha" && test -x "$HOME/cl464/venv310/bin/python" && command -v bwrap >/dev/null; then
 echo 'CPU_IMPORT_ATTEMPT exact nuPlan'
 timeout 20 bwrap --ro-bind / / --dev /dev --unshare-net --setenv CUDA_VISIBLE_DEVICES '' --setenv PYTHONDONTWRITEBYTECODE 1 --chdir "$p" "$HOME/cl464/venv310/bin/python" -B -c 'import train_entry; print("CPU_IMPORT_OK", train_entry.__file__)'
else
 echo CPU_IMPORT_NOT_RUN_exact_entry_and_no_write_runtime_not_both_proven
fi
p=/var/tmp/thsxw_mtr_womd07_139_20261210
if test -d "$p"; then printf 'CERT_DONE '; test -s "$p/certificate/READBACK.json" && echo yes || echo no; find "$p" -maxdepth 3 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' \) -prune -o -type f \( -name 'READBACK.json' -o -name 'LEDGER_DONE' -o -name 'certificate.log' -o -name 'ledger_runtime.log' \) -printf '%p %s %TY-%Tm-%TdT%TH:%TM\n' | head -12; fi
date -Is
