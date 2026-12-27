F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
W=/home/thsxw/cl131/cl1005_multiobj/womd
sed -n 1,400p $F/control/formal_serial_controller.py | grep -n "env\|PY\|nice\|ionice\|PYTHONPATH\|Popen\|OMP\|CUDA" | cut -c1-260
echo "== ours"; cat $W/cl1135/env.sh 2>/dev/null || ls $W $W/code_v4 | head -60
ls /mnt/evo/thsxw/womd_eval/formal_v1/cache | head; sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python; readlink -f /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
grep -rn "wmo_sandbox\|env.sh" $W/*/env.sh 2>/dev/null | head; ls $W
