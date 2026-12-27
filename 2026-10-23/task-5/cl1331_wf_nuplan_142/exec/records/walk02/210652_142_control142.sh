nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206_walk_02
sed -n '1,140p' $R/code/control04.py
D=/tmp3/thsxw_wf/cl788/full02_20261130_r6; ls -la --time-sort $D/seed_20261007 2>/dev/null | head -20 || ls -lat $D/seed_20261007 | head -20
ls -lat --time-style=full-iso $D/seed_20261007 $D/seed_20261006 | cut -c20-140 | head -40
ls -lt --time-style=full-iso $D/seed_20261007/formal | sed -n '2p;$p'