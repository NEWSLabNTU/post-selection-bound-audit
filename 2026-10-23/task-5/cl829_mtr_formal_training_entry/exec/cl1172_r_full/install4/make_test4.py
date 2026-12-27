"""The install test for r4: the r3 install first (the state of 241 now), then r4."""
from pathlib import Path
s = Path("../install/test_install_pc.sh").read_text(encoding="utf-8")
L = s.splitlines(1); i = next(k for k, x in enumerate(L) if x.startswith("for f in install_r3.sh"))
j = next(k for k, x in enumerate(L) if x.startswith('bash -s resume < $T/resume_241_r3.sh > $T/o0'))
body = "".join(L[i:]).replace("v2/zero_share.py", "v3/zero_share.py").replace("v2/verify_zero_seg.py", "v3/verify_zero_seg.py").replace("zero_share_v1_a757cb5a.py $B/build_03/pkg_241/zero_share.py", "zero_share_v2_cf486210.py $H/../v2/zero_share.py")
body = body.replace("verify_zero_seg_v1_a9e6c7ab.py $B/build_03/pkg_241/verify_zero_seg.py", "verify_zero_seg_v2_ab892f4d.py $H/../v2/verify_zero_seg.py").replace("_r3.sh", "_r4.sh").replace("_R3.txt", "_R4.txt").replace("r3_cl1172", "r4_top1_last").replace("STOP_ALL_20261214_R_LIMIT_lifted_by_CL1172", "STOP_ALL_20261214_TOP1_LAST_BATCH_lifted")
B = body.splitlines(1)
for k, x in enumerate(B):
    if x.startswith('echo "241g1 2026-12-14T11:32:48'):
        B[k] = 'echo "241g1 2026-12-14T13:55:46+0800 zero 06 750 1500: __ZERO_CHECK_FAILED __R_: __above_1e-3_: false" > $X/run_s06/STOP_ALL\n'
    if x.startswith("echo '2026 ZQ_STOP zero 06 750"):
        B[k] = 'grep " ZQ_STOP zero 06 750 1500: " "$H/../../cl1186_run/records/LOOK_STOP_01.txt" | tail -n 1 > $X/run_s06_gpu1b/queue.log; echo "2026 ZQ_STEP 06_order_certificate" > $X/run_s06/queue.log\n'
    if x.startswith("bash -s resume") and "/o0 " in x:
        B[k] = 'sed "s#^X=/home/thsxw/mtr_formal_241/cl1138_gpu1#X=$X#" $H/../install/install_r3.sh > $T/i3.sh; for p in 241_06 241_08; do bash -s $p < $T/i3.sh > $T/i3_$p 2>&1; [ $? = 0 ]; case_ $? "r3 of $p first, as on 241"; done\n' + x
Path("test_install4_pc.sh").write_bytes(("".join(L[:i]) + "".join(B)).encode())
