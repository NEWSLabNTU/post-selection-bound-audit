nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL477 wave 2: the seal and section-6 acceptance of one seed, read-only.  20261007 is 20261008, or 20261007 to rehearse on
# the stored wave-1 seal (then gates_wave1 = gates_wave1, the archived copies).  Leaves 241: digests, sizes, counts, the seal and
# acceptance receipts only when their fail_samples is empty, log lines without scenes.  No manifest line, shard name,
# scene id, INDEX row or other process's command line is printed (CL539 ruling 5).  No shard byte is read.
# Supersedes s91_seal_accept.template.sh (kept unchanged).  Why: the review workflow wf_cd2f1bed-268 noted that the old
# GUARD_GZ grep also matched 'guard_not_checked' events, whose error text (repr of an exception) is unbounded and could
# quote another process's command line.  Change: GUARD_GZ carries only guard ticks; unchecked events are counted only.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status; G=$W/gates_wave1
export LC_ALL=C
echo "NOW $(date -Ins)"
for n in seal accept; do
  st=${n}_20261007
  if [ -e "$S/$st.rc" ]; then echo "RC $st $(cat "$S/$st.rc")"; else echo "RC $st absent"; fi
  for e in start end; do
    if [ -e "$S/$st.$e" ]; then echo "EPOCH $st $e $(cat "$S/$st.$e")"; else echo "EPOCH $st $e absent"; fi
  done
  echo "STAGE_COUNT $st $(grep -cE " $st start " "$S/stages.log") $(grep -cE " $st end rc=0\$" "$S/stages.log") $(grep -cE " $st " "$S/stages.log")"
  grep -E " $st (start|end) " "$S/stages.log" | tail -n 2 | sed 's/^/STAGE /'
done
rec() {
  F=$G/$1
  if [ ! -e "$F" ]; then echo "REC $1 absent"; return; fi
  echo "REC $1 $(sha256sum < "$F" | cut -c1-64) $(stat -c %s "$F") $(stat -c %Y "$F")"
}
for f in SEED_SEAL_20261007.json ACCEPT_20261007.json SEED_MANIFEST_20261007.jsonl CODE_PIN.json IDENTITY_MAP.jsonl GATE_ROSTER.json GATE_P.json GATE_T.json GATE_U.json GATE_K.json GATE_PSEUDOTRUTH.json GATE_R_20261007.json GATE_V_20261007.json; do rec "$f"; done
for n in ROSTER P T U K PSEUDOTRUTH R_20261007 V_20261007; do
  echo "PASSED_LINE GATE_$n $(grep -cE '^ "passed": true,?$' "$G/GATE_$n.json")"
done
for f in SEED_SEAL_20261007.json ACCEPT_20261007.json; do
  N=$(grep -cE '^ "fail_samples": \[\],$' "$G/$f")
  echo "EMPTY_FAILS $f $N"
  if [ "$N" = 1 ]; then echo "B64 $f $(base64 -w0 "$G/$f")"; fi
