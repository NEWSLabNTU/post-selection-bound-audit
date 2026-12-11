nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 s01: create the exclusive task directory, deploy the launcher and the denial test, verify the read-only
# projection by listing and hashing named label-free inputs, create the synthetic forbidden file, run the denial test.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1
CACHE=/mnt/evo/thsxw/womd_eval/formal_v1/cache
LED=/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3
if [ -e "$T" ]; then echo "STOP: $T exists"; exit 3; fi
mkdir "$T" && mkdir "$T/code" "$T/work" "$T/ctl" "$T/probe" && mkdir "$T/work/tmp" "$T/work/home" "$T/work/gates" "$T/work/logs" "$T/work/data" "$T/work/status"
echo "=== task dir"; date -Ins; realpath "$T"; stat -c '%U:%G %a %d %i %n' "$T"; findmnt -T "$T" -o TARGET,SOURCE,FSTYPE,OPTIONS -n; df -B1 "$T" | tail -1
echo '__B64__' | base64 -d > "$T/ctl/deploy_s01.tar"
echo "tar_sha256 $(sha256sum "$T/ctl/deploy_s01.tar" | cut -d' ' -f1) expected __TARSHA__"
tar -xf "$T/ctl/deploy_s01.tar" -C "$T/code" --no-same-owner
cat > "$T/ctl/manifest_s01.sha256" <<'MAN'
__MANIFEST__
MAN
( cd "$T/code" && sha256sum -c "$T/ctl/manifest_s01.sha256" )
chmod 0555 "$T/code"
echo "CL308 synthetic forbidden file; created only to test denial; contains no data" > "$T/probe/FORBIDDEN_SYNTHETIC_CL308.txt"
echo "=== merged usr"; readlink /lib /lib64 /bin /sbin
echo "=== projection: cache"
ls -A "$CACHE"
ls -A "$CACHE/w" | sort > "$T/ctl/cache_w_listing.txt"; wc -l < "$T/ctl/cache_w_listing.txt"
grep -oE '"(meta_file|npz_file)": "w/[^"]+"' "$CACHE/WINDOWS.jsonl" | sed -E 's/.*"w\/([^"]+)"/\1/' | sort > "$T/ctl/cache_w_expected.txt"
wc -l < "$T/ctl/cache_w_expected.txt"
cmp "$T/ctl/cache_w_listing.txt" "$T/ctl/cache_w_expected.txt" && echo "cache_w_listing_equals_index=1"
sha256sum "$CACHE/WINDOWS.jsonl"
for s in 20261006 20261007; do
  echo "=== projection: ledger_$s"
  ls -A "$LED/ledger_$s"
  ls -A "$LED/ledger_$s/w" | sort > "$T/ctl/ledger_${s}_w_listing.txt"; wc -l < "$T/ctl/ledger_${s}_w_listing.txt"
  grep -oE '"file": ?"w/[^"]+"' "$LED/ledger_$s/INDEX.json" | sed -E 's/.*"w\/([^"]+)"/\1/' | sort > "$T/ctl/ledger_${s}_w_expected.txt"
  cmp "$T/ctl/ledger_${s}_w_listing.txt" "$T/ctl/ledger_${s}_w_expected.txt" && echo "ledger_${s}_listing_equals_index=1"
  sha256sum "$LED/ledger_$s/HEADER.json" "$LED/ledger_$s/INDEX.json" "$LED/ledger_$s/ACTION_IDENTITIES.jsonl"
done
echo "=== named provenance files"
TR=/home/thsxw/womd_training/cl213/restart_v2
sha256sum "$TR/womd-s20261006-v2/runtime/womd-s20261006-v2/checkpoints/epoch=100-bff8acaf18c8744c3.ckpt" \
  "$TR/womd-s20261007-v2/runtime/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt" \
  "$TR/womd-s20261006-v2/configs/womd-s20261006-v2.json" "$TR/womd-s20261007-v2/configs/womd-s20261007-v2.json" \
  /mnt/evo/thsxw/womd_eval/formal_v1/INPUT_SUMMARY.json /mnt/evo/thsxw/womd_eval/formal_v1/CONFIG_DIFF_CL250.json \
  /home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/ego_scorer.py /home/thsxw/cl131/cl151_scoring/cl100_f3_scorer/reference_predictors.py
ls -A /home/thsxw/cl131/formal_s20261008/code/cl131
echo "=== denial test (inside sandbox, cpu mode, nice 19, ionice idle)"
nice -n 19 ionice -c3 "$T/code/sandbox.sh" cpu -I -B "$T/code/denial_test.py" --out "$T/work/gates/DENIAL_TEST.json" > "$T/work/logs/denial_test.log" 2>&1
echo "denial_rc=$?"; cat "$T/work/logs/denial_test.log" | tail -5
sha256sum "$T/work/gates/DENIAL_TEST.json"
python3 -c "import json;d=json.load(open('$T/work/gates/DENIAL_TEST.json'));[print(c['passed'],c['name'],c['outcome'],str(c.get('value',''))[:80]) for c in d['checks']];print('cap_eff_zero',d['cap_eff_zero']);print('mounts',len(d['mounts']));print('\n'.join(d['mounts']))"
ls -A "$T/probe"; ls -A "$T/work/tmp"
echo === end
