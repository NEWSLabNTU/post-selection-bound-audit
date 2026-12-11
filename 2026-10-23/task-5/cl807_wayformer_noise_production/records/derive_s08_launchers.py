r"""CL807 dispatch 46d78c38 section 1 steps 2-5, seed 08, step B: derive the seed-08 launch and read scripts from the
seed-07 ones by exact, counted replacements. Every replacement must occur the stated number of times, or nothing is
written. Plan 99f6dbe6 (ACCEPTANCE_PLAN_CL807_S08_GATES_r1.md); package records/package_s08_gates_r1 (BUILD output
a8e66814).

Token replacements in every file (counts per file below): s07 -> s08, S07 -> S08, "seed 07" -> "seed 08",
"seed-07" -> "seed-08", plan b6928f96 -> 99f6dbe6. Pin replacements: WAVE 8d718771 -> df238b6f; entry run_cl807_s07.py
ee117286 -> run_cl807_s08.py 0545e0fb; s4_job 275b16dc -> 3b738a19; single reference 72dab729 -> a19f48df; gates
archive 77849188 (683119 B, manifest 1ce1ee30) -> 646c25af (683913 B, manifest 0d5f7db3); tools archive ec83c4e1
(10165 B, manifest 4e8f0a75) -> 9ef1c52c (10170 B, manifest 0d61b6f4). Member counts (37, 6), the B10 pin, the
per-window record module (7bcde2f5), s4_compare (35281356) and test r3 (66f6317d) are the same for both seeds.
The local wait's time basis is restated from seed 07's shard pace. After the replacements no seed-07 token or pin may
remain and every file keeps its line count.
usage: python -I -B derive_s08_launchers.py
"""
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parent

WAVE = ('8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48',
        'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16')
ENTRY = ('ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
         '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741')
S4JOB = ('275b16dc50ac83c1d1c14c4ba5d2bdcc227bde0e2bdedc8cc6bc6375d9c18837',
         '3b738a193f795c2481bf0d3661297796059045fec4c0ea4e93722f45f161fdbd')
SINGLE = ('72dab7292d1e0b360314bac7189b55134f6b7aec7c5ce4e8513e95258e564719',
          'a19f48df79d274e548ac27b8cdb72dbb252570a0ecacc51972d3e0cbbe554679')
GATES_SHA = ('778491882ce53163022a1642986709523622cbd4ea9d9d85a36541c7d34acda6',
             '646c25af869fb57bb1bc16811d185b7b136ed7c2932ca4828ff2144143c6019d')
GATES_BYTES = ('bytes=683119', 'bytes=683913')
GATES_MANIFEST = ('1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236',
                  '0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe')
TOOLS_SHA = ('ec83c4e1d8896475fb722217d14efb41112f71d9c9f2cd953b1dd81447ee78cf',
             '9ef1c52cb789094daabcc4e04f06981a32b33184ab2690c775d1af431a682752')
TOOLS_BYTES = ('bytes=10165', 'bytes=10170')
TOOLS_MANIFEST = ('4e8f0a759b5481edee322744d2f77c44152735b27456fb2ba35788e0fce30bc3',
                  '0d61b6f4ea80a1107680786a3ca33bbaa0e7c400b041f547683a34227655bb21')
PLAN = ('b6928f96', '99f6dbe6')
BASIS = ("basis: about 3.9 h for 8 shards at seed\n# 06's single-process pace, with margin)",
         "basis: the eight 07 shards went from 451 to\n# 1739 production windows between their 20:59 and 22:59 "
         "readings, about 4.5 h for 2915; margin for sharing the CPU)")


def tokens(s07, S07, seed, seed_dash, plan=0):
    edits = [('s07', 's08', s07), ('S07', 'S08', S07), ('seed 07', 'seed 08', seed), ('seed-07', 'seed-08', seed_dash)]
    if plan:
        edits.append((PLAN[0], PLAN[1], plan))
    return [e for e in edits if e[2]]


