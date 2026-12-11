"""CL436 supplement 12: code lines behind the release-gap leads (process walk and the read-only audit agent's report).

A listing: it prints lines and occurrence counts from the named dev33 members and judges nothing. The reasoning from
lines to a gap is in the report and is marked there as read from code, not executed. Members are verified against the
digest list first.
"""
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parent.parent
D = S / 'stage/dev33'
members = {x[66:]: x[:64] for x in (S / 'stage/dev33.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]}
text = {}
for rel, want in members.items():
    b = (D / rel).read_bytes()
    if hashlib.sha256(b).hexdigest() != want:
        print('STOP: member differs from the digest list', rel)
        sys.exit(1)
    text[rel] = b.decode('utf-8', 'replace').split('\n')
WOMDR = [r for r in members if r.startswith('womdr/')]
print('members compared', len(members), '| different 0')
LEADS = [
    ('E01 native code: loaded after the manifest, checked for existence only',
     [('womdr/seed_main.py', r'REL\.match_manifest|prov = select_provider'), ('womdr/provider.py', r'is_file\(\)|import window_candidates_stage0_v2|OmegaConf\.load|from causal_labels_pb2|sys\.path\.insert'),
      ('womdr/release.py', r'for name, mod in sorted\(sys\.modules|if files\.get\(p\) != h')]),
    ('E02 consumption and freshness live in the run root only',
     [('womdr/seed_main.py', r"in run_status\(root\) or os\.path\.exists"), ('womdr/provider.py', r"path = os\.path\.join\(run_dir, 'ACCESS|os\.O_CREAT"),
      ('womdr/release.py', r"names another run root|for name in \('release_for_this_read'")]),
    ('E03 any stop before access is recorded and refuses a relaunch in that root',
     [('womdr/seed_main.py', r"W\.seed_state\(seed, 'stopped'\)|ENV\.establish|check_seed_order\(root, seed\)$|check_existing\(root, seed\)$")]),
    ('E04 stage-0 objects against the cache maps only after the scan',
     [('womdr/seed_main.py', r"prov\.scan\(seed|\[:n_occ\] != list|stage-0 objects differ"), ('womdr/items18.py', r"w\['context'\], fit\['alpha'\]")]),
    ('E05 locator files: metadata only before access',
     [('womdr/provider.py', r"isinstance\(v\.get\('path'\), str\)|with open\(loc\['path'\]|os\.path\.isfile\(str\(ann")]),
    ('E06 shared matrix and stale product directories are met after the scan',
     [('womdr/seed_main.py', r"M = shared_matrix|if not os\.path\.exists\(path\):|W\.jsonl\('seed/%d/CENSUS"), ('womdr/joint_main.py', r'shared matrix files not bound')]),
    ('E07 post-consumption imports',
     [('womdr/item12.py', r'^        import cl'), ('womdr/arms.py', r'^        (import|from) '), ('womdr/joint_main.py', r'import cl172_analysis')]),
    ('E08 chunk is first read after consumption and is not validated',
     [('womdr/arms.py', r"cfg\.get\('chunk'"), ('cl298/cl259_core.py', r'out = \[\(np\.empty\(len\(pri\)\)|range\(0, len\(pri\), chunk\)')]),
    ('E09 original products are written after all hooks',
     [('womdr/seed_main.py', r"h\.run\(seed_ctx\)|stage = 'write'")]),
    ('E10 hard 12 GiB resident limit inside the arms stage',
     [('cl298/cl298_core.py', r'RSS_LIMIT_GB = |raise ResourceStop|rss_check\('), ('womdr/arms.py', r"X8\.score_ext|k != 'rss_gb'")]),
    ('E11 configuration: file not hashed; only digest strings kept',
     [('womdr/entry.py', r'cfg = json\.load|with open\(a\.config'), ('womdr/release.py', r"out\[prefix\] = cfg\[1\]|man\['inputs'\] != cfg_inputs")]),
    ('E12 joint receives no release',
     [('womdr/entry.py', r'run_joint\(cfg, a\.root\)'), ('womdr/joint_main.py', r"def run_joint|if 'projection_sign' in|W\.json\('joint/THRESHOLDS"),
      ('womdr/readings.py', r"Frozen\(cfg\['addendum'\]\)|import cl253_core"), ('womdr/seed_main.py', r"sys\.path\.insert\(0, cfg\['frozen_dir'\]\)")]),
    ('E13 mode standin without a release skips release and manifest',
     [('womdr/seed_main.py', r"if release\[0\] or mode == 'real'|if verified is not None:"), ('womdr/provider.py', r"return SyntheticProvider\(cfg\['standin_truth'\]")]),
    ('E14 hashed bytes and executed bytes',
     [('womdr/release.py', r"f\.endswith\(\('\.py', '\.md', '\.json'\)\)|site-packages' \+ os\.sep|if not rf\.startswith"), ('womdr/environment.py', r'dont_write_bytecode'),
      ('frozen/statistics_core.py', r'if clamp:assert')]),
    ('E15 declarations',
     [('womdr/release.py', r"'manifest_sha256'\)|gv\.get\('reader_spec_sha256'\)|if commit not in ts_text")]),
]
for title, parts in LEADS:
    print('## ' + title)
    for rel, rx in parts:
        hit = [(i + 1, line.strip()) for i, line in enumerate(text[rel]) if re.search(rx, line)]
        if not hit:
            print('   (no line matched) %s %r' % (rel, rx))
        for n, line in hit:
            print('   %s:%d | %s' % (rel, n, line[:170]))
print('## occurrences in womdr/ of what would close a gap')
for name, rx in (('stage0_code (hash or use)', r'stage0_code'), ('chunk from the configuration', r"cfg[^\n]*'chunk'"),
                 ('release in joint_main', r'verify_release|match_manifest|RELEASE\.json'), ('__pycache__', r'__pycache__'),
                 ('PYTHONOPTIMIZE or sys.flags', r'PYTHONOPTIMIZE|sys\.flags'), ('configuration file digest', r'sha256_file\(a\.config|config_sha')):
    rels = ['womdr/joint_main.py'] if name.startswith('release in') else WOMDR
    hit = ['%s:%d' % (r, i + 1) for r in sorted(rels) for i, line in enumerate(text[r]) if re.search(rx, line)]
    print('   %-32s %d %s' % (name, len(hit), hit))
