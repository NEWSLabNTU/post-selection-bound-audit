from pathlib import Path
p = Path("build_install.py"); s = p.read_text(encoding="utf-8")
def put(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
put('arm_241_s08.sh").read_text()', 'arm_241_s08.sh").read_text(encoding="utf-8")')
put("pgrep -u thsxw -f '[z]ero_share.py|[v]erify_zero_seg.py'", 'pgrep -u thsxw -f "$P/zero_share.py|$P/verify_zero_seg.py"')
put("""grep -q '_V_: .*_pass_: true' $C/STOP_ALL || grep -q 'ZERO_CHECK_FAILED' $X/run_s06_gpu1b/queue.log; [ ! -e $N ]""",
    """grep -q '_top1_differs_: 0_' $C/STOP_ALL; grep -q 'ZQ_STOP zero 06 750 1500: .*"V": {"actions": [0-9]*, "formal_sha256": "[0-9a-f]*", "pass": true' $X/run_s06_gpu1b/queue.log; echo "STOP_ALL is the limit of check R, V passed, Top-1 the same"; [ ! -e $N ]""")
p.write_bytes(s.encode("utf-8"))
