# Read-only: the start receipts of the computed and running 0.1 m segments on 133, shortened.
for f in /var/tmp/thsxw_mtr_womd06_133_curves_20261212/reg_0p1m/seg_*/START_*.json; do echo "FILE $f"; head -c 2600 "$f"; echo; done
grep -hE 'DRIVER|SHA|sha' /var/tmp/thsxw_mtr_womd06_133_curves_20261212/logs/sq_reg_0p1m_seg_5250_5858_01.log | cut -c1-300 | head -n 8
echo "OLDQ"; tail -n 4 /var/tmp/thsxw_mtr_womd0608_noise_pkg_20261212/queue.log | cut -c1-300; echo READ_START_END
