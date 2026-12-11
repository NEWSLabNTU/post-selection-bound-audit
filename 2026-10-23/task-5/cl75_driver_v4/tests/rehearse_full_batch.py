"""Full-batch rehearsal of the S / E_recalc check (expected_set.py) for timing and memory, locally.
3,617 scenes (batch 8's count): the 6 real local scenes, each extended to 81 frames once (rehearsal_env.extend_to_81),
then written as 3,617 distinct files, each with its own scenario_id (export names must be unique, as in a real
batch manifest; a first attempt with hard links shared 6 names and the worker correctly rejected the rest).  The worker runs in a
subprocess exactly as in the worker tests (real bound UniTraj / MetaDrive / ScenarioNet code, stand-in checker);
the parent samples the worker's resident set and peak working set every 0.25 s with psutil.
Caveats recorded in the output: Windows host, 3,617 distinct files written just before the run (likely in the page
cache; the server reads them from disk), stand-in checker (the real checker also hashes the 23 GB 0.h5 and reads every scene)."""
import json
import os
import pickle
import platform
import shutil
import sys
import time
from pathlib import Path

import psutil

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rehearsal_env as RE  # noqa: E402

N = 3617


def main():
    root = HERE.parent / ('rehearsal_tmp_%d' % time.time_ns())  # same volume as the real scenes (hard links)
    out_path = HERE.parent / 'evidence' / 'rehearsal' / 'full_batch_timing.json'
    out_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        prepared = root / 'prepared'
        prepared.mkdir(parents=True)
        sys.path.insert(0, str(RE.build_stubs(root / 'prep_stubs')))
        from metadrive.scenario.scenario_description import ScenarioDescription as SD
        srcs = []
        for p in RE.SCENES:
            data = pickle.loads(p.read_bytes())
            RE.extend_to_81(data, SD)
            dst = prepared / p.name
            dst.write_bytes(pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL))
            srcs.append(dst)
        t_setup = time.time()
        def unique(k):
            def modify(data):
                sid = '%s%05d' % (str(data['metadata']['scenario_id'])[:11], k)
                data['metadata']['scenario_id'] = data['metadata']['id'] = data['metadata']['scenario_token'] = sid
                data['id'] = sid
            return modify
        env = RE.Rehearsal(root / 'env', [(srcs[k % len(srcs)], unique(k)) for k in range(N)])
        setup_seconds = round(time.time() - t_setup, 1)
        output = env.tmp / 'expected_set.json'
        proc, plan_sha = env.run(output, popen=True)
        ps = psutil.Process(proc.pid)
        peak_rss = peak_wset = 0
        t0 = time.time()
        while proc.poll() is None:
            try:
                mi = ps.memory_info()
                peak_rss = max(peak_rss, mi.rss)
                peak_wset = max(peak_wset, getattr(mi, 'peak_wset', 0))
                cpu = ps.cpu_times()
            except psutil.Error:
                pass
            time.sleep(0.25)
        wall = time.time() - t0
        stdout, stderr = proc.communicate()
        es = json.loads(output.read_text(encoding='utf-8'))
        assert es['scenes']['read'] == N and not es['scenes']['failures'], es['scenes']['failures'][:3]
        result = {
            'scenes': N, 'distinct_scene_contents': len(srcs), 'scene_bytes': sorted(p.stat().st_size for p in srcs),
            'returncode': proc.returncode, 'worker_stdout_tail': stdout.decode('utf-8', 'replace')[-500:],
            'wall_seconds': round(wall, 1), 'worker_timing': es['timing'],
            'per_scene_scan_seconds': round(es['timing']['scan_seconds'] / N, 4),
            'peak_rss_bytes': peak_rss, 'peak_working_set_bytes': peak_wset,
            'cpu_user_seconds': round(cpu.user, 1), 'cpu_system_seconds': round(cpu.system, 1),
            'S_triples': es['S']['triples'], 'tracks_compared': es['numeric']['tracks_compared'],
            'membership_mismatches': es['membership']['mismatch_count'], 'out_of_rule': es['numeric']['out_of_rule_count'],
            'within_tolerance': es['numeric']['within_tolerance'], 'expected_set_bytes': output.stat().st_size,
            'setup_seconds': setup_seconds, 'host': {'platform': platform.platform(), 'python': sys.version.split()[0],
                                                     'cpu_count': os.cpu_count(), 'threads_env': 'OMP/MKL/OPENBLAS = 1'},
            'scenes_read': es['scenes']['read'], 'scene_failures': len(es['scenes']['failures']),
            'caveats': ['Windows host, not the server', '3,617 distinct files written just before the run (page cache likely warm)',
                        'stand-in checker (no 23 GB 0.h5 hash, no scene re-read); server checker time is separate',
                        'h5py / omegaconf / hydra / metadrive file reader / visualization are stand-ins; preprocess, '
                        'trajectory_filter, get_object_summary, read_scenario and torch import are the real ones']}
        out_path.write_text(json.dumps(result, indent=1, sort_keys=True), encoding='utf-8')
        print(json.dumps(result, indent=1, sort_keys=True))
    finally:
        shutil.rmtree(root, ignore_errors=True)  # rehearsal scratch only (prepared copies and their 3,617 variants)


if __name__ == '__main__':
    main()
