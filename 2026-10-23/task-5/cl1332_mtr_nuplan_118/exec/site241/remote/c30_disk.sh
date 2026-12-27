nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
cut -c1-200 $W/chain/chain.log | tail -n 14
lsblk -d -o NAME,ROTA,SIZE,MODEL
df -h --output=source,target,avail /home /mnt/evo 2>/dev/null
iostat -dxm 12 2 | awk '/^Device/{n++} n==2' | cut -c1-200
for d in $HOME/cl829_mtr_scoring/rehearsal_s06/r3_full $HOME/cl829_mtr_scoring/rehearsal_s07/r3_full; do find $d/normal.primary $d/normal.backup -printf '%TT %s %P\n' 2>/dev/null | cut -c1-120 | sort | tail -n 14; wc -l $d/normal.primary/*/ORDER.jsonl $d/normal.primary/ORDER.jsonl 2>/dev/null; echo; done
free -g | sed -n 2p
echo C30_END
