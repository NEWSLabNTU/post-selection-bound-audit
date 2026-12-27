"""PC, research 11. Waits for the byte scan on 243 (read-only looks through ssh_log.py), then returns. usage: python -B wait_scan_01.py <T5> <first wait minutes> <step minutes> <looks>"""
import subprocess, sys, time
T, first, step, looks = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
time.sleep(first * 60)
for i in range(looks):
    r = subprocess.run([sys.executable, '-B', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.243', '--script', 'cl1329_keyan11/ndp243/fourwin/scan4_01.sh', '--timeout', '60'], cwd=T, capture_output=True, text=True, encoding='utf-8', errors='replace')
    last = (r.stdout + r.stderr).strip().splitlines(); print(time.strftime('%H:%M:%S'), ' ; '.join(last[-4:])[:900], flush=True)
    if any('TABLES rc=' in x or 'CHAIN_END' in x for x in last): print('SCAN_ENDED', flush=True); sys.exit(0)
    time.sleep(step * 60)
print('SCAN_STILL_RUNNING', flush=True)
