"""CL217 local SHA recheck (read-only).  Recomputes SHA-256 of every local file whose SHA is quoted (full or as
prefix...suffix) in CL181 v2 / CL182 v3 / CL183 v3, or in a file those dispatches defer to (ADDENDUM_07,
WRAPPER_BINDING final, CONVERTER_BINDING).  Writes nothing except stdout.
usage: python -I -B cl217_sha_check.py T5_ROOT
"""
import hashlib
import json
import os
import sys

# (quoted_in, relative path, quoted value: full 64 hex, or 'prefix…suffix', or 'prefix…')
REFS = [
    # ---- CL181 v2
    ('CL181v2:3', 'cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate.md', '436ebd72fd6fb2024b312443d58190b4b238bb02fff6d5180169bc187a08144f'),
    ('CL181v2:3', 'cl185_seed1_consistency_review/REPORT_CL185.md', '35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156'),
    ('CL181v2:3', 'cl107_formal_v3/evidence/formal/status_read_08/STATUS_READ_08_REPORT_FORMAL.md', '5db97860ab31de2ee91c2236c975d1c85a4b96ab49de8c9910e45d46f31ac79a'),
    ('CL181v2:8', 'cl165_seed3_formal_labelfree/REPORT_CL165.md', '0969b912…40cc'),
    ('CL181v2:9', 'cl166_seed3_usability_gate/REPORT_CL166.md', '509871de…03e9'),
    # ---- CL182 v3
    ('CL182v3:3', 'cl185_seed1_consistency_review/REPORT_CL185.md', '35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156'),
    ('CL182v3:11', 'cl167_seed3_scoring_and_descriptives/REPORT_CL167.md', '206ef91b…8e35'),
    ('CL182v3:14', 'cl152_seed2_oracle_descriptives/cl152_desc.py', '072fa085…'),
    ('CL182v3:14', 'cl167_seed3_scoring_and_descriptives/cl167_wrap.py', 'cb7b0d38…'),
    ('CL182v3:19', 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md', '9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd'),
    ('CL182v3:25', 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_07.md', '8f00ad6a0e77a5be47fd512528b25ee9255aae13ee75ae1ccde355e8763c233f'),
    ('CL182v3:25', 'cl169_seed3_posthoc_replication/REPORT_CL169.md', '6237b372d9bb1bb8b53d2c2cd3eb5179470082d918208ed40437fa72515556b8'),
    ('CL182v3:32', 'cl178_b6_ego_vs_nonego/cl178_b6.py', 'ad152d17…'),
    # ---- ADDENDUM_07 (CL182 v3 §2b defers to it)
    ('ADD07:13', 'cl155_seed2_posthoc_analyses/PROMPT_CL155_seed2_posthoc_analyses.md', '1fe0f4abfb5b9c99fa618be5ed74aca4a237d77382d14d53dffd53232e3b324f'),
    ('ADD07:13', 'cl155_seed2_posthoc_analyses/PROMPT_CL155_SUPPLEMENT_01.md', '499b7b9cd3bfd356b482b254631a83d96ba752bb9cb57480e7b51f6a7cdc1a77'),
    ('ADD07:13', 'cl158_seed2_posthoc_round2/PROMPT_CL158_seed2_posthoc_round2.md', '354fc75b0d4806e346b8f6799fdc171b47d3ccc41531643766f1be42026c0d1d'),
    ('ADD07:14', 'cl155_seed2_posthoc_analyses/cl155_posthoc.py', '4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640'),
    ('ADD07:14', 'cl158_seed2_posthoc_round2/cl158_posthoc2.py', '596cd7dff958da4f83b49276ec65457ef224d81f4df35d40d7849fc6f0388f7e'),
    ('ADD07:14', 'cl169_seed3_posthoc_replication/cl169_wrap155.py', '6fcc94cfc2de1d2b665d931ca730577cb71c425d1d5dd8829d174ec36a6e4a14'),
    ('ADD07:14', 'cl169_seed3_posthoc_replication/cl169_wrap158.py', 'ec35068a9a60d5847aa1f7a554edc63e69ba6790a1c004d70cb96eaca994fd15'),
    ('ADD07:14', 'cl169_seed3_posthoc_replication/cl169_store.py', 'cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959'),
    ('ADD07:3', 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md', '9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd'),
    ('ADD07:6', 'cl185_seed1_consistency_review/REPORT_CL185.md', '35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156'),
    # ---- CL183 v3
    ('CL183v3:3', 'cl185_seed1_consistency_review/REPORT_CL185.md', '35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156'),
    ('CL183v3:26', 'cl172_additivity_and_cheap_estimators/cl172_sampler.py', 'e4afc1bb…'),
    ('CL183v3:26', 'cl172_additivity_and_cheap_estimators/cl172_analysis.py', '60965bf6…'),
    ('CL183v3:30', 'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md', 'a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0'),
    ('CL183v3:30', 'cl176_cross_seed_additivity/cl176_cross.py', '20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d'),
    ('CL183v3:35', 'cl173_label_converter/CONVERTER_BINDING.md', '69ba3bd8…'),
    # ---- WRAPPER_BINDING final (CL183 v3 §0 defers to it)
    ('WB:11', 'cl189_cross_seed_wrappers/wrap_cl168.py', '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301'),
    ('WB:12', 'cl189_cross_seed_wrappers/wrap_cl176.py', '73866feb3d791da302740d5d19af0adf165c57a78e8d34d688c072a647ce1dbf'),
    ('WB:13', 'cl189_cross_seed_wrappers/cl189_compare.py', '63698a606ca5d7389000ad1ef4f9e3a0dc7bfd2e5556bfddbe97ea9f7448571b'),
    ('WB:14', 'cl189_cross_seed_wrappers/tests/test_wrappers.py', 'f97ddf69af7e8e1310b24ca21d8b4832adf71090c37541fe42082b9d6ee89de8'),
    ('WB:15', 'cl189_cross_seed_wrappers/cl189_real_tests.py', '787c33e06f2a4822aa840fdbb6271abe3793d70f295b36b446fcee6466ddb1d5'),
    ('WB:21', 'cl168_cross_seed_s2_s3/cl168_cross.py', 'ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902'),
    ('WB:22', 'cl176_cross_seed_additivity/cl176_cross.py', '20dabc5ac06602f08116a4d72be4981822ed92b9020c1e6b46f78057f0abfc0d'),
    ('WB:23', 'cl172_additivity_and_cheap_estimators/cl172_run.py', '33310765ebf7c760e2b43209b7cb0bfe3d36da2ecc7dd99a6413ca333a78c449'),
    ('WB:24', 'cl172_additivity_and_cheap_estimators/cl172_analysis.py', '60965bf6…6b0f'),
    ('WB:24', 'cl172_additivity_and_cheap_estimators/cl172_sampler.py', 'e4afc1bb…9d08'),
    ('WB:155', 'cl189_cross_seed_wrappers/results/REAL_TESTS.json', '5f1fa152…3a15'),
    # ---- CONVERTER_BINDING (CL183 v3 §5.2 defers to it)
    ('CB:11', 'cl173_label_converter/code/cl173/convert.py', '42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233'),
    ('CB:12', 'cl173_label_converter/code/cl173/assemble.py', 'abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1'),
    ('CB:13', 'cl173_label_converter/code/cl173/common.py', '429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50'),
    # ---- the seven CL217 inputs
    ('CL217:15', 'cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_v3.md', '1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29'),
    ('CL217:16', 'cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_v3.md', 'fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f'),
    ('CL217:17', 'cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_v2.md', 'e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c'),
    ('CL217:18', 'cl185_seed1_consistency_review/REPORT_CL185.md', '35ba171f27bcc0d260d7462eb82436c038d3b98899388aff09224d673ddfe156'),
    ('CL217:19', 'cl189_cross_seed_wrappers/WRAPPER_BINDING.md', '79d25e9b86debdc840684fbdb815c5e7330567ae12042e14742fa97357545b1d'),
    ('CL217:20', 'cl189_cross_seed_wrappers/REPORT_CL189.md', 'a4818de571b713cb38b5b8d99f671dc66ff07b6549deee9c664154aff50164f2'),
    ('CL217:21', 'cl207_delete_nuplan_copy_241/REPORT_CL207.md', '65cf116c2d3f29929b44ca2513fe87d22b56c1baa2e355b40abeb6aa4be73e24'),
]


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def match(got, quoted):
    if '…' not in quoted:
        return got == quoted
    pre, suf = quoted.split('…', 1)
    return got.startswith(pre) and got.endswith(suf)


def main(root):
    rows, bad = [], 0
    for where, rel, q in REFS:
        p = os.path.join(root, *rel.split('/'))
        if not os.path.isfile(p):
            rows.append({'quoted_in': where, 'path': rel, 'quoted': q, 'actual': None, 'ok': False, 'note': 'missing'})
            bad += 1
            continue
        g = sha(p)
        ok = match(g, q)
        bad += (not ok)
        rows.append({'quoted_in': where, 'path': rel, 'quoted': q, 'actual': g, 'ok': ok})
    print(json.dumps({'n': len(rows), 'mismatch_or_missing': bad, 'rows': rows}, indent=1, ensure_ascii=False))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
