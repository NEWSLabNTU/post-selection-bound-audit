set -u
umask 077
# CL999F f_00 pre-launch check for attempt a1 (read only)
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
bad=0
say() { echo "$1"; case "$1" in *MISMATCH*|*FAIL*) bad=1;; esac; }
d=$(sha256sum -- "$W/code_r3/apply_heldout_r3.py" | cut -d" " -f1); if test "$d" = 93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824; then say "driver $d MATCH"; else say "driver $d MISMATCH"; fi
cd "$W/code_r3" || exit 4
if sha256sum -c --quiet <<'CHECK'; then say "34 code files MATCH"; else say "code files MISMATCH"; fi
32d8f4496c56ef0728e26a8839943ac29ef324251d21a8d4a49e88f7fcd9fbd4  actions.py
4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e  anchor_keys_v1.py
989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126  cl131/__init__.py
b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3  cl131/cache_build.py
26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa  cl131/common.py
d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0  cl131/invariants.py
45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5  cl131/ledger.py
a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4  cl131/lw_report.py
24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb  cl131/model_adapter.py
a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa  cl131/native_rows.py
e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e  cl131/predictor_quality.py
3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231  cl131/scoring.py
ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289  cl131/semantics.py
795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2  cl131/speed.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  cl162/__init__.py
933547dfeb81e5cd035ca8416772cae0f255fd37bece3e6b106a4d9cad1b6a60  cl162/core.py
aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5  cl162/features_v1.py
00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40  cl240_core.py
5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8  cl243_core.py
97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c  cl244_core.py
4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db  cl247_core.py
2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de  cl248_core.py
e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2  cl253_core.py
1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68  cl259_core.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  cl449/__init__.py
14c2502820994812c5d12ec948f116c9485344597e5fb7b897f1cbc7667aa3e0  cl449/inputs.py
926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156  coverage_v1.py
7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6  displacement.py
a70bbb59888034f92080c986fdea61a15240790fdce65c0dfd51397224c8155b  first_round_refs.py
0f01d7a8cab65443ca26f3a21c983cc41cce66003dfb0555d9dfbafe802e6978  handoff.py
04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300  load_heldout.py
48fb4c1fbadd5172b0792796f4836a63ce814f29bbf1de6821ace1dafdfa68d4  prejoin.py
0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1  prelabel.py
3a4cc47728de39d0a45169882d4fb46a4632d3028baf03f7c0e7aa806b2a1c2e  read_isolation_retry.py
CHECK
c=$(find . -type f | wc -l); if test "$c" -eq 35; then say "code root files $c MATCH"; else say "code root files $c MISMATCH"; fi
d=$(sha256sum -- "/home/thsxw/cl999_ho7b_decision/inputs/config_ho7b_real.json" | cut -d" " -f1); if test "$d" = 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6; then say "config $d MATCH"; else say "config $d MISMATCH"; fi
if test "$(cat /home/thsxw/cl999_ho7b_decision/inputs/config_ho7b_real.json.sha256)" = 8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6; then say "config .sha256 file MATCH"; else say "config .sha256 file MISMATCH"; fi
if test ! -e "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1"; then say "private root a1 absent: PASS"; else say "private root a1 exists: FAIL"; fi
case "/home/thsxw/cl999_ho7b_decision/private_ho7b_a1/" in "$W/inputs/"*) say "private root inside W/inputs: FAIL";; *) say "private root outside W/inputs: PASS";; esac
if test ! -e "/home/thsxw/cl999_ho7b_decision/run_a1.exit"; then say "exit file absent: PASS"; else say "exit file exists: FAIL"; fi
if test -f "/home/thsxw/cl999_ho7b_decision/inputs/denied_probe_cl999a.txt" && cat -- "/home/thsxw/cl999_ho7b_decision/inputs/denied_probe_cl999a.txt" > /dev/null; then say "denied probe present and readable: PASS"; else say "denied probe: FAIL"; fi
if command -v strace >/dev/null; then say "strace present: PASS"; else say "strace: FAIL"; fi
if test -x /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python; then say "python present: PASS"; else say "python: FAIL"; fi
if test $bad -eq 0; then echo "PRECHECK PASS"; else echo "PRECHECK FAIL"; fi
