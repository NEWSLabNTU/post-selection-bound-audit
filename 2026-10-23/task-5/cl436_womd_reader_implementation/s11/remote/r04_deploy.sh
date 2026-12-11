nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u -C
R=/home/thsxw/cl436_womd_reader; D=$R/dev_32; TS=$R/tests_s11
for p in $TS $R/t11 $R/t11.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done
command -v patch > /dev/null || { echo "STOP: no patch tool"; exit 3; }
echo "fef01a58588849851d8252301b856a3be840a7bad0ff39cf42539ca88f7a110b  $D/standin/cohort.py" | sha256sum -c - || { echo "STOP: generator source"; exit 4; }
mkdir $TS || exit 3
cat > $TS/dev32.tar.sha256 <<'CL436_S11_PAYLOAD_5C2E'
9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b  dev32.tar
989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126  cl131/__init__.py
b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3  cl131/cache_build.py
26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa  cl131/common.py
d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0  cl131/invariants.py
45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5  cl131/ledger.py
a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4  cl131/lw_report.py
24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb  cl131/model_adapter.py
a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa  cl131/native_rows.py
e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e  cl131/predictor_quality.py
3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231  cl131/scoring.py
ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289  cl131/semantics.py
795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2  cl131/speed.py
3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481  cl298/adapters.py
7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267  cl298/analysis_core.py
00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40  cl298/cl240_core.py
59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad  cl298/cl240_run.py
5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8  cl298/cl243_core.py
97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c  cl298/cl244_core.py
667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702  cl298/cl244_run.py
d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb  cl298/cl245_core.py
8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096  cl298/cl245_run.py
4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db  cl298/cl247_core.py
2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de  cl298/cl248_core.py
e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2  cl298/cl253_core.py
d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f  cl298/cl253_run.py
1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68  cl298/cl259_core.py
55afd31a10da03f0b05d732896decab796124ba821d8e7015f420de25ab190d9  cl298/cl290_core.py
d976dac9db9a00f79f2c8bffd0ea83462b865135665481b849b3893bd67cb9ad  cl298/cl290_run.py
a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6  cl298/cl298_core.py
3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3  cl298/features.py
2ea012a4dc0c3206e714fd67d247b19d4fe7296ac2db0963aace789653d6ec71  cl298/prepare_womd.py
98a2b487b196ed68afbcd8db83f0528867b8ee505f4232a2c5e5e48aaa03f814  cl298/stand_in.py
87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987  cl308ref/cl308_kernel.py
072fa085b7e8fe954778b7593d1cc9791fbf472b5cb209f978f1d754d5905e59  frozen/cl152_desc.py
4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640  frozen/cl155_posthoc.py
60965bf642cfe674b2268a7f3ab4c124f09b9b0658bae2557cbe2172f7ee6b0f  frozen/cl172_analysis.py
e4afc1bb0156cb2c395bb818ec3bb036c5ed1d3eedc1bf063f015c3712399d08  frozen/cl172_sampler.py
5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945  frozen/cl474_core.py
67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685  frozen/cl485_core.py
ccbc5d38e21f17b7d03b563e7ace0a07f89acc030aa72b652e2041317b538d1c  frozen/statistics_core.py
73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff  governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md
3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b  governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md
3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf  governing/projection_sign/FREEZE_RECORD_PROJECTION_SIGN_v0_10.md
fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c  governing/projection_sign/IMPLEMENTATION_SPEC_v1.md
322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c  governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md
02fd9f3cbcaf56f8e2f524eda5786e164ea0585b1ac4db5924a48b0d677aa6e2  receipts_real/cl211/final_aggregate.json
66630da45e460e0c5726d0a01b66fea68298e23c1cc4e7effd910f599329c42f  receipts_real/cl211/final_summary.json
6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7  receipts_real/cl308_wave2_proposed/cl308_common.py
d6fb735716872cca6d8cc2e23060c9f8141e5a8bf448a6ba28bea390d8a125b0  receipts_real/cl308_wave2_proposed/cl308_config.json
c43347ad8372d869ccc31b6d26dc2148480dcd8b0fe6ba69c681a0769aaf993f  receipts_real/cl308_wave2_proposed/sandbox.sh
2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5  scorer/ego_scorer.py
c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb  scorer/reference_predictors.py
4b46c31f570f1859f69bc8b3596f483a3e441c752442bd119cd09b9435f4cec7  standin/__init__.py
fef01a58588849851d8252301b856a3be840a7bad0ff39cf42539ca88f7a110b  standin/cohort.py
24c458bb5a00e139fadf2b968b8a3bce9c6ee7dc3fa3cecc6fed0b3cf31f9a38  standin/dev_spine.py
057b98d5aa550f228329f72bfa7a0d00c778b4db36afb3bf23a27066264041b8  standin/entry_counted.py
576cd09c091666b513dfccde64b390fe3bb1058c8fbe1fb2607966db61dd443b  standin/harness.py
7b6f73093f723bd9c292074f3ef452e310aecd7c3eb46c937938910726dbb433  standin/harness_extra.py
4dc83dde8b1eba3055d080bff77a0f24f333f1b6f3acd49ef94e9ffe52c9ca96  standin/harness_extra2.py
b027f851f0cd246548eb486784a00e6037de24160b517005e47a8da58c84e133  standin/harness_extra3.py
6f234fe010a2920c7462bae1db808caa25f95184eaad6f4524c0b4113193d658  standin/harness_extra4.py
95f2b359b5feea1bbed3fb93300fb091c8ae3de7df96a1d6923911fde99d0fe8  standin/harness_extra5.py
81858d6d0d21a3e638d65fdab3b3d4de12e5864607dcf0bc6bfc65827c5dcda3  standin/harness_more.py
54b950301c4f4f71ca3ae99de227f882f0c1ef10f90e284c07a97d3492fc6270  standin/harness_s02.py
e838fd109c8895b3864d84bd0ed14aabf4888e2cad188eea8af5aceddff0404f  standin/harness_s04.py
2c751eefe01db6c9d1d98bad63df666d49582a7d4b8ca7a7391a836ce96521b4  standin/harness_supp.py
4ec6273e36eb014ef7d7fbab94461cfa6f0f08a35b971721ef9436dead5784d0  standin/real_preaccess.py
8387570d1f4f69a290d9df4395e3290635b493dc0f5f2b746005061f8dd699be  standin/ref_core.py
a32672cc4eb75c5b0d67aea62aa284ec12829ad91e58bbef834487e75c398fd4  standin/ref_step1a.py
2be71c7c60ac04f7ed21ce4046e32bf9c1cbbcf7c9911cd802dbe725671e16b6  standin/rehearse_real.py
4670e1564f1413c041abd5eb74f0c711deb2d88197ca93989881e49e33005fee  womdr/__init__.py
debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0  womdr/arms.py
aaa31d297b64d1b306852f1ee4e8e5d8da7f06b5f561acc4759e66ccf75384e7  womdr/census.py
01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4  womdr/common.py
526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85  womdr/draws.py
46a6fb1034ca1a0f761d9d336373e34753ee5782708acd8c33699fbe3158d386  womdr/entry.py
de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1  womdr/environment.py
bdd1871a9e847223780c01f28d7bd83f814b339fe1825e499962ceb9ac5fa636  womdr/hooks.py
9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99  womdr/inputs.py
20c56093c3ffb8e3b41e1ec92d2794a50ff3fec6719386868b96a0fc421e0fe6  womdr/item11.py
ac6b191c72413783a0b71d939c057597ea15511d9e62c4850b63aa27831ce894  womdr/item12.py
0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a  womdr/items18.py
56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348  womdr/joint_main.py
04893cf42616e07dc81c50da9dc3d6e415b245f96fb5220a57f7ee91c40c8a33  womdr/noise.py
91487a8bd37d53ef1d8faed6cf36fa33e1dfa8e227dba539efeeded43a66ff7f  womdr/preflight.py
14a37b4b64c18a060f4326e871a84769bf410b8d32ff77a354ed7ca1c7383e1e  womdr/projection_bindings.py
45998e39b3cfd6b9568dbb1b5c380a5c857a2f4437a027681a8b3ef45259f4ef  womdr/projection_sign.py
7bd7144bb2fb334a403a7b1c494c0510e8257a819535f86f2d76dbeb192dda2c  womdr/projection_sign_joint.py
b1c319ddbdc24577a5a835c80f3d5272203bb624240e8d8cc653b9eaaba734ef  womdr/provider.py
b21747f48262a55359320a14e701b647f20c0b31e146774fdffc6dd8474b2bdd  womdr/readings.py
458b06fa1ab63321b2df452a2af9a51f667c79f14226aa6df0fae993b9fa36d0  womdr/receipts.py
5cc3e624d94369547304f94b0cb3b8437352bf00f0ac711de3fd211002007a44  womdr/release.py
f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad  womdr/scoring.py
659fa83f6c0e5be6befa7cd12f33cfc69e5bbb98408456a1db5c30ec8d78b517  womdr/seed_main.py
16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244  womdr/step1a.py
04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783  womdr/wrappers.py
b736399501e9c1ad0401c4ad222967ffb5bc655efc9fb65cdfd3e3111837bab9  womdr/writers.py
CL436_S11_PAYLOAD_5C2E
cat > $TS/expect11.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11: what is expected, written before any run. Constants only.

T1  The 24 items are the class `Rehearsal` of the stored dev29 evidence (23 checks of rehearse_real plus its exit code).
    Their names, the data description, the counts of part A and the categories of part B are read from the stored files;
    all must be equal, except the measured float difference of part A, which the rehearsal itself bounds at 0.05 m.
    The added requirement (S1 complete for each seed and the joint) is NOT EVALUABLE by these 24 items: rehearse_real
    runs no stage and no joint. The checker prints that line. It is never printed as passed.
