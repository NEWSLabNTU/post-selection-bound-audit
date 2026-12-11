set -u
# CL829 WOMD label-free throughput, prep probe 03: read-only copy-out of the running
# package's native entry modules (task's own server directory) for local reading, plus a
# name-only search of those modules for parent-process coupling. No writes on the server.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader,nounits
date -Iseconds
cd /home/thsxw/mtr_formal_241/evo_nas_cuda_recovery10/entry_evo
sha256sum *.py
echo '== parent coupling search (entry_evo only)'
grep -n -E 'getppid|prctl|PDEATHSIG|SIGHUP|signal\.signal|setsid|start_new_session' *.py || echo 'NO_MATCH'
echo '== tar base64 begin'
tar --sort=name --mtime='2026-12-06 00:00:00' --owner=0 --group=0 --numeric-owner -cf - *.py | base64 -w 0
echo
echo '== tar base64 end'
echo PROBE03_END
