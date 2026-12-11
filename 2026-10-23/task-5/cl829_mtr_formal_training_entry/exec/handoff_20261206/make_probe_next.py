"""Write the read-only failure probe for attempt T+1 from probe_a00TT_exit_readback.sh (night watch 2026-12-07).
Old pids are read from the attempt-T launch call, new pids from the attempt-(T+1) launch call: the serial driver pid
from recovery<k>/observed/<call>/serial_launch.json, the native child pid from that call's CL829_CUDA_READBACK line.
usage: python -B make_probe_next.py T LAUNCH_CALL_T LAUNCH_CALL_T1   (writes probe_a00<T+1>_exit_readback.sh, exclusive)
"""
import hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())


def pids(attempt, call):
    driver = json.loads((HERE / ('recovery%d/observed/%d/serial_launch.json' % (attempt, call))).read_bytes())['pid']
    line, = [l for l in (T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%d_10.4.42.241/stdout.txt' % call)).read_text(encoding='utf-8').splitlines()
             if l.startswith('CL829_CUDA_READBACK ')]
    r = json.loads(line.split(' ', 1)[1])
    assert r['serial_launch']['pid'] == driver
    return str(driver), str(r['launch']['pid'])


def main():
    T, c_old, c_new = map(int, sys.argv[1:4])
    N = T + 1
    od, oc = pids(T, c_old)
    nd, nc = pids(N, c_new)
    mapping = {'fr%d' % T: 'fr%d' % N, 'a%04d' % T: 'a%04d' % N, 'A%04d' % T: 'A%04d' % N, 'a%04d' % (T - 1): 'a%04d' % T,
               od: nd, oc: nc}
    text = (HERE / ('probe_a%04d_exit_readback.sh' % T)).read_text(encoding='utf-8')
    missing = [k for k in mapping if k not in text]
    assert not missing, missing
    out = re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)
    target = HERE / ('probe_a%04d_exit_readback.sh' % N)
    with target.open('xb') as f:
        f.write(out.encode())
    print(target.name, hashlib.sha256(out.encode()).hexdigest(), 'old pids', od, oc, 'new pids', nd, nc)


if __name__ == '__main__':
    main()
