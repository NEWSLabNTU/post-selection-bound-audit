"""CL217: compare the 241 read-only output (ssh_241_stdout.txt) with the SHAs registered in local dispatches/reports.
usage: python -I -B cl217_compare_241.py ssh_241_stdout.txt T5_ROOT
Only reads files; prints JSON.
"""
import json
import os
import re
import sys

R = '/home/thsxw/cl131'
C7, C8 = R + '/formal_s20261007', R + '/formal_s20261008'
DEV = '/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133'
# path -> (expected sha, where the expected value is registered)
EXP = {
    DEV + '/h5_b1/0.h5': ('ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa', 'cl178 s1_launch.template.sh:29'),
    DEV + '/h5_b1/provenance.jsonl': ('06a8e24cda9a623c5c0ded4a8622e1837abcf58184be564c848903185f8e3173', 'cl178 s1_launch.template.sh:20'),
    DEV + '/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json': ('31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75', 'cl178 s1_launch.template.sh:21'),
    C7 + '/cache_v2/HEADER.json': ('b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002', 'cl178 s1_launch.template.sh:19'),
    C7 + '/cache_v2/WINDOWS.jsonl': ('0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57', 'REPORT_CL165.md:35'),
    C7 + '/ledger/HEADER.json': ('26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e', 'cl178 s1_launch.template.sh:17'),
    C8 + '/ledger/HEADER.json': ('9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42', 'PROMPT_CL167:18'),
    C8 + '/code/bound_seed2.json': ('f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6', 'cl178 s1_launch.template.sh:26'),
    C8 + '/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md': ('9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd', 'PROMPT_CL182_v3:19'),
    R + '/cl149_gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md': ('9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd', 'PROMPT_CL182_v3:19'),
    C8 + '/cl167/inputs/development_v2_full_recordings.csv': ('8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df', 'cl178 s1_launch.template.sh:22'),
    C8 + '/cl167/inputs/a3_783.csv': ('b40aafc4dd72ec5abfb251dd8af8aeb876dc87c73397596c396a940b2691070d', 'cl167 s_tests.template.sh:17'),
    C8 + '/cl167/stat_inference.py': ('f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df', 'cl178 s1_launch.template.sh:23'),
    C8 + '/cl167/cl100_f3_scorer/ego_scorer.py': ('2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5', 'cl178 s1_launch.template.sh:24'),
    C8 + '/cl167/cl100_f3_scorer/reference_predictors.py': ('c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb', 'cl178 s1_launch.template.sh:25'),
    C8 + '/cl167/cl152_desc.py': ('072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59', 'PROMPT_CL167:21'),
    C8 + '/cl167/cl167_wrap.py': ('cb7b0d3826419ab6ecf28a53c1ec11a700c3cd76510d43f2b08fc5fa3b5668c4', 'REPORT_CL167:14'),
    C8 + '/cl167/scoring/out/actions.csv': ('1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884', 'REPORT_CL167:248'),
    C8 + '/cl167/scoring/out/windows.csv': ('7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736', 'REPORT_CL167:255'),
    C8 + '/cl167/scoring/out/SUMMARY.json': ('ec5bb26fb5f44e93157b84e72d2d8fa89fe5fa491e94e1a6d5418ba461801ad0', 'REPORT_CL167:256'),
    C8 + '/cl167/desc/out/window_quantities.csv': ('31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d', 'REPORT_CL167:264'),
    C8 + '/cl167/desc/out/T1_B1.csv': ('630c9a2cd42f1eaded9074ee0eae0b0620196cfaca854927b21c116856473f8e', 'REPORT_CL167:257'),
    C8 + '/cl167/desc/out/BANDS.json': ('1d524b307217c1b87cdf7df1ac0762509d0759ab8fbc8e1517e5aa74a2d867fd', 'REPORT_CL167:262'),
    C8 + '/cl167/desc/out/T2_B2.csv': ('ff8b9a16f6c7965b8aa06b4dcfdf59398e7a0d2215c0828889c259b3e85fe75a', 'REPORT_CL167:258'),
    C8 + '/cl167/desc/out/T3_B4.csv': ('4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615', 'REPORT_CL167:259'),
    R + '/cl151_scoring/out/windows.csv': ('01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe', 'CONVERTER_BINDING:42'),
    R + '/cl151_scoring/out/actions.csv': ('c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be', 'CONVERTER_BINDING:42'),
    R + '/cl151_scoring/out/SUMMARY.json': ('2b388be6e84d961c38f7e260d25c67c8d362ccb0141ccb1a2206f3132b9130f2', 'cl169 s_launch.template.sh:26'),
    R + '/cl151_scoring/cl100_f3_scorer/ego_scorer.py': ('2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5', 'cl169 s_launch.template.sh:40'),
    R + '/cl151_scoring/cl100_f3_scorer/reference_predictors.py': ('c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb', 'cl169 s_launch.template.sh:41'),
    R + '/cl152_desc/out/window_quantities.csv': ('bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767', 'cl178 s1_launch.template.sh:27'),
    R + '/cl152_desc/out/T1_B1.csv': ('f2b12f726994726ad575fd245d76448580b3fb3e40bc8b39d0e5c99f58bc1f67', 'SHA256SUMS_CL152.txt'),
    R + '/cl152_desc/out/BANDS.json': ('434a29d66dbeca9781ba9d17376fabc25add9af6dcb15e026cbbbe8e0cfdc0c5', 'cl169 s_launch.template.sh:28'),
    R + '/cl152_desc/out/T2_B2.csv': ('4c3d96c354419cffbc4b7a37e913fd2f67228943d20457fb4e2cc6ca96535994', 'cl169 s_launch.template.sh:29'),
    R + '/cl152_desc/out/T3_B4.csv': ('5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649', 'cl169 s_launch.template.sh:30'),
    R + '/cl155_posthoc/cl155_posthoc.py': ('4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640', 'ADDENDUM_07:14'),
    R + '/cl155_posthoc/out/T4_A4_cross_metric.csv': ('10089f6cf4ebacc63cf8d97d193aba32c01df1a2c17afffc89c33d1aee04df7f', 'cl169 s_launch.template.sh:31'),
    R + '/cl158_posthoc2/cl158_posthoc2.py': ('596cd7dff958da4f83b49276ec65457ef224d81f4df35d40d7849fc6f0388f7e', 'ADDENDUM_07:14'),
    R + '/cl169_posthoc_s3/store/store_s2.npz': ('b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65', 'CONVERTER_BINDING:42'),
    R + '/cl169_posthoc_s3/store/store_s3.npz': ('75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0', 'CONVERTER_BINDING:43'),
    R + '/cl169_posthoc_s3/store/store_s2.sha256': ('b914f72ac9c5f320bfeb5854f6a8c5a9794d5c9ba758477864ffd33b8a31fc26', 'SHA256SUMS_CL169.txt'),
    R + '/cl169_posthoc_s3/store/store_s3.sha256': ('3b9115c42c0bcc75dd8b8efa2c27b816f6a257ed0971f9fcdb3113110bfd5a9b', 'SHA256SUMS_CL169.txt'),
    R + '/cl169_posthoc_s3/cl169_store.py': ('cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959', 'ADDENDUM_07:14'),
    R + '/cl169_posthoc_s3/cl169_wrap155.py': ('6fcc94cfc2de1d2b665d931ca730577cb71c425d1d5dd8829d174ec36a6e4a14', 'ADDENDUM_07:14'),
    R + '/cl169_posthoc_s3/cl169_wrap158.py': ('ec35068a9a60d5847aa1f7a554edc63e69ba6790a1c004d70cb96eaca994fd15', 'ADDENDUM_07:14'),
    R + '/cl172_additivity/sampler/cl172_sampler.py': ('e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08', 'PROMPT_CL183_v3:26 / WRAPPER_BINDING:24'),
    R + '/cl172_additivity/run/cl172_run.py': ('33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449', 'WRAPPER_BINDING:23'),
    R + '/cl172_additivity/run/cl172_analysis.py': ('60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f', 'PROMPT_CL183_v3:26'),
    R + '/cl172_additivity/run/s2_r1/PER_WINDOW_B7_s2.csv': ('816586c3a030d076fafc81b6f1d565d48cc9fe8fc6e9a1c74aa81d6c9e1d05cb', 'SHA256SUMS_CL172.txt'),
    R + '/cl172_additivity/run/s3_r1/PER_WINDOW_B7_s3.csv': ('a40228d9cbc3c3b998195882451e7798eb129247e64027e453cfe6fccb0de916', 'cl176 s_run.sh:22'),
    R + '/cl168_cross_seed/cl168_cross.py': ('ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902', 'SHA256SUMS_CL168.txt / WRAPPER_BINDING:21'),
    R + '/cl168_cross_seed/cl152_desc.py': ('072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59', 'cl176 s_run.sh:14'),
    R + '/cl168_cross_seed/stat_inference.py': ('f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df', 'cl176 s_run.sh:15'),
    R + '/cl168_cross_seed/inputs/development_v2_full_recordings.csv': ('8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df', 'cl176 s_run.sh:16'),
    R + '/cl168_cross_seed/cl100_f3_scorer/ego_scorer.py': ('2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5', 'REPORT_CL189:18'),
    R + '/cl168_cross_seed/out/T3_oracle_transfer.csv': ('44e693ac92d80100ce00f653006ba81f18e67487caf43d5674a6909afd75c897', 'SHA256SUMS_CL168.txt'),
    R + '/cl168_cross_seed/out/T4_supplement_posthoc.csv': ('febcb2b6164a143bf5beb2a2595c37433db273ca885409595f4d26780d8bcd39', 'SHA256SUMS_CL168.txt'),
    R + '/cl178_b6/cl178_b6.py': ('ad152d17a84eff6983999817a932c8e1cc4f05a0f99ed749408f31a296bba495', 'SHA256SUMS_CL178.txt'),
    R + '/cl178_b6/s2/run1/records.csv': ('428796bdc37c3ec312af925120aebaf5b551d90b076fd11ae9f84201260d06e4', 'REPORT_CL178:92'),
    R + '/cl178_b6/s3/run1/records.csv': ('242e06e3776ec59b7cebd24f0dadbedad844b454416c01dcf99b6424728d643d', 'REPORT_CL178:93'),
    R + '/cl178_b6/s2/run1/SUMMARY.json': ('252a2c4c4924982541145fa5dd27b4e705b614a079296c0e6bc237a51176a3d0', 'REPORT_CL178:99'),
    R + '/cl178_b6/s3/run1/SUMMARY.json': ('a6b1b53234fbe1ef6b1d73b09bc328faf8271ec75a91620b29ec966fcf9a8c62', 'REPORT_CL178:100'),
    R + '/cl173_converter/code/cl173/convert.py': ('42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233', 'CONVERTER_BINDING:11'),
    R + '/cl173_converter/code/cl173/assemble.py': ('abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1', 'CONVERTER_BINDING:12'),
    R + '/cl173_converter/code/cl173/common.py': ('429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50', 'CONVERTER_BINDING:13'),
    R + '/cl173_converter/slices/s20261007_slice/HEADER.json': ('55893d086de0fdd4ec7c99c1a204d4140e8c71130f5b3e7d127b43a0229a4af2', 'REPORT_CL173:207'),
    R + '/cl173_converter/slices/s20261008_slice/HEADER.json': ('30ce6ac2ec8c2ff00fcfa9e2065854e342df065e38ef9213568a4a08c6fb5f46', 'REPORT_CL173:208'),
    R + '/policy_pipeline_v1_0/features/MANIFEST.json': ('9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed', 'CONVERTER_BINDING:45'),
}
# path layout error of the CL217 script itself (deployed under src/cl189_cross_seed_wrappers/, see s_launch.template.sh:9,23)
SCRIPT_PATH_ERROR = {R + '/cl189_wrappers/' + f for f in ('wrap_cl168.py', 'wrap_cl176.py', 'cl189_compare.py', 'cl189_real_tests.py')}


