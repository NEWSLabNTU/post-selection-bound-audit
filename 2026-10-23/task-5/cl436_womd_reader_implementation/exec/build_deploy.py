"""Build a deterministic deploy tar of the CL436 reader with bound kernels (exact copies, SHA-checked)."""
import hashlib, io, os, sys, tarfile, base64
T5 = 'D:/Codex/2026-10-23/task-5'
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(os.path.dirname(HERE), 'code')
BOUND = {
    'cl131/__init__.py': (T5 + '/cl131_post_seed2_tools/tools/cl131/__init__.py', None),
    'cl131/scoring.py': (T5 + '/cl131_post_seed2_tools/tools/cl131/scoring.py', '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231'),
    'cl131/semantics.py': (T5 + '/cl131_post_seed2_tools/tools/cl131/semantics.py', 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289'),
    'frozen/statistics_core.py': (T5 + '/cl197_womd_probe_stage1/statistics_core.py', 'ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c'),
    'frozen/cl172_analysis.py': (T5 + '/cl197_womd_probe_stage1/bound_tools/cl172_analysis.py', '60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f'),
    'frozen/cl172_sampler.py': (T5 + '/cl197_womd_probe_stage1/bound_tools/cl172_sampler.py', 'e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08'),
    'frozen/cl155_posthoc.py': (T5 + '/cl197_womd_probe_stage1/bound_tools/cl155_posthoc.py', '4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640'),
    'frozen/cl152_desc.py': (T5 + '/cl197_womd_probe_stage1/bound_tools/cl152_desc.py', '072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59'),
    'scorer/ego_scorer.py': (T5 + '/cl197_womd_probe_stage1/bound_tools/ego_scorer.py', '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'),
    'scorer/reference_predictors.py': (T5 + '/cl197_womd_probe_stage1/bound_tools/reference_predictors.py', 'c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb'),
}
BOUND['receipts_real/cl211/final_summary.json'] = (T5 + '/cl211_womd_train_repilot/final_summary.json', '66630da45e460e0c5726d0a01b66fea68298e23c1cc4e7effd910f599329c42f')
BOUND['receipts_real/cl211/final_aggregate.json'] = (T5 + '/cl211_womd_train_repilot/final_aggregate.json', '02fd9f3cbcaf56f8e2f524eda5786e164ea0585b1ac4db5924a48b0d677aa6e2')
BOUND['governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'] = (T5 + '/cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md', '73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff')
for f in ('common.py', 'cache_build.py', 'ledger.py', 'invariants.py', 'native_rows.py', 'model_adapter.py', 'speed.py', 'predictor_quality.py', 'lw_report.py'):
    BOUND.setdefault('cl131/' + f, (T5 + '/cl131_post_seed2_tools/tools/cl131/' + f, None))
BOUND['cl308ref/cl308_kernel.py'] = (T5 + '/cl308_womd_noise_controls_presealing/wave1/code/cl308_kernel.py',
                                     '87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987')
# supplement 06: CL308's proposed wave-2 files (wave2_plan/proposed, plan 0dfcb4ea) for the acceptance check on 241
for f, h in (('cl308_common.py', '6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7'),
             ('cl308_config.json', 'd6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0'),
             ('sandbox.sh', 'c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f')):
    BOUND['receipts_real/cl308_wave2_proposed/' + f] = (T5 + '/cl308_womd_noise_controls_presealing/wave2_plan/proposed/' + f, h)
CL298 = T5 + '/cl298_womd_one_forward_port/exec/code'
for f in ('adapters.py', 'analysis_core.py', 'features.py', 'cl240_core.py', 'cl240_run.py', 'cl243_core.py', 'cl244_core.py', 'cl244_run.py',
          'cl245_core.py', 'cl245_run.py', 'cl247_core.py', 'cl248_core.py', 'cl253_core.py', 'cl253_run.py', 'cl259_core.py', 'cl290_core.py',
          'cl290_run.py', 'cl298_core.py', 'prepare_womd.py', 'stand_in.py'):
    BOUND['cl298/' + f] = (CL298 + '/' + f, None)

def sha(b): return hashlib.sha256(b).hexdigest()

def main(tarname):
    members = []
    for rel, (src, want) in sorted(BOUND.items()):
        b = open(src, 'rb').read()
        if want and sha(b) != want:
            raise SystemExit('bound mismatch ' + rel)
        members.append((rel, b))
    for d in ('womdr', 'standin'):
        for f in sorted(os.listdir(os.path.join(CODE, d))):
            if f.endswith('.py'):
                members.append((d + '/' + f, open(os.path.join(CODE, d, f), 'rb').read()))
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for rel, b in members:
            ti = tarfile.TarInfo(rel); ti.size = len(b); ti.mtime = 1795392000; ti.mode = 0o644
            t.addfile(ti, io.BytesIO(b))
    blob = buf.getvalue()
    open(os.path.join(HERE, 'stage', tarname), 'wb').write(blob)
    lines = [sha(blob) + '  ' + tarname] + [sha(b) + '  ' + rel for rel, b in members]
    open(os.path.join(HERE, 'stage', tarname + '.sha256'), 'w', newline='\n').write('\n'.join(lines) + '\n')
    return blob, sha(blob)

if __name__ == '__main__':
    blob, h = main(sys.argv[1])
    if len(sys.argv) > 3:
        tpl = open(os.path.join(HERE, 'remote', sys.argv[2]), encoding='utf-8').read()
        out = tpl.replace('__B64__', base64.b64encode(blob).decode()).replace('__TARSHA__', h).replace('__TAG__', sys.argv[4] if len(sys.argv) > 4 else 'dev').replace('__ARGS__', sys.argv[5] if len(sys.argv) > 5 else '')
        open(os.path.join(HERE, 'remote', sys.argv[3]), 'w', encoding='utf-8', newline='\n').write(out)
    print(h)
