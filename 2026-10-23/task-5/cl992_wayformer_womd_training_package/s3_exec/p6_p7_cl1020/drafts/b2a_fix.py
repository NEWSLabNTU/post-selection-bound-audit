from pathlib import Path
s = Path('drafts/B2A_filled.md').read_bytes().decode()
for a, b in (("- **Pool:** every object with a valid frame in 0 to 20, as in `history.py`. Candidates", "- **Pool:** every object with a valid frame in 0 to 20, as in `history.py` [C05][C06]. Candidates"),
             ("Two earlier runs failed on faults of my new program: the refusal text was hidden, then one row-count check expected the wrong padding (36 tracks, 33 in the pool). Both versions and consoles are kept [C17][C18].",
              "Two earlier runs failed on faults of my new program [C17][C18]. The first hid the refusal text; the second had a wrong row count in one of my new checks (the native program pads to all 36 tracks, the pool has 33). I corrected both; the old versions and consoles are kept [C17][C18]."),
             ("```access\n", """## 4 What part B needs

CL807's R version can be used almost as it is [C32]. One file is missing from my access block: the draw kernels it binds by digest, `T5\\cl286_noise_controls_execution\\stageB\\code\\cl286_forward.py` (71361670...) [C33]. Please add it as read-only; I have not opened it.
The rebinding changes the window ordinals: CL807 orders the digests of the window keys, the WOMD module orders the raw scenario_id [C34][C35].

```access
"""),
             ("N01 | nocode", """C32 | sha | T5\\cl807_wayformer_noise_production\\code\\cl807_forward.py | FWD
C33 | line | T5\\cl807_wayformer_noise_production\\code\\cl807_frozen.py | ? | contains "FORWARD_SHA = '713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2'"
C34 | line | T5\\cl807_wayformer_noise_production\\code\\cl807_forward.py | ? | contains "ordered = sorted((row['window_id'] for row in rows), key=lambda wid: wid.encode('utf-8'))"
C35 | line | T5\\cl443_wayformer_plan_v0_3\\out\\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | ? | contains "用资格过滤前全集按 scenario_id 原 UTF-8 字节序从零编号"
N01 | nocode"""),
             ("READ   | pc  | T5\\cl443_wayformer_plan_v0_3\n", "READ   | pc  | T5\\cl443_wayformer_plan_v0_3\nREAD   | pc  | T5\\cl807_wayformer_noise_production\n")):
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
import hashlib
s = s.replace('| FWD', '| ' + hashlib.sha256(Path('../../../cl807_wayformer_noise_production/code/cl807_forward.py').read_bytes()).hexdigest())
Path('drafts/B2A_draft2.md').write_bytes(s.encode())