def section(lines, name):
    out, on = [], False
    for ln in lines:
        if ln.startswith('=== '):
            on = ln[4:].strip() == name
            continue
        if on:
            out.append(ln)
    return out


def main(stdout_path, t5):
    lines = open(stdout_path, encoding='utf-8').read().splitlines()
    got = {}
    for ln in lines:
        m = re.match(r'^([0-9a-f]{64}|MISSING)  (/\S+)$', ln)
        if m:
            got[m.group(2)] = m.group(1)
    rows = []
    for p, (want, src) in sorted(EXP.items()):
        g = got.get(p, 'NOT_IN_OUTPUT')
        rows.append({'path': p, 'expected': want, 'registered_in': src, 'actual': g, 'ok': g == want})
    extra = sorted(p for p in got if p not in EXP)
    # seed-2 code tree vs CL165 copy list
    code_local = {}
    for ln in open(os.path.join(t5, 'cl165_seed3_formal_labelfree', 'results', 'out', 's2_code_dst_sha.txt'), encoding='utf-8'):
        s, f = ln.split(None, 1)
        code_local[f.strip()] = s
    code_remote = {}
    for ln in section(lines, 'sha_dir seed2 code'):
        s, f = ln.split(None, 1)
        code_remote[f.strip()] = s
    # cl176 r1 vs local results/r1.sha256
    r1_local = dict((f.strip(), s) for s, f in (ln.split(None, 1) for ln in open(os.path.join(t5, 'cl176_cross_seed_additivity', 'results', 'r1.sha256'), encoding='utf-8')))
    r1_remote = dict((f.strip(), s) for s, f in (ln.split(None, 1) for ln in section(lines, 'sha_dir cl176 r1')))
    bound = section(lines, 'bound_seed2 files under UR')
    res = {'n_expected': len(rows), 'n_ok': sum(r['ok'] for r in rows),
           'not_ok': [r for r in rows if not r['ok']],
           'unexpected_paths_in_output': [{'path': p, 'actual': got[p], 'script_path_error': p in SCRIPT_PATH_ERROR} for p in extra],
           'seed2_code_tree_equal_to_CL165_list': code_local == code_remote, 'seed2_code_files': len(code_remote),
           'cl176_r1_equal_to_local_r1_sha256': r1_local == r1_remote, 'cl176_r1_files': len(r1_remote),
           'bound_seed2_under_UR': {'n': len(bound), 'all_ok': bool(bound) and all(b.endswith(' OK') for b in bound)},
           'rows': rows}
    print(json.dumps(res, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