done
M=$G/SEED_MANIFEST_20261007.jsonl
if [ -e "$M" ]; then
  echo "MAN_LINES $(wc -l < "$M")"
  echo "MAN_LAST_BYTE $(tail -c 1 "$M" | od -An -c | tr -d ' ')"
  echo "MAN_BYTES $(grep -oE '"bytes":[0-9]+' "$M" | awk -F: '{s+=$2} END {printf "%.0f", s}')"
  grep -oE '"kind":"[A-Za-z.]+"' "$M" | sort | uniq -c | awk '{print "MAN_KIND", $2, $1}'
  echo "MAN_KIND_LINES $(grep -cE '"kind":"[A-Za-z.]+"' "$M")"
  echo "MAN_BAD_PREFIX $(grep -vcF '"path":"20261007/' "$M")"
  grep -oE '"path":"[^"]+"' "$M" | sed -E 's/^"path":"(.*)"$/\1/' | sort -C; echo "MAN_SORTED_RC $?"
  echo "MAN_DISTINCT_PATHS $(grep -oE '"path":"[^"]+"' "$M" | sort -u | wc -l)"
  for p in N1/a0 N1/a1 N1/a2 N1/a3 N1b/a0 N1b/a1 N1b/a2 N1b/a3 N2/a0 N2/a1; do
    P="\"path\":\"20261007/$p/"
    echo "MAN_PART $p $(grep -F "$P" "$M" | grep -cF '"kind":"shard"') $(grep -F "$P" "$M" | grep -F '"kind":"shard"' | grep -oE '"rows":[0-9]+' | awk -F: '{s+=$2} END {printf "%.0f", s}') $(grep -F "$P" "$M" | grep -F '"kind":"shard"' | grep -oE '"bytes":[0-9]+' | awk -F: '{s+=$2} END {printf "%.0f", s}')"
    grep -E "\"path\":\"20261007/$p/(HEADER\\.json|INDEX\\.jsonl|LAUNCHES\\.jsonl|RUNS\\.jsonl)\"" "$M" | sed -nE 's/.*"bytes":([0-9]+),.*"kind":"([A-Za-z.]+)",.*"sha256":"([0-9a-f]{64})".*/\2 \3 \1/p' | sed "s|^|MAN_CTL $p |"
    for f in HEADER.json INDEX.jsonl LAUNCHES.jsonl RUNS.jsonl; do
      D=$W/data/20261007/$p/$f
      if [ -e "$D" ]; then echo "DATA_CTL $p $f $(sha256sum < "$D" | cut -c1-64) $(stat -c %s "$D")"; else echo "DATA_CTL $p $f absent"; fi
    done
  done
else
  echo "MAN absent"
fi
(cd "$T/code" && sha256sum admission.py chain.sh cl308_common.py cl308_config.json cl308_consumer.py cl308_cpu.py cl308_forward.py cl308_gpu.py cl308_kernel.py cl308_trace.py denial_test.py inspect_roster.py sandbox.sh stage.sh tests/__init__.py tests/cl308_reference.py) | sed 's/^/CODE /'
L=$W/logs/seal_20261007.log
if [ -e "$L" ]; then
  echo "SEAL_LOG_BAD $(grep -cE 'STOP:|Traceback' "$L")"
  echo "SEAL_LOG_START $(grep -cE '\] start seal 20261007 pid [0-9]+ threads .* stub False$' "$L")"
  grep -E '\] seal 20261007 (N1|N1b|N2) [0-3]: \{[^}]*\} failures [0-9]+$' "$L" | sed -E 's/^\[[^]]*\] /SEAL_LOG_PART /'
  grep -E '\] \{"seal": ' "$L" | sed -E 's/^\[[^]]*\] /SEAL_LOG_RESULT /'
  grep -E '^\[CL308 H5GUARD\] ' "$L" | sed 's/^\[CL308 H5GUARD\] /SEAL_LOG_H5 /'
  echo "SEAL_LOG_LINES $(wc -l < "$L")"
else
  echo "SEAL_LOG absent"
fi
L=$W/logs/accept_20261007.log
if [ -e "$L" ]; then
  echo "ACCEPT_LOG_BAD $(grep -cE 'STOP:|Traceback' "$L")"
  echo "ACCEPT_LOG_START $(grep -cE '\] start accept 20261007 pid [0-9]+ threads .* stub False$' "$L")"
  grep -E '\] start accept 20261007 ' "$L" | sed -E 's/^\[([^]]*)\] .*/ACCEPT_LOG_START_TIME \1/'
  grep -E '\] \{"accept": ' "$L" | sed -E 's/^\[[^]]*\] /ACCEPT_LOG_RESULT /'
  grep -E '^\[CL308 H5GUARD\] ' "$L" | sed 's/^\[CL308 H5GUARD\] /ACCEPT_LOG_H5 /'
  echo "ACCEPT_LOG_LINES $(wc -l < "$L")"
else
  echo "ACCEPT_LOG absent"
fi
H=$S/H5GUARD.jsonl
grep -nF '"argv": ["pos", "--seed", "20261007"' "$H" | cut -d: -f1 | tr '\n' ' ' | sed 's/^/H5_POS_LINES /'; echo
grep -nF '"argv": ["seal", "--seed", "20261007"]' "$H" | sed 's/^/H5_SEAL /'
grep -nF '"argv": ["accept", "--seed", "20261007"]' "$H" | sed 's/^/H5_ACCEPT /'
echo "H5_ALL $(wc -l < "$H") $(grep -v -c '"h5_open_refused": 0, "h5py_file_calls": 0' "$H")"
for n in seal accept; do
  st=${n}_20261007
  echo "MONITOR $st $(grep -c -F "\"stage\": \"$st\"" "$S/monitor.jsonl") $(grep -F "\"stage\": \"$st\"" "$S/monitor.jsonl" | grep -c -F '"reasons": []')"
done
echo "STOPS $(ls "$S" | grep -cE '^STOP|^YIELD')"
if [ -e "$S/STOP_review_20261008" ]; then echo "HOLD present"; else echo "HOLD absent"; fi
echo "CHAIN_OUT $(stat -c %s "$S/chain_W2B.out")"
echo "CHAIN_W2B $(grep -cF 'chain W2B starts' "$S/stages.log") $(awk '/chain W2B starts/{f=1} f' "$S/stages.log" | grep -cE ' chain done .*plan_W2B') $(awk '/chain W2B starts/{f=1} f' "$S/stages.log" | grep -cE ' chain halted at ')"
A=$T/ctl/w2_launcher/armed
if [ -e "$A/CHAIN_ENDED.json" ]; then sed 's/^/ENDED /' "$A/CHAIN_ENDED.json"; else echo "ENDED absent"; fi
echo "GUARD_GZ $(grep -F '"event": "guard",' "$A/CHECKS.jsonl" | gzip -c | base64 -w0)"
echo "GUARD_UNCHECKED $(grep -cF '"event": "guard_not_checked"' "$A/CHECKS.jsonl")"
echo "HOME_AVAIL $(df -B1 --output=avail /home | tail -n 1 | tr -d ' ')"
for f in SEED_SEAL_20261007.json ACCEPT_20261007.json SEED_MANIFEST_20261007.jsonl; do
  if [ -e "$G/$f" ]; then echo "REC_AGAIN $f $(sha256sum < "$G/$f" | cut -c1-64) $(stat -c %s "$G/$f")"; else echo "REC_AGAIN $f absent"; fi
done
echo "=== end"