T2  Scenes no fewer than in the real ledgers; scene by scene L, occupied slots and actions no fewer; four return codes 0;
    three seeds pass the usability gate; four S1 files complete, no failure file, donor digests equal; manifests right.
T3  The two cases below.
"""
S06, S07, S08 = 20261006, 20261007, 20261008

T1_SCENES_ARG = '30'                     # as harness.py:565
T1_S1_LINE = 'NOT EVALUATED: S1 status per seed and joint (rehearse_real runs no stage, no seed process and no joint)'

SMOKE_SCENES = 120
AS_LIMIT = 48 * (1 << 30)                # address-space cap of each measured process; reaching it fails the run
CAPACITY = {'mem_available': AS_LIMIT + 16 * (1 << 30),      # before the formal-scale run
            'evo_free': 70 * 10 ** 9 + 8 * 10 ** 9,
            'home_free': 200 * 10 ** 9}
SEED_EVENTS = ['%s.%s' % (h, op) for h in ('item12', 'projection_sign', 'arms', 'noise') for op in ('prepare', 'run')]
JOINT_EVENTS = ['projection_sign_joint.run']

_OK = {str(s): {'core': True, 'category': None} for s in (S06, S07, S08)}
_GONE = {str(s): {'core': False, 'category': 'unexpected_ModuleNotFoundError'} for s in (S06, S07, S08)}
_QUIET = dict(category=None, stage_configured=True, packaged_hook=True, protected=0, other=0, provider_calls=0)
T3_CASES = {
    'normal': dict(
        drop_frozen=False, rc=0, passed=True,
        phases={'launch': dict(_QUIET, **{'pass': True, 'rc': 0, 'seeds': _OK, 'joint_category': None}),
                'seed': dict(_QUIET, **{'pass': True, 'rc': 0, 'seeds': _OK, 'joint_category': None})}),
    # Without <package>/frozen in PYTHONPATH the launch child must report the failure category. The seed child still
    # passes, because seed_main.bound_modules puts cfg['frozen_dir'] in front of sys.path. The check as a whole fails.
    'frozen_not_on_path': dict(
        drop_frozen=True, rc=1, passed=False,
        phases={'launch': dict(_QUIET, **{'pass': False, 'rc': 1, 'seeds': _GONE,
                                          'joint_category': 'unexpected_ModuleNotFoundError'}),
                'seed': dict(_QUIET, **{'pass': True, 'rc': 0, 'seeds': _OK, 'joint_category': None})}),
}
CL436_S11_PAYLOAD_5C2E
cat > $TS/lib11.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11: shared functions of the runners and checkers. No reader import."""
import bisect
import json
import math
import os

import tlib as L

GIB = 1 << 30


def select(rows, limit=None):
    """The scenes of a run: all, or `limit` of them evenly spaced in stored order (the small pre-run)."""
    if not limit or limit >= len(rows):
        return list(rows)
    step = len(rows) // limit
    return [rows[i * step] for i in range(limit)]


def roster(ledger_dir):
    """Per scene in stored order, from a ledger's INDEX and ACTION_IDENTITIES alone (label-free):
    [L, occupied slots, actions, characters of the ID, of the slot IDs, of the candidate IDs]."""
    index = L.jload(os.path.join(ledger_dir, 'INDEX.json'))
    ident = {}
    with open(os.path.join(ledger_dir, 'ACTION_IDENTITIES.jsonl'), encoding='utf-8') as f:
        for line in f:
            if line.strip():
                x = json.loads(line)
                ident[x['scenario_id']] = x
    if len(ident) != len(index):
        raise ValueError('index and identities differ in length')
    out = []
    for r in sorted(index, key=lambda r: r['superset_index']):
        x = ident[r['scenario_id']]
        n, cands = len(x['order_slots']), len(x['candidate_ids'])
        if x['superset_index'] != r['superset_index'] or len(x['action_ids']) != 1 + n + n * cands or \
                int(r['actions']) != len(x['action_ids']) + n:
            raise ValueError('action counts do not reconcile')
        out.append([cands, n, int(r['actions']), len(r['scenario_id']),
                    sum(len(s) for s in x['slot_ids'] if s is not None), sum(len(s) for s in x['candidate_ids'])])
    return out


FIELDS = ('L', 'occupied slots', 'actions', 'ID characters', 'slot-ID characters', 'candidate-ID characters')


def scale_issues(have, need):
    """`have` must be no smaller than `need`: scenes, and scene by scene L, slots and actions; ID characters in total."""
    issues = []
    if len(have) < len(need):
        return ['scenes %d < %d' % (len(have), len(need))]
    for j in range(3):
        bad = [i for i, (a, b) in enumerate(zip(have, need)) if a[j] < b[j]]
        if bad:
            issues.append('%s: %d scenes smaller, first at position %d' % (FIELDS[j], len(bad), bad[0]))
    for j in range(3, 6):
        a, b = sum(r[j] for r in have), sum(r[j] for r in need)
        if a < b:
            issues.append('%s: total %d < %d' % (FIELDS[j], a, b))
    return issues


def partial_tree(run):
    """Every file name; bytes only for S1 files, seed and joint manifests and the census."""
    out = {}
    for d, _, files in os.walk(run):
        for name in files:
            p = os.path.join(d, name)
            rel = os.path.relpath(p, run).replace(os.sep, '/')
            keep = L.is_s1(rel) or rel.endswith('/CENSUS.jsonl') or \
                (rel.endswith('/SHA256SUMS.txt') and not rel.startswith('pair/'))
            data = b''
            if keep:
                with open(p, 'rb') as f:
                    data = f.read()
            out[rel] = data
    return out


def census_ids(tree):
    return {json.loads(x)['scenario_id'] for rel, data in tree.items() if rel.endswith('/CENSUS.jsonl')
            for x in data.decode('utf-8').splitlines() if x.strip()}


def manifests_streamed(run):
    n, issues = 0, []
    for d, _, files in os.walk(run):
        if 'SHA256SUMS.txt' not in files:
            continue
        rel = os.path.relpath(d, run).replace(os.sep, '/')
        base = d if rel.startswith('pair/') else run
        with open(os.path.join(d, 'SHA256SUMS.txt'), 'rb') as f:
            lines = L.manifest_lines(f.read())
        for h, name in lines:
            n += 1
            p = os.path.join(base, name.strip())
            if not os.path.isfile(p) or L.sha_file(p) != h:
                issues.append('%s: %s' % (rel, name.strip()))
    st = L.jload(os.path.join(run, 'run', 'STATUS.json'))['seeds']
    for s, e in st.items():
        if e.get('products_sha256'):
            n += 1
            if L.sha_file(os.path.join(run, 'seed', s, 'SHA256SUMS.txt')) != e['products_sha256']:
                issues.append('status record: seed %s' % s)
    return n, issues


def phases(marks, times, rss):
    """Per begin/end pair: seconds and peak resident bytes. The peak is exact when the process's high-water mark rose
    inside the phase; otherwise it lies between the largest value seen (20 ms sampling) and that mark."""
    out, begun = {}, {}
    for m in marks:
        if m['event'] == 'begin':
            begun[m['name']] = m
        elif m['event'] == 'end':
            b = begun.pop(m['name'])
            inner = rss[bisect.bisect_left(times, b['t']):bisect.bisect_right(times, m['t'])]
            low = max([b['rss'], m['rss']] + ([int(max(inner))] if len(inner) else []))
            exact = m['hwm'] > b['hwm']
            out[m['name']] = {'seconds': m['t'] - b['t'], 'rss_begin': b['rss'], 'rss_end': m['rss'],
                              'peak_lower': m['hwm'] if exact else low, 'peak_upper': m['hwm'], 'exact': exact,
                              'samples': len(inner)}
    if begun:
        raise ValueError('phase without an end: %s' % sorted(begun))
    return out


def budget(seed_peaks, joint_peak, provider_peak, release_bytes):
    """Fixed before any run. The seed process also holds the real provider and the release in a real read; the joint
    holds neither. A quarter on top, rounded up to whole GiB."""
    seed = max(seed_peaks) + provider_peak + release_bytes
    base = max(seed, joint_peak)
    return {'seed_peak_max': max(seed_peaks), 'provider_peak': provider_peak, 'release_bytes': release_bytes,
            'seed_with_provider_and_release': seed, 'joint_peak': joint_peak, 'factor': 1.25,
            'ram_bytes': int(math.ceil(base * 1.25 / GIB)) * GIB}
CL436_S11_PAYLOAD_5C2E
cat > $TS/m_cohort.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, T2: one stand-in cohort with the real ledgers' per-scene counts. Judges nothing.

  python -B m_cohort.py NAME [SCENES]     writes T/cohorts/NAME (new) with config.json
"""
import json
import os
import sys

import numpy as np

import lib11
import t11_cohort
import tlib as L
from standin.dev_spine import bound_cfg

R, D, T = (os.environ[k] for k in ('S11_R', 'S11_D', 'S11_T'))
name = sys.argv[1]
limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
rows = lib11.select(L.jload(os.path.join(T, 'layout.json'))['rows'], limit)
speeds = np.random.Generator(np.random.PCG64(23)).uniform(0.0, 12.0, size=len(rows))
layout = [{'L': r[0], 'n_occ': r[1], 'v0': float(v)} for r, v in zip(rows, speeds)]
cdir = os.path.join(T, 'cohorts', name)
os.makedirs(cdir)
cfg = t11_cohort.make_cohort(os.path.join(cdir, 'cohort'), layout, invalid_cached=())
cfg.update(bound_cfg(D))
cfg['stages'] = ['arms', 'item12', 'noise', 'projection_sign']
cfg['task_root'] = os.path.realpath(R)
with open(os.path.join(cdir, 'config.json'), 'x', encoding='utf-8') as f:
    json.dump(cfg, f, indent=1, ensure_ascii=False)
size = files = 0
for d, _, names in os.walk(cdir):
    for n in names:
        size += os.path.getsize(os.path.join(d, n))
        files += 1
print(json.dumps({'cohort': name, 'scenes': len(rows), 'files': files, 'bytes': size}))
CL436_S11_PAYLOAD_5C2E
cat > $TS/m_layout.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, T2: the formal scale, read from the real ledgers' label-free metadata. Writes T/layout.json.

Opens INDEX.json and ACTION_IDENTITIES.jsonl of the three formal ledgers and nothing else of them. Paths, digests and
registered totals come from dev32's standin/harness_supp.py constants. The output holds counts, no identifier.
"""
import json
import os

