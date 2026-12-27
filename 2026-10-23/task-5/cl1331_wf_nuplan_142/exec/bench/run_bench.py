"""PC side: run bench_drive.py on both hosts at once through the two logged wrappers.
usage: python run_bench.py TAG MODE ROUNDS [reverse]   (default direction 142 -> 241)"""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
T5 = HERE.parents[2]
W = {'142': (T5 / 'cl471_wayformer_training/remote/ssh142.py', '10.2.15.142'),
     '241': (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.241')}
tag, mode, rounds = sys.argv[1:4]
src = '241' if 'reverse' in sys.argv else '142'
code = (HERE / 'bench_drive.py').read_text(encoding='utf-8')
base = '/home/thsxw/labdrive_home/CL1331_WF_' + tag
jobs = []
for h, (tool, ip) in W.items():
    role = 'send' if h == src else 'recv'
    sh = "nvidia-smi -L >/dev/null\nmkdir -p -m 700 %s\npython3 -I -B - %s %s %s %s <<'PYEND'\n%s\nPYEND\n" % (base, role, base, mode, rounds, code)
    p = HERE / ('req_%s_%s_%s_%s.sh' % (tag, mode, src, h))
    p.write_bytes(sh.encode())
    jobs.append(subprocess.Popen([sys.executable, str(tool), ip, '--script', str(p), '--timeout', '75'],
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT))
for j in jobs:
    print(j.communicate()[0].decode('utf-8', 'replace').strip())