# (source name, source sha256, pin edits applied first, then token edits)
SPECS = [
    ('prepare_s07_roots_142.sh', '5e039b71104835bdf5374395e2660243e5f9f491342aa0414141c067eca3b53b', [],
     tokens(4, 2, 1, 1)),
    ('s07_upload.sftp', 'd00f6d47d5d89765fc65cf6fbf8d2c0b8ed19a6226bc9c6593fb283669cb779e', [], tokens(16, 0, 0, 0)),
    ('install_s07_roots_142.sh', 'e45cfd71fa9935b25bda0ecfcc15c9b826b814be6065d174cb3bcfbf39a6492f',
     [(*GATES_SHA, 1), (*GATES_BYTES, 1), (*GATES_MANIFEST, 1), (*WAVE, 1),
      (*TOOLS_SHA, 1), (*TOOLS_BYTES, 1), (*TOOLS_MANIFEST, 1)], tokens(4, 1, 1, 1)),
    ('dryrun_install_s07_local.py', '8cabde638d20984639ad7de58e504dd77a57d71bcc2ce081e3b27f73bda9e0a6', [], tokens(12, 0, 0, 0)),
    ('start_s07_s4_142.sh', 'c451a86af4c2a2d85f6553145777a609492bea2c05d8f181243cb96de90e2e68',
     [(*WAVE, 1), (*ENTRY, 1), (*S4JOB, 1), (*SINGLE, 1)], tokens(2, 1, 1, 0, plan=1)),
    ('read_s07_s4_status_142.sh', '67320bf33ce55a5f835149c6f43cc306189ed7b6a745c38bb401987c3924fb2a', [], tokens(2, 0, 1, 0)),
    ('read_s07_s4_status_wait_142.sh', '5cfbdf3f44cf2b08bf955a87b69566e2c82f5748cc4524e5af15546c81f90b9a', [],
     tokens(3, 0, 0, 0)),
    ('start_s07_shard0_142.sh', 'e17a034c28a196f4496662b3c964f3054ae07d4304d9666a6aca7245d358e6bb',
     [(*WAVE, 1), (*ENTRY, 1)], tokens(3, 2, 2, 0, plan=1)),
    ('read_s07_first_window_wait_142.sh', 'ab353260e3e1417f5766b55b69b6cc0d470f96e385f9e8de61f1ec6528cd29ec', [],
     tokens(3, 0, 1, 0)),
    ('start_s07_shards_rest_142.sh', '77cfd728ac624d61b0be2a154f7c726a1baa4336d0de9169dcba51e6a0a72b59', [(*WAVE, 1)],
     tokens(5, 2, 2, 0)),
    ('read_s07_shards_status_142.sh', '6f0454781142aa24571cb4f7b8ce1ed97fd5496fb29a811de447a91d3a96db3c', [],
     tokens(4, 1, 1, 0)),
    ('read_s07_shards_status_wait_142.sh', '8e707564d85bef7b1e731da84c035296db6274f63648f90ba9188bd4f9e02e7a', [],
     tokens(4, 1, 0, 0)),
    ('wait_s07_shards_local.sh', '17bd59d6642ec8f0950d8353326cf0714c273e65ee204957dda91691dd85a760', [(*BASIS, 1)],
     tokens(2, 2, 1, 0)),
]
LEFTOVER = ['s07', 'S07', 'seed 07', 'seed-07', PLAN[0]] + [p[0] for p in (WAVE, ENTRY, S4JOB, SINGLE, GATES_SHA,
                                                                       GATES_MANIFEST, TOOLS_SHA, TOOLS_MANIFEST)] + [
    GATES_BYTES[0], TOOLS_BYTES[0]]


def main():
    out = []
    for name, want, pins, edits in SPECS:
        source = R / name
        raw = source.read_bytes()
        if sha256(raw).hexdigest() != want:
            raise SystemExit(f'source digest differs: {name}')
        text = raw.decode('utf-8')
        for old, new, count in pins + edits:
            found = text.count(old)
            if found != count:
                raise SystemExit(f'{name}: expected {count} occurrence(s), found {found}: {old[:70]!r}')
            text = text.replace(old, new)
        left = [t for t in LEFTOVER if t in text]
        if left:
            raise SystemExit(f'{name}: seed-07 token or pin left: {left}')
        if text.count('\n') != raw.decode('utf-8').count('\n'):
            raise SystemExit(f'{name}: line count changed')
        target = R / name.replace('s07', 's08')
        if target.exists():
            raise SystemExit(f'target exists: {target.name}')
        out.append((name, target, text.encode('utf-8'), len(pins), len(edits)))
    for name, target, data, npins, nedits in out:
        with target.open('xb') as handle:
            handle.write(data)
        print('DERIVED', target.name, sha256(data).hexdigest(), len(data), 'from', name, 'pin_edits', npins,
              'token_edits', nedits)
    print('DERIVED_FILES', len(out))


if __name__ == '__main__':
    main()