import lib11
import tlib as L
from standin import harness_supp as HS

T = os.environ['S11_T']
rosters, sources = {}, {}
for s, d in sorted(HS.REAL_LEDGER_DIRS.items()):
    want = HS.REAL_LEDGER_08 if s == '20261008' else HS.REAL_LEDGERS[s]
    for name, key in (('INDEX.json', 'index_sha256'), ('ACTION_IDENTITIES.jsonl', 'identities_sha256')):
        p = os.path.join(d, name)
        if L.sha_file(p) != want[key]:
            raise SystemExit('STOP: digest of %s of seed %s' % (name, s))
        sources['%s/%s' % (s, name)] = [p, want[key]]
    rosters[s] = lib11.roster(d)
rows = rosters['20261006']
if any(r != rows for r in rosters.values()):
    raise SystemExit('STOP: the three ledgers differ in roster')
totals = {'scenes': len(rows), 'deletion': sum(r[1] for r in rows), 'replacement': sum(r[0] * r[1] for r in rows),
          'actions_with_order_controls': sum(r[2] for r in rows), 'L_max': max(r[0] for r in rows),
          'actions_max': max(r[2] for r in rows), 'id_chars_max': max(r[3] for r in rows)}
if totals['scenes'] != HS.REAL_WINDOWS or totals['deletion'] != HS.REAL_DELETIONS:
    raise SystemExit('STOP: totals differ from the registered roster')
with open(os.path.join(T, 'layout.json'), 'x', encoding='utf-8') as f:
    json.dump({'fields': lib11.FIELDS, 'rows': rows, 'totals': totals, 'sources': sources,
               'prenative': HS.REAL_PRENATIVE}, f)
print(json.dumps({'totals': totals, 'sources': sources}, indent=1, sort_keys=True))
CL436_S11_PAYLOAD_5C2E
cat > $TS/m_release.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, T2: memory of a real read's release document at formal scale (locators and join maps).

Label-free: takes the rehearsal release's `locators` and `annotations.track_id_counts` (training-side IDs, paths, digests,
converter track counts), repeats them to the registered pre-native count under new 16-character IDs, and measures what
loading and holding that document costs a fresh process. Writes T/release_scaled.json and prints one JSON line.
"""
import hashlib
import json
import os
import subprocess
import sys


def status(key):
    with open('/proc/self/status', encoding='ascii', errors='replace') as f:
        for line in f:
            if line.startswith(key + ':'):
                return int(line.split()[1]) * 1024


if sys.argv[1:2] == ['--load']:
    before = status('VmRSS')
    with open(sys.argv[2], 'rb') as fh:                   # as verify_release: hash the file, then parse it
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(sys.argv[2], encoding='utf-8') as fh:
        doc = json.load(fh)
    print(json.dumps({'peak_increase': status('VmHWM') - before, 'held': status('VmRSS') - before,
                      'scenes': len(doc['locators']), 'file_bytes': os.path.getsize(sys.argv[2])}))
    sys.exit(0)

T = os.environ['S11_T']
with open(os.path.join(T, 'layout.json'), encoding='utf-8') as fh:
    n = json.load(fh)['prenative']
with open(os.path.join(T, 't1', 'rehearsal_real', 'release', 'positive', 'RELEASE.json'), encoding='utf-8') as fh:
    src = json.load(fh)
ids = sorted(src['locators'])
loc, counts = {}, {}
for i in range(n):
    sid, base = '%016x' % i, ids[i % len(ids)]
    loc[sid] = dict(src['locators'][base], scenario_id=sid, path='%s.%d' % (src['locators'][base]['path'], i))
    counts[sid] = src['annotations']['track_id_counts'][base]
path = os.path.join(T, 'release_scaled.json')
with open(path, 'x', encoding='utf-8') as fh:
    fh.write(json.dumps(dict(src, locators=loc, annotations=dict(src['annotations'], track_id_counts=counts)),
                        sort_keys=True))
p = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--load', path], capture_output=True, text=True)
sys.stderr.write(p.stderr)
print(p.stdout.strip())
sys.exit(p.returncode)
CL436_S11_PAYLOAD_5C2E
cat > $TS/m_run.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, T2: three seed processes and the joint on one cohort, resident memory sampled every 20 ms.
Judges nothing; after a non-zero return code it starts no further step.

  python -B m_run.py NAME     reads T/cohorts/NAME/config.json; writes T/runs/NAME (new)
"""
import array
import json
import os
import resource
import subprocess
import sys
import time

import expect11 as E
import lib11

D, T, TS = (os.environ[k] for k in ('S11_D', 'S11_T', 'S11_TS'))
name = sys.argv[1]
cfg = os.path.join(T, 'cohorts', name, 'config.json')
rdir = os.path.join(T, 'runs', name)
os.makedirs(rdir)
run = os.path.join(rdir, 'run')
record = {'address_space_limit': E.AS_LIMIT, 'sampling_seconds': 0.02, 'steps': {}}


def cap():
    resource.setrlimit(resource.RLIMIT_AS, (E.AS_LIMIT, E.AS_LIMIT))


for step in ('20261006', '20261007', '20261008', 'joint'):
    marks = os.path.join(rdir, 'marks_%s.jsonl' % step)
    argv = [sys.executable, '-B', os.path.join(TS, 'm_timed.py'), '--marks', marks, '--', '--config', cfg, '--mode',
            'standin', '--root', run] + (['joint'] if step == 'joint' else ['seed', step])
    times, rss = array.array('d'), array.array('d')
    t0 = time.time()
    with open(os.path.join(rdir, 'stdout_%s.txt' % step), 'xb') as so, open(os.path.join(rdir, 'stderr_%s.txt' % step),
                                                                            'xb') as se:
        p = subprocess.Popen(argv, cwd=D, stdout=so, stderr=se, stdin=subprocess.DEVNULL, preexec_fn=cap)
        while True:
            pid, status, usage = os.wait4(p.pid, os.WNOHANG)
            if pid:
                break
            try:
                with open('/proc/%d/status' % p.pid, encoding='ascii', errors='replace') as f:
                    for line in f:
                        if line.startswith('VmRSS:'):
                            times.append(time.time())
                            rss.append(int(line.split()[1]) * 1024)
                            break
            except OSError:
                pass
            time.sleep(0.02)
    p.returncode = os.waitstatus_to_exitcode(status)
    one = {'rc': p.returncode, 'seconds': time.time() - t0, 'maxrss': usage.ru_maxrss * 1024, 'samples': len(times),
           'sampled_peak': int(max(rss)) if len(rss) else None, 'user_seconds': usage.ru_utime,
           'system_seconds': usage.ru_stime}
    try:
        with open(marks, encoding='utf-8') as f:
            one['phases'] = lib11.phases([json.loads(x) for x in f if x.strip()], times, rss)
    except (OSError, ValueError, KeyError) as e:
        one['phases'], one['phases_error'] = {}, type(e).__name__
    record['steps'][step] = one
    print(json.dumps({step: one}, sort_keys=True), flush=True)
    if p.returncode != 0:
        break
with open(os.path.join(rdir, 'RUN.json'), 'x', encoding='utf-8') as f:
    json.dump(record, f, indent=1, sort_keys=True)
CL436_S11_PAYLOAD_5C2E
cat > $TS/m_timed.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, T2: the production entry with a mark (time, RSS, high-water mark) around each hook call and
around the S1 cross-seed call. It changes no value.

  python -B m_timed.py --marks FILE -- <womdr.entry arguments>     started in the package root
