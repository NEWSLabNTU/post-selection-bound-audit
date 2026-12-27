# CL1149 section 4, reading only: are the bound checkpoints, configurations and entry files of seeds 07 and 08 on 241 already?
M=/home/thsxw/mtr_formal_241; echo "READ $(date -Iseconds)"
for d in "$M"/runs/cl829-mtr-womd-s2026100[78]-*; do echo "RUN ${d##*/} $(ls "$d/checkpoints" 2>/dev/null | grep -c ckpt$)"; done
for f in "$M"/runs/cl829-mtr-womd-s2026100[78]-*/checkpoints/epoch=040-*; do stat -c 'FILE %s %y %n' "$f"; done
for f in "$M"/runs/cl829-mtr-womd-s2026100[78]-*/checkpoints/epoch=040-*.ckpt; do nice -n 19 sha256sum "$f"; done
for s in 07 08; do for f in $(find "$M" -maxdepth 2 -name "MTR_WOMD_S202610${s}*.json" 2>/dev/null); do nice -n 19 sha256sum "$f"; done; done
sha256sum "$M"/cl1138_gpu1/rt06/shared/intention_A.pkl "$M"/evo_nas_cuda_recovery16/entry_evo/*.py | cut -c1-200
findmnt -n -o TARGET,FSTYPE /home/thsxw/labdrive_home; df -B1 --output=avail,target "$M" | tail -1
echo "WAIT_LOG"; tail -n 2 "$M/cl1138_gpu1/wait.log" | cut -c1-300; wc -l < "$M/cl1138_gpu1/wait_decisions.jsonl"; tail -n 1 "$M/cl1138_gpu1/wait_decisions.jsonl"; echo READ_END
