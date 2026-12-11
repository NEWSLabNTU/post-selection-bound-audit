date -Iseconds; uptime
R=/home/thsxw/cl131/policy_real_cl231
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
T=/home/thsxw/cl131/cl183_seed1/table_real
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -e $R && { echo "STOP: $R exists"; exit 3; }
chk() { echo "$2  $1" | sha256sum -c - || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk $C/deploy_v1_2_cl224.tar 5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc
( cd $C && sha256sum -c --quiet ../logs/v12_supp01_sha256.txt ) || { echo "STOP: v1.2 code files differ"; exit 4; }
chk $T/HEADER.json 851b774a4dac14dede299e3cfe7ac3c372fc7bb7c2175010e36ee805eb5e0149
chk $T/D.npy 120beefd82cc4b16350336daa1104ca1615163be34ec469f54168d1f4bd6304d
chk $T/Gdel.npy a05035721280f56e9755370d5f7be4adfa2523a78fb42162a37b8a9208d714d9
chk $T/JS0.npy b1c858d77d7a3de01c7a85138b47755d0d0709dd4704a1a6f36f8891cef3a3f8
chk $T/switch.npy 19273799937ec2f51508071bfc523bdc41b7893c8bded839203d790fc887be2b
chk $C/inputs/stat_inference.py f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df
chk $C/inputs/development_v2_matched_recordings.csv fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d
mkdir -p $R/unlock $R/runs $R/logs $R/tmp
echo 'ewogICJmb3JtYXQiOiAiY2wxNjItcmVhbC1sYWJlbC11bmxvY2stdjEiLAogICJhY2NlcHRfcmVhbF9sYWJlbHMiOiB0cnVlLAogICJsYWJlbF9oZWFkZXJfc2hhMjU2IjogIjg1MWI3NzRhNGRhYzE0ZGVkZTI5OWUzY2ZlN2FjM2MzNzJmYzdiYjdjMjE3NTAxMGUzNmVlODA1ZWI1ZTAxNDkiLAogICJzbGljZV9oZWFkZXJfc2hhMjU2IjogWwogICAgIjVjNmJkZmE2OTVkZWUxZWQyYmE4MDg2OTlhODNlYWRlMDg4YTk2ODM2MzYxN2M0ZTZkNjNmN2EyZjNiZDM1ZjgiLAogICAgIjU1ODkzZDA4NmRlMGZkZDRlYzdjOTljMWEyMDRkNDE0MGU4YzcxMTMwZjViM2U3ZDEyN2I0M2EwMjI5YTRhZjIiLAogICAgIjMwY2U2YWMyZWM4YzJmZjAwZmNmYTllMjA2NTg1NGUzNDJkZjA2NWUzOGVmOTIxMzU2OGE0YTA4YzZmYjVmNDYiCiAgXSwKICAic2lnbmVkX2J5IjogInJldmlld2VyIChDbGF1ZGUpLCBmb3IgdXNlciBZaW1pbmcgTHUiLAogICJzaWduZWRfYXQiOiAiMjAyNi0xMS0xNlQxMzozNTowMCswODowMCIsCiAgImJhc2lzIjogInB1c2ggMjEgY29tbWl0IDc2YjUzN2Q4OTE4MzVkZGRiNDYwNzY0MDAxNmVjMDIxNGUyMDQ2ZGYgKGFkZGVuZHVtIDA0IGZyb3plbiA2OGUxMzRiOS4uLiwgZnJlZXplIHJlY29yZCB2MS4yIDNkODA5ZmZjLi4uKTsgRGVsdGEgMy4xODUyMjUwMDU2Mzc4MzE1IG1tIGZpeGVkIGluIHB1c2ggMjAgY29tbWl0IGI2NjQ3N2U0ZDBmZDJjMGU1NDkyMDU3NmI5MDRlOTE0YmZkNTdkNzkiCn0K' | base64 -d > $R/unlock/REAL_LABEL_UNLOCK_v1.json
chk $R/unlock/REAL_LABEL_UNLOCK_v1.json ca2992dbcd681d4cf53576b54c542bdf33e08bfea0835597b97250a9d8f29342
cat > $R/driver.sh <<'DRV'
R=/home/thsxw/cl131/policy_real_cl231
C=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
T=/home/thsxw/cl131/cl183_seed1/table_real
F=/home/thsxw/cl131/policy_pipeline_v1_0/features
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ST=$R/driver.status
log() { echo "$(date -Iseconds) $*" >> $ST; }
mps() { ps -eo comm | grep -c 'cuda-mp[s]'; }
free_of() { nvidia-smi --query-gpu=index,memory.free --format=csv,noheader,nounits | awk -F', ' -v g=$1 '$1==g{print $2}'; }
snap() { echo "== $(date -Iseconds) $1" >> $R/logs/gpu_samples.log; nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.free,utilization.gpu --format=csv,noheader >> $R/logs/gpu_samples.log; nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader >> $R/logs/gpu_samples.log; }
sampler() { while [ ! -e $R/driver.done ]; do snap sample; sleep 300; done; }
# ---- card choice (once): free >= 8192 MiB, larger free wins; recheck every 30 min, at most 12 h
G=
for k in $(seq 0 24); do
  [ "$(mps)" = "0" ] || { log "STOP mps daemon present"; touch $R/driver.done; exit 8; }
  f0=$(free_of 0); f1=$(free_of 1); log "card check $k free0=$f0 free1=$f1"
  if [ "$f1" -ge 8192 ] && [ "$f1" -ge "$f0" ]; then G=1; elif [ "$f0" -ge 8192 ]; then G=0; elif [ "$f1" -ge 8192 ]; then G=1; fi
  [ -n "$G" ] && break
  [ $k -lt 24 ] && sleep 1800
done
[ -n "$G" ] || { log "STOP no card met the rule within 12 h"; touch $R/driver.done; exit 9; }
log "card chosen G=$G"
echo $G > $R/card
sampler &
run() {  # name, extra args...
  n=$1; shift
  for k in $(seq 0 24); do
    [ "$(mps)" = "0" ] || { log "STOP mps daemon present before $n"; touch $R/driver.done; exit 8; }
    fg=$(free_of $G); log "pre $n card $G free=$fg (check $k)"
    [ "$fg" -ge 8192 ] && break
    [ $k -lt 24 ] && sleep 1800
  done
  [ "$fg" -ge 8192 ] || { log "STOP card $G did not meet the rule within 12 h before $n"; touch $R/driver.done; exit 9; }
  snap "before $n"
  log "start $n"
  ( cd $C && env CUDA_VISIBLE_DEVICES=$G CUBLAS_WORKSPACE_CONFIG=:4096:8 TMPDIR=$R/tmp OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CL162_REAL_LABEL_UNLOCK=$R/unlock/REAL_LABEL_UNLOCK_v1.json \
    /usr/bin/time -v -o $R/logs/$n.time nice -n 19 $PY -B -m cl162.run_pipeline --matched $C/inputs/development_v2_matched_recordings.csv --stat-inference $C/inputs/stat_inference.py --features $F --labels $T --threads 4 --device cuda --delta 3.1852250056378315 "$@" --timing $R/logs/$n.timing.json < /dev/null > $R/logs/$n.stdout 2> $R/logs/$n.stderr )
  rc=$?
  echo "${n}_rc=$rc" >> $R/run.rc
  log "end $n rc=$rc"
  snap "after $n"
  if grep -qE "LabelRefused|VariantRefused|out of memory|OutOfMemory|Traceback" $R/logs/$n.stderr; then log "STOP $n stderr has refusal/OOM/traceback"; touch $R/driver.done; exit 5; fi
  [ "$rc" = "0" ] || { log "STOP $n rc=$rc"; touch $R/driver.done; exit 6; }
}
same6() {  # variant main out dir
  bad=0
  for s in 20261006 20261007 20261008; do
    for f in actions/G_direct_s$s.csv selection/G_direct_s$s.json; do
      if cmp -s $R/runs/own/$f $R/runs/$1/$f; then echo "SAME $1 $f" >> $R/logs/same6.txt; else echo "DIFFERS $1 $f" >> $R/logs/same6.txt; bad=1; fi
    done
  done
  [ $bad = 0 ] || { log "STOP $1: main G_direct files differ from own"; touch $R/driver.done; exit 7; }
  log "same6 $1 ok"
}
run own --out $R/runs/own
run add --label-variant additive --policies G_direct --out $R/runs/add_main --diag-out $R/runs/diag_additive
same6 add_main
run loso --label-variant loso_mean --policies G_direct --out $R/runs/loso_main --diag-out $R/runs/diag_loso_mean
same6 loso_main
( cd $R/runs && find . -type f | sort | xargs sha256sum ) > $R/logs/runs_sha256.txt
du -sb $R/runs/* > $R/logs/runs.du 2>&1
log "all_done=1"
echo "all_done=1" >> $R/run.rc
touch $R/driver.done
DRV
sha256sum $R/driver.sh $R/unlock/REAL_LABEL_UNLOCK_v1.json
nohup setsid sh $R/driver.sh < /dev/null > $R/logs/driver_wrapper.log 2>&1 &
echo $! > $R/driver.pid
sleep 90
cat $R/driver.status; cat $R/card
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
ps -eo pid,ppid,etime,args | grep "cl162.run_pipelin[e]" | cut -c1-250
tail -5 $R/logs/own.stderr
echo === end