"""
import json
import os
import sys
import time

marks_path = sys.argv[sys.argv.index('--marks') + 1]
rest = sys.argv[sys.argv.index('--') + 1:]
sys.path[0] = os.getcwd()                                 # as `python -m womdr.entry`
out = open(marks_path, 'x', encoding='utf-8', buffering=1)


def mark(event, name):
    rec = {'event': event, 'name': name, 't': time.time()}
    with open('/proc/self/status', encoding='ascii', errors='replace') as f:
        for line in f:
            if line.startswith('VmRSS:'):
                rec['rss'] = int(line.split()[1]) * 1024
            elif line.startswith('VmHWM:'):
                rec['hwm'] = int(line.split()[1]) * 1024
    out.write(json.dumps(rec) + '\n')


def wrap(fn, name):
    def call(*a, **kw):
        mark('begin', name)
        try:
            return fn(*a, **kw)
        finally:
            mark('end', name)
    return call


from womdr import hooks                                   # noqa: E402

plain_hooks = hooks.default_hooks


def marked_hooks(cfg):
    hs = plain_hooks(cfg)
    for h in hs:
        for op in ('prepare', 'run'):
            setattr(h, op, wrap(getattr(h, op), '%s.%s' % (h.name, op)))
    return hs


hooks.default_hooks = marked_hooks
if 'joint' in rest:
    from womdr import projection_sign_joint as PJ

    PJ.run = wrap(PJ.run, 'projection_sign_joint.run')
from womdr import entry                                   # noqa: E402

mark('begin', 'process')
rc = entry.main(rest)
mark('end', 'process')
out.close()
sys.exit(rc)
CL436_S11_PAYLOAD_5C2E
cat > $TS/master11.sh <<'CL436_S11_PAYLOAD_5C2E'
#!/bin/bash
# CL436 supplement 11: one pass on dev32. It stops at the first step that fails and repairs nothing. Every output is a
# new file. CPU only, lowest best-effort I/O priority. Script digests are verified before and after every step.
set -u -C
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export S11_R=$R S11_D=$R/dev_32 S11_T=$R/t11 S11_TS=$R/tests_s11 S11_H29=$R/harness_29 S11_T32=$R/t32
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$R/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$S11_D:$S11_D/cl298:$S11_D/frozen:$V12
mkdir "$S11_T" || exit 3
mkdir "$S11_T/out" "$S11_T/t1" || exit 3
cd "$S11_D" || exit 3
echo "host $(hostname) started $(date -Ins)"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader

halt() { echo "STOP $*"; echo "$*" > "$S11_T/STOP"; exit 1; }
scripts() { (cd "$S11_TS" && sha256sum -c --quiet TESTS.sha256); }
step() {
  local name=$1; shift
  scripts || halt "$name: script digests before"
  echo "$(date -Ins) start $name"
  "$@" > "$S11_T/out/$name.txt" 2> "$S11_T/out/$name.err"
  local rc=$?
  echo "$(date -Ins) end $name rc $rc"
  scripts || halt "$name: script digests after"
  [ "$rc" = 0 ] || halt "$name: rc $rc"
}
tool() { PYTHONIOENCODING=utf-8 nice -n 19 ionice -c2 -n7 "$PY" -B "$S11_TS/$1" "${@:2}"; }
rehearse() {
  /usr/bin/time -v -o "$S11_T/t1/rehearsal.time" nice -n 19 ionice -c2 -n7 "$PY" -B -m standin.rehearse_real \
    "$S11_T/t1/rehearsal_real" "$S11_D" 30 < /dev/null
}

step packages_before tool t_check11.py packages
step pretest tool t_check11.py pretest
step t1_run rehearse
step t1_check tool t_check11.py t1
step layout tool m_layout.py
step release_overhead tool m_release.py
step smoke_cohort tool m_cohort.py smoke 120
step smoke_run tool m_run.py smoke
step smoke_check tool t_check11.py t2 smoke
step t3 tool t_check11.py t3
step capacity tool t_check11.py capacity
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
step formal_cohort tool m_cohort.py formal
step capacity_before_run tool t_check11.py capacity
step formal_run tool m_run.py formal
step formal_check tool t_check11.py t2 formal
step budget tool t_check11.py budget
step packages_after tool t_check11.py packages
echo "all steps ended rc 0 $(date -Ins)"
: > "$S11_T/DONE"
CL436_S11_PAYLOAD_5C2E
cat > $TS/s1_prepare_check.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, T3: pre-access self-check of the S1 (projection-sign) hook. No truth, no provider, no writes.

  cd <package root> && python -B s1_prepare_check.py --config CFG --config-sha SHA256 --package-root <package root>

Run it with exactly the environment of the formal launch (interpreter, PYTHONPATH, variables). It prints one JSON line.
Return code 0 only if every condition below holds; 1 otherwise. Two child processes, because an import, once it has
succeeded, stays in the process:

  launch  the launch environment alone. This is what the joint process has.
          S1 prepare for every seed returns the core and no failure category; the cross-seed module can load the core
          and cut its wording from the bound registration.
  seed    as a seed process does it: seed_main.bound_modules(cfg) first, which puts cfg['frozen_dir'] in front of
          sys.path, then S1 prepare for every seed returns the core and no failure category.

In both children:
  - the configured stages contain the S1 stage, and the hook is the packaged one, not the substitute of a failed import;
  - both provider constructors, select_provider and consume_attempt are replaced by refusals; calls are counted and
    must be zero;
  - every file open is audited. A protected location (cfg standin_truth, cfg protected_roots) may never be opened.
    Any other file must be code or configuration: the package, the interpreter, PYTHONPATH, frozen_dir, scorer_dir,
    the bound code files, the configuration. The number of other files opened must be zero.
Only counts and bounded category labels are printed, never a path of an opened file.
"""
import argparse
import hashlib
import json
import os
import site
import subprocess
import sys

SEEDS = (20261006, 20261007, 20261008)
STAGE = 'projection_sign'


