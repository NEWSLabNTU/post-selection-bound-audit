date -Is
C=$(python3 -c "import json;print(json.load(open('/home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4/config_real.json'))['real']['stage0_code'])")
echo $C; ls -la $C | head -30; sha256sum $C/window_candidates_stage0_v2.py; cat $C/window_candidates_stage0_v2.py
cat /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh
