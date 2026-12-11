import sys, tempfile, json, subprocess
from pathlib import Path
import numpy as np
code = Path('outputs/coverage_analysis').resolve()
sys.path.insert(0, str(code))
from test_analysis import synthetic_rows
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp) / 'cache'
    entries, folds = [], {}
    rng = np.random.default_rng(8)
    for i in range(10):
        sid, f = str(i), i % 5
        entries.append(dict(scene_id=sid, N=20, group=f'g{i}', scenario_type='synthetic', location='test'))
        folds[sid] = f
        folder = root / 'folds' / str(f)
        feature = folder / 'features' / 'test'
        gain = root / 'prepared' / sid
        feature.mkdir(parents=True, exist_ok=True)
        gain.mkdir(parents=True, exist_ok=True)
        X = rng.normal(size=(36,184)).astype(np.float32)
        R = X.reshape(18,2,184)
        R[:,:,120:136] = rng.normal(size=(18,1,16)).astype(np.float32)
        R[:,:,136:152] = rng.normal(size=(1,2,16)).astype(np.float32)
        np.savez(feature / (sid+'.npz'), X=X)
        np.savez(gain/'gains.npz', D=np.full((18,2), .1), J0=1.)
    (root/'protocol.json').write_text(json.dumps(dict(entries=entries, folds=folds)))
    for f in range(5):
        (root/'folds'/str(f)/'splits.json').write_text(json.dumps({'outer_test':[str(i) for i in range(10) if i%5==f]}))
    row_file=Path(tmp)/'rows.json'
    row_file.write_text(json.dumps({'rows':synthetic_rows()}))
    out = Path(tmp)/'report'
    subprocess.run([sys.executable,str(code/'analyze_coverage.py'),'--rows',str(row_file),'--root',str(root),
                    '--out',str(out),'--seeds','1','2','--n-scenes','10','--draws','100'],check=True)
    summary=json.loads((out/'summary.json').read_text(encoding='utf-8'))
    assert np.isclose(summary['mean_delta'], -.005, rtol=0, atol=1e-12)
    assert (out/'robust_statistics.csv').exists()
    assert (out/'top_k_sensitivity.csv').exists()
    assert (out/'group_analysis.csv').exists()
    assert (out/'policy_rates.csv').exists()
    assert (out/'REPORT.md').exists()
    print('Synthetic full pipeline PASS; no synthetic deliverables retained')