def inside(path, root):
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def child(phase, config, package):
    sys.path[0] = os.getcwd()                             # as `python -m womdr.entry` started in the package root
    with open(config, encoding='utf-8') as f:
        cfg = json.load(f)
    real = os.path.realpath
    protected = [real(p) for p in cfg.get('protected_roots') or []]
    if cfg.get('standin_truth'):
        protected.append(real(cfg['standin_truth'][0]))
    allowed = [package, real(config), real(__file__), real(sys.prefix), real(sys.base_prefix),
               real(site.getusersitepackages())]
    allowed += [real(p) for p in os.environ.get('PYTHONPATH', '').split(os.pathsep) if p]
    allowed += [real(cfg[k]) for k in ('frozen_dir', 'scorer_dir') if cfg.get(k)]
    allowed += [real(v[0]) for v in (cfg.get('bound_code') or {}).values()]
    seen = {'opened': 0, 'protected': 0, 'other': 0, 'provider_calls': 0}

    def audit(event, args):
        if event != 'open' or not isinstance(args[0], (str, bytes)):
            return
        path = real(os.fsdecode(args[0]))
        seen['opened'] += 1
        if any(inside(path, r) for r in protected):
            seen['protected'] += 1
            raise PermissionError('protected location')
        if not any(inside(path, r) for r in allowed):
            seen['other'] += 1

    def refuse(*a, **kw):
        seen['provider_calls'] += 1
        raise PermissionError('no provider in this check')

    sys.addaudithook(audit)
    out = {'category': None, 'seeds': {}, 'joint_category': None, 'stage_configured': STAGE in (cfg.get('stages') or []),
           'packaged_hook': False}
    try:
        from womdr import provider
        provider.select_provider = provider.consume_attempt = refuse
        provider.SyntheticProvider.__init__ = provider.RealProvider.__init__ = refuse
        seed_main = None
        if phase == 'seed':
            from womdr import seed_main
            seed_main.select_provider = refuse
        from womdr import hooks
        hook = hooks.default_hooks({'stages': [STAGE]})[0]
        module = sys.modules.get(type(hook).__module__)
        out['packaged_hook'] = type(hook).__name__ == 'ProjectionSignHook' and \
            real(module.__file__) == os.path.join(package, 'womdr', 'projection_sign.py')
        if seed_main is not None:
            seed_main.bound_modules(cfg)
        for s in SEEDS:
            got = hook.prepare(s, cfg, None, None)
            out['seeds'][str(s)] = {'core': got.get('core') is not None,
                                    'category': got.get('category', 'substitute_hook')}
        if phase == 'launch':
            from womdr import projection_sign_joint as joint
            try:
                joint.load_core()
                joint.wording()
            except Exception as e:
                out['joint_category'] = joint.category_of(e)
    except Exception as e:
        out['category'] = 'check_' + type(e).__name__[:40]
    out.update(seen)
    out['pass'] = out['category'] is None and out['joint_category'] is None and out['stage_configured'] and \
        out['packaged_hook'] and len(out['seeds']) == len(SEEDS) and \
        all(v['core'] and v['category'] is None for v in out['seeds'].values()) and \
        not (out['protected'] or out['other'] or out['provider_calls'])
    print(json.dumps(out, sort_keys=True))
    return 0 if out['pass'] else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--config-sha', required=True)
    ap.add_argument('--package-root', required=True)
    ap.add_argument('--phase', choices=('launch', 'seed'), help='internal: one child')
    a = ap.parse_args()
    package = os.path.realpath(a.package_root)
    if a.phase:
        return child(a.phase, a.config, package)
    out = {'pass': False, 'category': None, 'phases': {}}
    with open(a.config, 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    if digest != a.config_sha:
        out['category'] = 'config_digest'
    elif os.path.realpath(os.getcwd()) != package or not sys.dont_write_bytecode:
        out['category'] = 'launch_form'                    # must start in the package root, with -B
    else:
        for phase in ('launch', 'seed'):
            argv = [sys.executable, '-B', os.path.abspath(__file__), '--config', a.config, '--config-sha', a.config_sha,
                    '--package-root', package, '--phase', phase]
            try:
                p = subprocess.run(argv, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=600)
                one = json.loads(p.stdout.strip().splitlines()[-1])
                one['rc'] = p.returncode
                one['pass'] = bool(one['pass'] and p.returncode == 0)
            except Exception as e:
                one = {'pass': False, 'category': 'child_' + type(e).__name__[:40]}
            out['phases'][phase] = one
        out['pass'] = all(v['pass'] for v in out['phases'].values())
    out['config_sha256'] = digest
    print(json.dumps(out, sort_keys=True))
    return 0 if out['pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
CL436_S11_PAYLOAD_5C2E
cat > $TS/t11_cohort.diff <<'CL436_S11_PAYLOAD_5C2E'
--- dev32/standin/cohort.py
+++ s11/tests/t11_cohort.py
@@ -1,4 +1,6 @@
-"""Synthetic cohorts in the exact formal on-disk formats (spec "Stand-in end-to-end run", line 462; Port:75-91).
+"""CL436 supplement 11, T2: generated by s11/build/build_t11_cohort.py from dev32 standin/cohort.py. Not in the package.
+
+Synthetic cohorts in the exact formal on-disk formats (spec "Stand-in end-to-end run", line 462; Port:75-91).
 
 Writes, under <root>:
   formal/cache/{WINDOWS.jsonl, meta/*.json, npz/*.npz}        CL250 cache layout (history only, future_zero)
@@ -48,8 +50,16 @@
 
 
 def npz_bytes(arrays):
+    out = dict(arrays)
+    if 'traj' in out and 'a_type' not in out:                 # N1 / N1b: the rows repeat with period 16
+        pick = np.arange(len(out['traj'])) % 16
+        for key in ('traj', 'probs', 'top1'):
+            out[key] = out[key][pick]
+    for key in ('traj', 'order_traj', 'full_s0'):             # the same rounding for traj and full_s0 keeps them equal
+        if key in out:
+            out[key] = (np.round(out[key] * 16) / 16).astype(out[key].dtype)
     buf = io.BytesIO()
-    np.savez(buf, **arrays)
+    np.savez_compressed(buf, **out)
     return buf.getvalue()
 
 
@@ -546,8 +556,9 @@
     n_c = len(layout)
     n_pre = n_c + native_failures
     # IDs: lexical byte order differs from stored order; stored indices gapped; non-ASCII ID included
-    raw = ['%s%04d' % (('zx', 'ab', 'Mq', 'q-')[j % 4], (j * 7919) % 9973) for j in range(n_pre)]
-    raw[3] = '場景-%04d' % 3
+    raw = [hx('scale-id|%d' % j)[:16] for j in range(n_pre)]
+    if len(set(raw)) != n_pre:
+        raise ValueError('scenario IDs collide')
     stored = np.cumsum(rng.integers(1, 4, size=n_pre)).astype(int)          # gapped, increasing
     order = rng.permutation(n_pre)
     nf_pos = set(int(x) for x in order[:native_failures])
@@ -564,7 +575,7 @@
         else:
             spec = layout[len([x for x in cached_pos if x < j])]
             L, v0 = spec['L'], spec['v0']
-        n_occ = 14 if L > 0 else int(rng.integers(0, 15))
+        n_occ = 14 if is_nf else int(spec['n_occ'])
         slot_ids = ['ego%04d' % j] + ['c%04d_%02d' % (j, o) for o in range(1, n_occ + 1)] + [None] * (14 - n_occ)
         cand_ids = ['%d' % (100000 + j * 100 + i) for i in range(L)]
         # ego history: straight path along +x with speed v0, a few invalid frames early
CL436_S11_PAYLOAD_5C2E
cat > $TS/t_check11.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 11, checkers. They read saved results only (t3 also starts the self-check on the stand-in config).

  packages | pretest | t1 | capacity | t2 NAME | t3 | budget
"""
import copy
import glob
import json
import os
import re
import subprocess
import sys

import expect11 as E
import lib11
import tlib as L

env = os.environ
R, D, T, TS, H29, T32 = (env[k] for k in ('S11_R', 'S11_D', 'S11_T', 'S11_TS', 'S11_H29', 'S11_T32'))
AMENDMENT = 'governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md'
REH29 = os.path.join(H29, 'rehearsal_real')
REH = os.path.join(T, 't1', 'rehearsal_real')


def schema():
    with open(os.path.join(D, AMENDMENT), encoding='utf-8') as f:
        return L.Schema(f.read())


def c_packages():
    chk = L.Check('package dev32')
    with open(os.path.join(TS, 'dev32.tar.sha256'), encoding='utf-8') as f:
        lines = [x for x in f.read().split('\n') if x.strip()]
    chk.ok(L.sha_file(os.path.join(D, 'code.tar')) == lines[0][:64], 'dev32 | tar digest')
    want = {x[66:]: x[:64] for x in lines[1:]}
    bad = [k for k, h in want.items() if not os.path.isfile(os.path.join(D, k)) or L.sha_file(os.path.join(D, k)) != h]
    chk.ok(not bad, 'dev32 | members compared %d, different 0' % len(want), bad or '')
    extra = []
    for d, _, files in os.walk(D):
        for f in files:
            rel = os.path.relpath(os.path.join(d, f), D).replace(os.sep, '/')
            if rel not in want and rel != 'code.tar':
                extra.append(rel)
    chk.ok(not extra, 'dev32 | files outside the digest list 0', extra or '')
    chk.finish()


# ------------------------------------------------------------------------------------------------ T1
def rehearsal_names():
    ev = L.jload(os.path.join(H29, 'STANDIN_EVIDENCE.json'))
    return ev['classes']['Rehearsal']['checks']


def access_records(root):
    out = {}
    for p in glob.glob(os.path.join(root, 'runs', '*', 'run', 'ACCESS_*.jsonl')):
        with open(p, encoding='utf-8') as f:
            out[os.path.relpath(p, root).replace(os.sep, '/')] = len([x for x in f if x.strip()])
    return out


def t1_issues(ev, rc, access):
    """Against the stored dev29 rehearsal."""
    old = L.jload(os.path.join(REH29, 'REHEARSAL_EVIDENCE.json'))
    got = {'rehearsal_' + k: v for k, v in ev['checks'].items()}
    got['rehearsal_rc0'] = rc == 0
    issues = []
    if set(got) != set(rehearsal_names()):
        issues.append('item names: %s' % sorted(set(got) ^ set(rehearsal_names())))
    issues += ['item not true: %s' % k for k, v in sorted(got.items()) if v is not True]
    for part in ('data', 'A', 'B'):
        a, b = copy.deepcopy(ev.get(part)), copy.deepcopy(old.get(part))
        if part == 'A':
            for x in (a, b):
                if isinstance(x, dict):
                    x.pop('max_abs_diff_native_vs_reference_m', None)
        issues += ['%s%s' % (part, d) for d in L.exact(a, b)[1]]
    if access != access_records(REH29):
        issues.append('access records: %s' % sorted(access.items()))
    return issues, len(got)


def time_file():
    out = {}
    with open(os.path.join(T, 't1', 'rehearsal.time'), encoding='utf-8') as f:
        text = f.read()
    out['rc'] = int(re.search(r'Exit status: (\d+)', text).group(1))
    out['peak'] = int(re.search(r'Maximum resident set size \(kbytes\): (\d+)', text).group(1)) * 1024
    return out


def c_t1():
    chk = L.Check('T1, the 24 rehearsal items on dev32')
    ev = L.jload(os.path.join(REH, 'REHEARSAL_EVIDENCE.json'))
    t = time_file()
    access = access_records(REH)
    issues, n = t1_issues(ev, t['rc'], access)
    for k, v in sorted(ev['checks'].items()):
        chk.ok(v is True, 'item rehearsal_%s' % k)
    chk.ok(t['rc'] == 0, 'item rehearsal_rc0')
    chk.same(n, 24, 'number of items')
    chk.ok(not issues, 'against stored dev29: names, data, counts of A, categories of B, access records',
           issues[:20] or '')
    from womdr import projection_bindings as PB
    cred = L.jload(os.path.join(REH, 'release', 'positive', 'credentials', 'CREDENTIAL_governing_specifications.json'))
    chk.same(cred['identities'].get('projection_sign'), json.loads(json.dumps(PB.release_identity())),
             'rehearsal release carries the projection-sign identity')
    chk.ok({h for _, h in PB.evidence_files()} <= set(cred['evidence_sha256']),
           'rehearsal release binds freeze record and amendment')
    chk.note('data', json.dumps(ev['data'], sort_keys=True))
    chk.note('A', json.dumps(ev['A'], sort_keys=True))
    chk.note('B', json.dumps(ev.get('B'), sort_keys=True))
    chk.note('access records', json.dumps(access, sort_keys=True))
    chk.note('process peak bytes', t['peak'])
    seen = [p for p in glob.glob(os.path.join(REH, '**', 'PROJECTION_SIGN*'), recursive=True)]
    chk.note('S1 files under the rehearsal root: %d' % len(seen))
    chk.note(E.T1_S1_LINE)
    chk.finish()


# ------------------------------------------------------------------------------------------------ pretest
def c_pretest():
    chk = L.Check('pretest of the comparisons on stored results')
    ev = L.jload(os.path.join(REH29, 'REHEARSAL_EVIDENCE.json'))
    access = access_records(REH29)
    issues, n = t1_issues(ev, 0, access)
    chk.ok(not issues and n == 24, 'stored dev29 rehearsal passes the T1 comparison, items %d' % n, issues or '')
    edits = {'item false': lambda e: e['checks'].update(A_second_scan_refused=False),
             'item absent': lambda e: e['checks'].pop('A_second_scan_refused'),
             'count of A': lambda e: e['A'].update(native_path=50),
             'category of B': lambda e: e['B'].update(join_map_empty='provider_setup'),
             'data': lambda e: e['data'].update(scenes=61)}
    for name, fn in edits.items():
        e = copy.deepcopy(ev)
        fn(e)
        chk.ok(bool(t1_issues(e, 0, access)[0]), 'negative control detected | T1, ' + name)
    chk.ok(bool(t1_issues(ev, 1, access)[0]), 'negative control detected | T1, exit code')
    chk.ok(bool(t1_issues(ev, 0, {})[0]), 'negative control detected | T1, access records')

    from standin import rehearse_real as RR                # the changed release builder, without any label
    from womdr import provider as PV
    from womdr import release as REL
    root = os.path.join(T, 'pretest_release')
    run_root = os.path.realpath(os.path.join(root, 'runs', 'x'))
    seals = []
    for s in REL.SEEDS:
        p = os.path.join(root, 'inputs', 'SEED_SEAL_%d.json' % s)
        seals.append((p, RR.put(p, json.dumps({'seed': str(s)}).encode('utf-8'))))
    add = os.path.join(D, 'governing', 'WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md')
    cfg = {'addendum': [add, L.sha_file(add)], 'protected_roots': [], '_seal_files': seals,
           'noise': {'seal_sha256': {str(s): h for s, (_, h) in zip(REL.SEEDS, seals)}}}
    loc = {'standin-scene': {'path': os.path.join(T, 'no_such_source', 'a.pkl'), 'sha256': '0' * 64,
                             'scenario_id': 'standin-scene', 'sdc_id': '1'}}
    ann = {'path': os.path.join(T, 'no_such_source', 'labels.tfrecord'), 'sha256': '0' * 64, 'proto_dir': root,
           'track_id_counts': {'standin-scene': {'1': 1}}}
    p, h = RR.build_release(root, 'pretest', cfg, run_root, loc, ann)
    try:
        v = REL.verify_release(p, h, cfg, run_root, 'real')
        PV.check_source_metadata(v, [{'scenario_id': 'standin-scene'}], {'standin-scene': {'sdc_id': '1'}})
        got = 'verified'
    except Exception as e:
        got = type(e).__name__ + ' ' + str(e)[:120]
    chk.same(got, 'verified', 'changed release builder on stand-in locators: release verifies in real mode, no file opened')
    chk.same(PV.Boundary.snapshot()['real_constructed'], 0, 'changed release builder | providers constructed')

    cfg600 = L.jload(os.path.join(T32, 'runs', 'large600', 'config.json'))
    rows = lib11.roster(cfg600['ledgers']['20261006']['dir'])
    chk.same(len(rows), 600, 'stored large600 | roster read from INDEX and identities')
    chk.same(lib11.scale_issues(rows, rows), [], 'stored large600 | scale against itself')
    for j in range(6):
        more = [list(r) for r in rows]
        more[7][j] += 1
        chk.ok(bool(lib11.scale_issues(rows, more)), 'negative control detected | scale, ' + lib11.FIELDS[j])
    chk.ok(bool(lib11.scale_issues(rows[:-1], rows)), 'negative control detected | scale, scenes')

    sch = schema()
    rcs = {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}
    for name in ('dev32_4', 'large600'):
        run = os.path.join(T32, 'runs', name, 'run')
        t = lib11.partial_tree(run)
        n, bad = L.check_s1_run(t, rcs, sch, lib11.census_ids(t))
        chk.ok(not bad, 'stored %s | S1 check passes, paths %d' % (name, n), bad[:5] or '')
        n, bad = lib11.manifests_streamed(run)
        chk.ok(n > 0 and not bad, 'stored %s | manifests pass, entries %d' % (name, n), bad[:5] or '')
    t = lib11.partial_tree(os.path.join(T32, 'runs', 'dev29_a', 'run'))
    chk.same(len(L.check_s1_run(t, rcs, sch, ())[1]), 4, 'negative control detected | a run without S1 files')

    def m(event, name, t_, rss, hwm):
        return {'event': event, 'name': name, 't': t_, 'rss': rss, 'hwm': hwm}
    got = lib11.phases([m('begin', 'a', 1.0, 10, 50), m('end', 'a', 2.0, 20, 50),
                        m('begin', 'b', 3.0, 20, 50), m('end', 'b', 4.0, 25, 90)],
                       [0.5, 1.5, 2.5, 3.5], [5, 33, 99, 70])
    chk.same([got['a']['peak_lower'], got['a']['peak_upper'], got['a']['exact'], got['a']['samples']], [33, 50, False, 1],
             'phase arithmetic | high-water mark unchanged')
    chk.same([got['b']['peak_lower'], got['b']['peak_upper'], got['b']['exact'], got['b']['seconds']], [90, 90, True, 1.0],
             'phase arithmetic | high-water mark rose')
    g = lib11.GIB
    chk.same(lib11.budget([4 * g, 6 * g], 5 * g, g, g)['ram_bytes'], 10 * g, 'budget arithmetic | seed governs')
    chk.same(lib11.budget([g], 9 * g, g, g)['ram_bytes'], 12 * g, 'budget arithmetic | joint governs')
    chk.finish()


# ------------------------------------------------------------------------------------------------ T2
def c_capacity():
    chk = L.Check('capacity before the formal-scale run')
    mem = None
    with open('/proc/meminfo', encoding='ascii') as f:
        for line in f:
            if line.startswith('MemAvailable:'):
                mem = int(line.split()[1]) * 1024
    free = {}
    for k, p in (('evo_free', '/mnt/evo'), ('home_free', R)):
        st = os.statvfs(p)
        free[k] = st.f_bavail * st.f_frsize
    free['mem_available'] = mem
    for k, least in E.CAPACITY.items():
        chk.ok(free[k] >= least, '%s at least %d' % (k, least), free[k])
    chk.finish()


def c_t2(name):
    chk = L.Check('T2, %s' % name)
    need = lib11.select(L.jload(os.path.join(T, 'layout.json'))['rows'], E.SMOKE_SCENES if name == 'smoke' else None)
    cfg = L.jload(os.path.join(T, 'cohorts', name, 'config.json'))
    chk.same(sorted(cfg['stages']), ['arms', 'item12', 'noise', 'projection_sign'], 'four stages configured')
    for s in L.SEEDS:
        have = lib11.roster(cfg['ledgers'][str(s)]['dir'])
        bad = lib11.scale_issues(have, need)
        chk.ok(not bad, 'seed %d | no smaller than the real ledgers: scenes %d, actions %d (real %d, %d)' % (
            s, len(have), sum(r[2] for r in have), len(need), sum(r[2] for r in need)), bad or '')
    rdir = os.path.join(T, 'runs', name)
    rec = L.jload(os.path.join(rdir, 'RUN.json'))
    rcs = {k: v['rc'] for k, v in rec['steps'].items()}
    if not chk.same(rcs, {'20261006': 0, '20261007': 0, '20261008': 0, 'joint': 0}, 'return codes'):
        chk.finish()
    run = os.path.join(rdir, 'run')
    for s in L.SEEDS:
        n = L.jload(os.path.join(run, 'seed', str(s), 'FINAL_IDS.json'))['n']
        chk.ok(n >= len(need), 'seed %d | final scenes %d, real %d' % (s, n, len(need)))
    chk.same(L.jload(os.path.join(run, 'joint', 'THRESHOLDS.json'))['gates'], {str(s): True for s in L.SEEDS},
             'three seeds pass the usability gate')
    tree = lib11.partial_tree(run)
    n, bad = L.check_s1_run(tree, rcs, schema(), lib11.census_ids(tree))
    chk.ok(not bad, 'four S1 files complete, no failure file, donor digests equal, listed paths %d' % n, bad[:10] or '')
    if L.s1_main() in tree:
        site = json.loads(tree[L.s1_main()].decode('utf-8')).get('site', {})
        chk.same(site.get('windows_aligned'), True, 'cross-seed value formed')
    n, bad = lib11.manifests_streamed(run)
    chk.ok(n > 0 and not bad, 'manifest entries recomputed %d, different 0' % n, bad[:10] or '')
    for step, one in rec['steps'].items():
        want = E.JOINT_EVENTS if step == 'joint' else E.SEED_EVENTS
        chk.same(sorted(one['phases']), sorted(want + ['process']), '%s | phases marked' % step)
        chk.ok(one['samples'] > 0, '%s | memory samples %d' % (step, one['samples']))
        key = 'projection_sign_joint.run' if step == 'joint' else 'projection_sign.run'
        chk.note(step, 'seconds', one['seconds'], 'maxrss', one['maxrss'], 'S1', json.dumps(one['phases'].get(key)),
                 'process', json.dumps(one['phases'].get('process')))
    size = 0
    for d, _, files in os.walk(run):
        size += sum(os.path.getsize(os.path.join(d, f)) for f in files)
    chk.note('run output bytes', size)
    chk.finish()


def c_budget():
    chk = L.Check('T2, proposed budget.ram_bytes')
    rec = L.jload(os.path.join(T, 'runs', 'formal', 'RUN.json'))['steps']

    def peak(step):
        return max(rec[step]['maxrss'], rec[step]['phases']['process']['peak_upper'])
    with open(os.path.join(T, 'out', 'release_overhead.txt'), encoding='utf-8') as f:
        rel = json.loads(f.read().strip().splitlines()[-1])
    chk.same(rel['scenes'], L.jload(os.path.join(T, 'layout.json'))['prenative'], 'release document at formal scale')
    out = lib11.budget([peak(str(s)) for s in L.SEEDS], peak('joint'), time_file()['peak'], rel['peak_increase'])
    out['peaks'] = {k: peak(k) for k in rec}
    with open(os.path.join(T, 'BUDGET.json'), 'x', encoding='utf-8') as f:
        json.dump(out, f, indent=1, sort_keys=True)
    chk.note(json.dumps(out, sort_keys=True))
    chk.finish()


# ------------------------------------------------------------------------------------------------ T3
def c_t3():
    chk = L.Check('T3, rehearsal of the pre-access self-check')
    script = os.path.join(TS, 's1_prepare_check.py')
    cfg = os.path.join(T, 'cohorts', 'smoke', 'config.json')
    out_dir = os.path.join(T, 't3')
    os.makedirs(out_dir)
    before = L.sha_file(script)
    for name, case in E.T3_CASES.items():
        e = dict(env)
        parts = e['PYTHONPATH'].split(os.pathsep)
        if case['drop_frozen']:
            frozen = os.path.join(D, 'frozen')
            chk.same(parts.count(frozen), 1, '%s | frozen was on PYTHONPATH once' % name)
            parts = [p for p in parts if p != frozen]
        e['PYTHONPATH'] = os.pathsep.join(parts)
        p = subprocess.run([sys.executable, '-B', script, '--config', cfg, '--config-sha', L.sha_file(cfg),
                            '--package-root', D], cwd=D, env=e, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        with open(os.path.join(out_dir, '%s.json' % name), 'x', encoding='utf-8') as f:
            f.write(p.stdout)
        with open(os.path.join(out_dir, '%s.stderr.txt' % name), 'x', encoding='utf-8') as f:
            f.write(p.stderr)
        chk.same(p.returncode, case['rc'], '%s | return code' % name)
        try:
            doc = json.loads(p.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            chk.ok(False, '%s | output is one JSON line' % name)
            continue
        chk.same(doc.get('pass'), case['passed'], '%s | verdict' % name)
        chk.same(doc.get('category'), None, '%s | the check itself ran' % name)
        for phase, want in case['phases'].items():
            got = dict((doc.get('phases') or {}).get(phase) or {})
            opened = got.pop('opened', 0)
            chk.same(got, want, '%s | %s' % (name, phase))
            chk.ok(opened > 0, '%s | %s | the open audit saw files: %d' % (name, phase, opened))
    chk.same(L.sha_file(script), before, 'script unchanged')
    chk.finish()


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 't2':
        c_t2(sys.argv[2])
    else:
        {'packages': c_packages, 'pretest': c_pretest, 't1': c_t1, 'capacity': c_capacity, 't3': c_t3,
         'budget': c_budget}[cmd]()
CL436_S11_PAYLOAD_5C2E
cat > $TS/tlib.py <<'CL436_S11_PAYLOAD_5C2E'
"""CL436 supplement 10, test library: comparisons and the closed-field schema. Imports neither the reader nor numpy.

compare_runs: the exceptions of test 4 are fixed here (stop report 10B section 4, approved by supplement 10C item 4):
  run/STATUS.json                    per seed: time, products_sha256
  run/ACCESS_<seed>.jsonl            time
  seed/<seed>/INPUT_STATUS.json      seconds
  joint/DONE                         the time string
  SHA256SUMS.txt of seed and joint   the digest on the INPUT_STATUS.json line; lines of the S1 files that are declared
Everything else is compared byte for byte.
"""
import hashlib
import json
import os
import re
import struct
import sys

SEEDS = (20261006, 20261007, 20261008)
SEED_RX = '2026100[678]'
S1_RX = re.compile(r'(seed/%s|joint)/PROJECTION_SIGN(_FAILURE)?\.json' % SEED_RX)
DONE_RX = re.compile(rb'done \d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d\n')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


def jload(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def encode(doc):
    """The reader's JSON product format."""
    return (json.dumps(doc, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')


def round_trip(doc):
    return json.loads(json.dumps(doc, ensure_ascii=False, allow_nan=False))


def ids_digest(ids):
    return sha(json.dumps(list(ids), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


def donor_digest(ids, draws):
    """Own encoder: per window, length and bytes of the ID, then count and int64 indices, all little-endian."""
    parts = []
    for w, d in zip(ids, draws):
        b = w.encode('utf-8')
        parts.append(struct.pack('<Q', len(b)) + b + struct.pack('<Q', len(d)))
        parts.append(struct.pack('<%dq' % len(d), *[int(x) for x in d]))
    return sha(b''.join(parts))


def s1_main(seed=None):
    return 'joint/PROJECTION_SIGN.json' if seed is None else 'seed/%d/PROJECTION_SIGN.json' % seed


S1_FOUR = frozenset([s1_main(s) for s in SEEDS] + [s1_main()])


def is_s1(rel):
    return bool(S1_RX.fullmatch(rel))


class Check:
    """Counts every comparison, prints every failure, and exits 1 if there is one."""

    def __init__(self, name):
        self.name, self.n, self.failed = name, 0, 0
        print('## %s' % name, flush=True)

    def ok(self, cond, what, detail=''):
        self.n += 1
        if not cond:
            self.failed += 1
        print('%s %s%s' % ('ok  ' if cond else 'FAIL', what, (' | %s' % (detail,)) if detail != '' else ''), flush=True)
        return bool(cond)

    def same(self, got, want, what):
        n, diffs = exact(got, want)
        return self.ok(not diffs, what, ('expected %s | actual %s' % (short(want), short(got))) if diffs else
                       'expected and actual %s' % short(want))

    def note(self, *what):
        print('note', *what, flush=True)

    def finish(self):
        print('## %s: compared %d, failed %d' % (self.name, self.n, self.failed), flush=True)
        sys.exit(1 if self.failed else 0)


def short(v, width=420):
    s = json.dumps(v, ensure_ascii=False, sort_keys=True, default=str)
    return s if len(s) <= width else s[:width] + '...'


def exact(got, want):
    """Key sets, list lengths, types and every scalar; floats by their eight bytes. Returns (scalars, differences)."""
    n, diffs = [0], []

    def walk(a, b, path):
        if type(a) is not type(b):
            n[0] += 1
            diffs.append('%s: type %s / %s' % (path, type(a).__name__, type(b).__name__))
        elif isinstance(a, dict):
            if not a and not b:
                n[0] += 1
            for k in sorted(set(a) | set(b)):
                if k not in a or k not in b:
                    n[0] += 1
                    diffs.append('%s/%s: key only in %s' % (path, k, 'expected' if k not in a else 'actual'))
                else:
                    walk(a[k], b[k], '%s/%s' % (path, k))
        elif isinstance(a, list):
            if len(a) != len(b):
                n[0] += 1
                diffs.append('%s: length %d / %d' % (path, len(a), len(b)))
                return
            if not a:
                n[0] += 1
            for i, (x, y) in enumerate(zip(a, b)):
                walk(x, y, '%s[%d]' % (path, i))
        else:
            n[0] += 1
            same = struct.pack('<d', a) == struct.pack('<d', b) if isinstance(a, float) else a == b
            if not same:
                diffs.append('%s: %r / %r' % (path, a, b))
    walk(got, want, '')
    return n[0], diffs


# ------------------------------------------------------------------------------------------------ closed field list
class Schema:
    """Section 2.1 of amendment 01 revision 2, parsed from the amendment's own text."""

    def __init__(self, amendment_text):
        block = amendment_text.split('```fields\n')
        if len(block) != 2:
            raise ValueError('fields block')
        groups, files, cur = {}, [], None
        for line in block[1].split('\n```')[0].split('\n'):
            line = line.strip()
            if not line:
                continue
            m = re.fullmatch(r'\[(group|file) (.+)\]', line)
            if m:
                cur = []
                if m.group(1) == 'group':
                    groups[m.group(2)] = cur
                else:
                    files.append((m.group(2), cur))
            else:
                cur.append(line)
        g = {k: '(?:%s)' % '|'.join(self._rx(x, {}) for x in v) for k, v in groups.items()}
        self.files = [(re.compile(self._rx(name, {})), [re.compile(self._rx(x, g)) for x in lines])
                      for name, lines in files]
        self.n_patterns = sum(len(x[1]) for x in self.files)

    @staticmethod
    def _rx(line, groups):
        out = []
        for tok in re.split(r'(\{[^}]*\}|<seed>|<cell>|@[a-z_0-9]+)', line):
            if tok == '<seed>':
                out.append(SEED_RX)
            elif tok == '<cell>':
                out.append('.+')
            elif tok.startswith('@'):
                out.append(groups[tok[1:]])
            elif tok.startswith('{'):
                out.append('(?:%s)' % '|'.join(re.escape(x) for x in tok[1:-1].split(',')))
            else:
                out.append(re.escape(tok))
        return ''.join(out)

    def check(self, rel, doc, ids=()):
        """(paths checked, issues): every path is listed; no identifier; no list that could be keyed by window or action."""
        allowed = [pats for rx, pats in self.files if rx.fullmatch(rel)]
        if len(allowed) != 1:
            return 0, ['file not listed: ' + rel]
        ids, n, issues = set(ids), [0], []

        def scalars_only(v):
            return all(scalars_only(x) if isinstance(x, list) else not isinstance(x, dict) for x in v)

        def strings(v):
            if isinstance(v, str):
                yield v
            elif isinstance(v, list):
                for x in v:
                    for s in strings(x):
                        yield s

        def walk(v, path):
            if isinstance(v, dict) and v:
                for k, x in v.items():
                    if k in ids:
                        issues.append('identifier as key under ' + path)
                    walk(x, '%s/%s' % (path, k) if path else k)
                return
            n[0] += 1
            if not any(p.fullmatch(path) for p in allowed[0]):
                issues.append('path not listed: ' + path)
            if any(s in ids for s in strings(v)):
                issues.append('identifier as value: ' + path)
            if isinstance(v, list):
                if not scalars_only(v):
                    issues.append('object inside a list: ' + path)
                if path == 'replicates':
                    if len(v) != 1000 or any(not isinstance(r, list) or len(r) != 5 for r in v):
                        issues.append('replicates are not 1000 x 5')
                elif path == 'site/suppressed':
                    if not all(isinstance(x, str) for x in v):
                        issues.append('site/suppressed holds a non-label')
                elif len(v) > 3 or any(isinstance(x, list) for x in v):
                    issues.append('long or nested list: ' + path)
        walk(doc, '')
        return n[0], issues


# ------------------------------------------------------------------------------------------------ run trees
def load_tree(root):
    out = {}
    for d, _, files in os.walk(root):
        for name in files:
            p = os.path.join(d, name)
            with open(p, 'rb') as f:
                out[os.path.relpath(p, root).replace(os.sep, '/')] = f.read()
    return out


def manifest_lines(data):
    return [line.split(None, 1) for line in data.decode('utf-8').splitlines() if line.strip()]


def verify_manifests(tree):
    """(entries recomputed, issues) for every seed, pair and joint manifest, and the status record's manifest digests."""
    n, issues = 0, []
    for rel, data in sorted(tree.items()):
        if not rel.endswith('/SHA256SUMS.txt'):
            continue
        base = rel[:-len('SHA256SUMS.txt')] if rel.startswith('pair/') else ''
        for h, name in manifest_lines(data):
            n += 1
            target = base + name.strip()
            if target not in tree or sha(tree[target]) != h:
                issues.append('%s: %s' % (rel, name.strip()))
    if 'run/STATUS.json' in tree:
        for s, e in json.loads(tree['run/STATUS.json'].decode('utf-8')).get('seeds', {}).items():
            if e.get('products_sha256'):
                n += 1
                mp = 'seed/%s/SHA256SUMS.txt' % s
                if mp not in tree or sha(tree[mp]) != e['products_sha256']:
                    issues.append('status record: seed %s manifest' % s)
    return n, issues


def compare_runs(base, other, expect_added=frozenset(), strip_s1=False):
    """`base` is the baseline. expect_added: files that must be exactly the added ones. strip_s1: S1 files and their
    manifest lines are left out on both sides (fault-injection runs, whose S1 files are judged separately)."""
    if strip_s1:
        keep_a, keep_b = [{k: v for k, v in t.items() if not is_s1(k)} for t in (base, other)]
    else:
        keep_a, keep_b = base, other
    res = {'files': 0, 'byte_equal': 0, 'equal_under_exception': [], 'fields_that_differed': [], 'diffs': []}
    added, missing = set(keep_b) - set(keep_a), set(keep_a) - set(keep_b)
    for k in sorted(added ^ set(expect_added)):
        res['diffs'].append(('added file not declared: ' if k in added else 'declared file not added: ') + k)
    for k in sorted(missing):
        res['diffs'].append('missing file: ' + k)
    for rel in sorted(set(keep_a) & set(keep_b)):
        res['files'] += 1
        a, b = keep_a[rel], keep_b[rel]
        if a == b:
            res['byte_equal'] += 1
            continue
        good, fields = _equal_under_exception(rel, a, b, set(expect_added), strip_s1)
        if good:
            res['equal_under_exception'].append(rel)
            res['fields_that_differed'] += ['%s: %s' % (rel, x) for x in fields]
        else:
            res['diffs'].append('content: ' + rel)
    return res


def _equal_under_exception(rel, a, b, declared, strip_s1):
    """Put the baseline's value into the excepted fields of the other file; the bytes must then be the baseline's."""
    try:
        changed = []
        if rel == 'run/STATUS.json':
            da, db = json.loads(a.decode('utf-8')), json.loads(b.decode('utf-8'))
            for s, e in db.get('seeds', {}).items():
                ea = da.get('seeds', {}).get(s, {})
                for k in ('time', 'products_sha256'):
                    if k in e and k in ea and e[k] != ea[k]:
                        e[k] = ea[k]
                        changed.append('%s.%s' % (s, k))
            return encode(db) == a, changed
        if re.fullmatch(r'run/ACCESS_%s\.jsonl' % SEED_RX, rel):
            la, lb = a.decode('utf-8').splitlines(), b.decode('utf-8').splitlines()
            if len(la) != len(lb):
                return False, []
            out = []
            for x, y in zip(la, lb):
                dx, dy = json.loads(x), json.loads(y)
                if 'time' in dx and 'time' in dy and dx['time'] != dy['time']:
                    dy['time'] = dx['time']
                    changed.append('time')
                out.append(json.dumps(dy, sort_keys=True) + '\n')
            return ''.join(out).encode('utf-8') == a, changed
        if re.fullmatch(r'seed/%s/INPUT_STATUS\.json' % SEED_RX, rel):
            da, db = json.loads(a.decode('utf-8')), json.loads(b.decode('utf-8'))
            if 'seconds' in da and 'seconds' in db and da['seconds'] != db['seconds']:
                db['seconds'] = da['seconds']
                changed.append('seconds')
            return encode(db) == a, changed
        if rel == 'joint/DONE':
            return bool(DONE_RX.fullmatch(a) and DONE_RX.fullmatch(b)), ['time']
        m = re.fullmatch(r'seed/(%s)/SHA256SUMS\.txt' % SEED_RX, rel)
        if m or rel == 'joint/SHA256SUMS.txt':
            own = 'seed/%s/INPUT_STATUS.json' % m.group(1) if m else None

            def lines(data, side):
                out = []
                for line in data.decode('utf-8').split('\n'):
                    parts = line.split('  ', 1)
                    name = parts[1] if len(parts) == 2 else None
                    if name is not None and is_s1(name) and (strip_s1 or (side == 'other' and name in declared)):
                        changed.append('line ' + name)
                        continue
                    if own and name == own and re.fullmatch('[0-9a-f]{64}', parts[0]):
                        line = '*  ' + name
                    out.append(line)
                return out
            la, lb = lines(a, 'base'), lines(b, 'other')
            return la == lb, sorted(set(changed)) + (['INPUT_STATUS.json line'] if own else [])
        return False, []
    except (ValueError, AttributeError, TypeError, KeyError):
        return False, []


# ------------------------------------------------------------------------------------------------ call counters
def check_counts(rec, step, first_seed=False):
    """Issues in one entry_counted record. Analysis scopes: no counted call and no foreign file; host: positive control."""
    issues = []
    counts, opened = rec.get('counts') or {}, rec.get('opened') or {}
    scopes = ('prepare', 'run') if step != 'joint' else ('joint',)
    if set(counts) != set(scopes) | {'host'}:
        issues.append('scopes %s' % sorted(counts))
    for scope in scopes:
        if counts.get(scope) != {'analysis_calls': 1}:
            issues.append('%s: counted calls %r' % (scope, counts.get(scope)))
    for scope, o in opened.items():
        if scope not in scopes or o.get('other'):
            issues.append('%s: foreign files %r' % (scope, o.get('other', [])[:3]))
    host = counts.get('host') or {}
    if step != 'joint':
        need = ['provider:select_provider', 'provider:construct', 'provider:consume_attempt', 'truth_entry:scan',
                'truth_entry:annotations', 'truth_entry:standin_file_open', 'cache_build:Cache', 'cache_build:Cache.load',
                'cache_build:prepare_mapping', 'selection:donor_pools'] + (['cache_build:build_matrix'] if first_seed else [])
    else:
        need = ['cache_build:build_matrix']
        for k in host:
            if k.startswith(('provider:', 'truth_entry:')):
                issues.append('joint host made %s' % k)
    for k in need:
        if not host.get(k):
            issues.append('positive control absent: %s' % k)
    return issues


def check_s1_run(tree, rcs, schema, ids):
    """Supplement 10B item 1 for a run without an injected fault. rcs: {step: rc}. Returns (paths checked, issues)."""
    n, issues = 0, []
    for rel in sorted(tree):
        if rel.endswith('_FAILURE.json'):
            issues.append('failure file: ' + rel)
    for step, rc in rcs.items():
        if rc != 0:
            issues.append('rc %s of %s' % (rc, step))
    for s in SEEDS + (None,):
        rel = s1_main(s)
        mp = 'joint/SHA256SUMS.txt' if s is None else 'seed/%d/SHA256SUMS.txt' % s
        if rel not in tree:
            issues.append('not written: ' + rel)
            continue
        doc = json.loads(tree[rel].decode('utf-8'))
        if doc.get('status') != 'complete':
            issues.append('status %r: %s' % (doc.get('status'), rel))
        if s is not None:
            ds = doc.get('donor_sequence') or {}
            if ds.get('equal') is not True or not ds.get('item12_sha256') or ds['item12_sha256'] != ds.get('hook_sha256'):
                issues.append('donor digests: ' + rel)
        if mp not in tree or rel not in [x[1].strip() for x in manifest_lines(tree[mp])]:
            issues.append('not in its manifest: ' + rel)
        k, bad = schema.check(rel, doc, ids)
        n += k
        issues += ['%s: %s' % (rel, x) for x in bad]
    return n, issues
CL436_S11_PAYLOAD_5C2E
cat > $TS/TESTS.sha256 <<'CL436_S11_PAYLOAD_5C2E'
03219855b1544ff5ad52daa6c460383385e805cb5b5d7d6860ba325d7fe12701  dev32.tar.sha256
b77780c47d67e4ade27143cc5cb4cddbd25717a193baa2c357ae069b79f5fefe  expect11.py
99cb7d220121b1738a9f00b4a3fc6057d95081135a56882f1cdcad74a8072bf9  lib11.py
8d5a628ecb66d3515a27715d034c92b3d8a333189be1b5c49fd12b80ff12de57  m_cohort.py
494fb85ac29dc1bee7627e998021433e69bb88d7045a831ba3cca102f12fa8d3  m_layout.py
9c0ff7fcf72bac9be7c71309515bd131df79d20e7583b7dce017975ee985186f  m_release.py
48a470379021ffec3cf701c9d94b1b39bcb2b2badbbf51816c4c62ded3433e3d  m_run.py
42a097e7da06a8262b70033aef67fbb2022b7cbe44008a0f6809a65d7f8c301c  m_timed.py
a8c3d33942b877e06f582b2e7dfb4c16bd94c0e9602e419b9562b01431d9fe13  master11.sh
a471325852b5e4e01eb600fdf510f618c78caabfc5e605364ebd00d8615593f7  s1_prepare_check.py
743862b1b18662ff04d3c555babd6ea7988b0484834570cc1811767e75380796  t11_cohort.diff
728bfbe7ca257d2385b0ad47e55f66c1fc68846b80ecfdbdd48f5286f4fb56a5  t11_cohort.py
61ae3ee2f722152ee25e29efda44220111d519dfa4376c3ed9b513662345bbde  t_check11.py
e7628ed596008748381337737823150d4624b5d7fae5c80d78cd82ef7b35ad0b  tlib.py
CL436_S11_PAYLOAD_5C2E
patch --quiet -o $TS/t11_cohort.py $D/standin/cohort.py < $TS/t11_cohort.diff || { echo "STOP: patch"; exit 4; }
(cd $TS && sha256sum -c TESTS.sha256) || { echo "STOP: script digests"; exit 4; }
echo "deployed $(date -Ins)"; ls $TS | tr "\n" " "; echo
