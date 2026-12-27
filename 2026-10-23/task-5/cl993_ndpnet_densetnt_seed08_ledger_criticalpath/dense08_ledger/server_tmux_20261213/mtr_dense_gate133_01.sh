nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
# Read-only: how the MTR shared queue on 133 treats a running DenseTNT ledger, and its per-segment space gate.
D=/var/tmp/thsxw_mtr_womd06_133_curves_20261212; S=/var/tmp/thsxw_mtr_womd_share_pkg_20261212
echo "--- dense lines"; grep -nEi 'dense' $S/share_queue_r1.sh $D/tools/noise_reg_driver.sh | cut -c1-420
echo "--- space gate"; cut -c1-240 $D/tools/space_gate_r2.py | head -70
echo "--- current driver log"; tail -n 6 $D/logs/sq_reg_0p1m_seg_3000_3750_01.log | cut -c1-260
date -Is; df -B1 --output=avail /var/tmp | tail -1
