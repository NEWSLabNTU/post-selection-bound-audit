# Read-only status (research 11, 2026-12-25), section 2: the DenseTNT B-ledger pass in sec2/dtb02 (file names, bytes,
# digests and exit codes; contents not shown) and the whole-file SHA-256 jobs hash_01 / hash_02 (digests of the stream
# files, compared with the B4 close payloads and the CL1156 manifests' stream_sha256).  Touches nothing.
set -u
S=/home/thsxw/cl1329_deep_1225/sec2
T=$S/dtb02
echo "STEP host $(date '+%F %T %z')"
echo "LOAD $(cat /proc/loadavg)"
echo "RUNNING $(pgrep -fc "$S/deep_dt_b_02.py")"
for F in "$T"/admin/* "$T"/out/densetnt/*; do
  [ -f "$F" ] && echo "F $(basename "$F") $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"
done
for F in "$T"/admin/*.rc; do [ -f "$F" ] && echo "RC $(basename "$F") $(cat "$F")"; done
for F in start_ns led_end_ns end_ns; do [ -f "$T/admin/$F" ] && echo "ADMIN $F $(cat "$T/admin/$F")"; done
echo "== whole-file digests"
for H in hash_01 hash_02; do
  for F in start_ns end_ns rc; do [ -f "$S/$H.$F" ] && echo "ADMIN $H.$F $(cat "$S/$H.$F")"; done
  [ -f "$S/$H.txt" ] && sed "s/^/$H /" "$S/$H.txt"
done
echo "== compare (MATCH or DIFF)"
cmp_one() { if grep -qF "$1  $2" "$S/$3.txt" 2>/dev/null; then echo "MATCH $3 $2"; elif grep -qF "  $2" "$S/$3.txt" 2>/dev/null; then echo "DIFF $3 $2"; else echo "PENDING $3 $2"; fi; }
for H in hash_01 hash_02; do
  cmp_one b03f63cfe0be3b39689dbdeead8d574a65089ac9be8585b62a367c4f4c576d56 /home/thsxw/womd_recv_v1/densetnt_b_cl1308/densetnt_20261006_first30.bin $H
  cmp_one c010078825e1fbf20dc34d29d07656f54eff19ee3c50c9013aeb5165768bb5fc /home/thsxw/womd_recv_v1/densetnt_b_cl1308/densetnt_20261007_first30.bin $H
  cmp_one 4a889a44c431b4e6dcd58657d8b6271f867b9b012efe6f625631cdc54edaacb1 /home/thsxw/womd_recv_v1/densetnt_b_cl1308/densetnt_20261008_first30.bin $H
  cmp_one 0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_first30.bin $H
  cmp_one 35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261007_first30.bin $H
  cmp_one 64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261008_first30.bin $H
done
ps -eo pid,psr,ni,etime,args | grep -F "sha256sum /home/thsxw/womd_recv_v1/" | grep -v grep | cut -c1-160
date '+DATE %F %T %z'
