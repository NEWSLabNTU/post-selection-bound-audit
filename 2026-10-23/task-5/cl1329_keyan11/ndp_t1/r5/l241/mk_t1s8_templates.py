"""Make the r08 supervisor and send templates and their builder from the r07 ones (research 11, 2026-12-24, PC only;
SUPP03 43ab8a21 section 2 "自己的打包、部署、判读脚本出错，照旧自己修、换新编号再起"; owner ruling
ORDER_OWNER_R07_NOW_20261224.md).  r07 ended (rc 0) with every early seal refused by seal36 (the object-id lists slots
and outside); r08 runs kit 05 (entry37 with seal37) under the same rules: measured against S5 (the lanes still run), a
rule stop leads to r09 after every S5 process has exited.  Only names, the attempt numbers and the kit change:
  sup_t1s8.template.sh  from sup_t1s7.template.sh
  run_t1s8.template.sh  from run_t1s7.template.sh
  build_t1s8_01.py      from build_t1s7_01.py (kit 05 archive and FILES.json; no probe this time: the supervisor logic
                        is r07's, which ran its whole path on 241)
Each replacement is counted; files are written exclusively."""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()


def load(name, h):
    b = (HERE / name).read_bytes()
    assert sha(b) == h, name
    t = b.decode('utf-8')
    assert '\r' not in t
    return t


def rep(t, old, new, n=1):
    assert t.count(old) == n, (old[:80], t.count(old), n)
    return t.replace(old, new)


R7 = '/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r07'
R8 = '/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08'
R9 = '/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r09'


def shift(t):
    """R8 -> R9 first, then R7 -> R8 (names, variables and their uses)."""
    n8, n7 = t.count('$R8'), t.count('$R7')
    t = rep(t, 'R8=' + R8, 'R9=' + R9)
    t = t.replace('$R8', '$R9')
    t = rep(t, 'R7=' + R7, 'R8=' + R8)
    t = t.replace('$R7', '$R8')
    assert t.count('$R9') == n8 and t.count('$R8') == n7 and '$R7' not in t and 'R7=' not in t
    return t


sup = load('sup_t1s7.template.sh', sha((HERE / 'sup_t1s7.template.sh').read_bytes()))
SUP7 = sha(sup.encode())
sup = rep(sup, '''# Supervisor of the NDPNet T1 241 rehearsal chain r07, and only after a rule stop of r07 and the exit of every S5
# process, of r08 (research 11, 2026-12-24; owner ruling ORDER_OWNER_R07_NOW_20261224.md; SUPP03 43ab8a21 section 2;
# "首读没有批").  Written once by run_t1s7_01.sh into the r07 root as launch/sup.sh and started there detached; its record
# is launch/sup.txt of r07.''', '''# Supervisor of the NDPNet T1 241 rehearsal chain r08, and only after a rule stop of r08 and the exit of every S5
# process, of r09 (research 11, 2026-12-24; owner ruling ORDER_OWNER_R07_NOW_20261224.md; SUPP03 43ab8a21 section 2;
# "首读没有批").  Written once by run_t1s8_01.sh into the r08 root as launch/sup.sh and started there detached; its record
# is launch/sup.txt of r08.  r08 version of the r07 supervisor (sup_t1s7.template.sh): kit 05 (entry37 with seal37,
# after r07's seals were all refused by seal36 on the object-id lists slots and outside); names and attempts only.''')
sup = rep(sup, 'after every S5 process has exited, attempt r08 starts here by itself.',
          'after every S5 process has exited, attempt r09 starts here by itself.')
sup = rep(sup, '# $1 attempt, $2 root: archives (r08 copies r07\'s), digests, unpack, addendum',
          '# $1 attempt, $2 root: archives (r09 copies r08\'s), digests, unpack, addendum')
sup = shift(sup)
sup = rep(sup, 'attempt NDPNet-T1-REHEARSAL-r07 "$R8" 1', 'attempt NDPNet-T1-REHEARSAL-r08 "$R8" 1')
sup = rep(sup, 'attempt NDPNet-T1-REHEARSAL-r08 "$R9" 0', 'attempt NDPNet-T1-REHEARSAL-r09 "$R9" 0')
assert 'r07' not in sup.split('names and attempts only.', 1)[1]

run = load('run_t1s7.template.sh', sha((HERE / 'run_t1s7.template.sh').read_bytes()))
RUN7 = sha(run.encode())
run = rep(run, '''# NDPNet T1 241 whole chain with the early seal, attempt r07 (research 11, 2026-12-24;''',
          '''# NDPNet T1 241 whole chain with the early seal, attempt r08 (research 11, 2026-12-24; r08 version of
# run_t1s7.template.sh: kit 05 with entry37 and seal37, after r07's seals were all refused by seal36; names only;''')
run = rep(run, '''# Throwaway root r07 (r05 and r06 roots stay as they are), never the real attempt, synthetic truth (the S5 background
# recipe) on the real label-free inputs, T1 entry r6 (entry36 with seal36), kit 04, the real launcher t1/t1_outer.py;''',
          '''# Throwaway root r08 (r05, r06 and r07 roots stay as they are), never the real attempt, synthetic truth (the S5
# background recipe) on the real label-free inputs, T1 entry r7 (entry37 with seal37), kit 05, the real launcher t1/t1_outer.py;''')
run = rep(run, '''# This script, sent once with ssh_log.py --allow-term-own: host and name checks (r07, r08 and the real root absent, r03
# present, no supervisor running) -> r07 root with admin, journal and launch''',
          '''# This script, sent once with ssh_log.py --allow-term-own: host and name checks (r08, r09 and the real root absent, r03
# present, no supervisor running) -> r08 root with admin, journal and launch''')
run = rep(run, '# session, refusals, dry run, the chain, the S5 checks, the rule stop and r08.',
          '# session, refusals, dry run, the chain, the S5 checks, the rule stop and r09.')
run = shift(run)
assert 'r07' not in run.split('names only;', 1)[1].replace('r05, r06 and r07 roots', '')

bld = load('build_t1s7_01.py', sha((HERE / 'build_t1s7_01.py').read_bytes()))
BLD7 = sha(bld.encode())
bld = rep(bld, '''"""Render the 241 r07 files from their templates''', '''"""Render the 241 r08 files from their templates (r08 version of build_t1s7_01.py: kit 05, no probe)''')
bld = rep(bld, '''usage: python -I -B build_t1s7_01.py
  sup_t1s7_01.sh   the supervisor text (from sup_t1s7.template.sh), as it will be written to the r07 root
  run_t1s7_01.sh   the one script sent to 241 (from run_t1s7.template.sh): embeds p01.tgz (b35037e9...), the kit 04
                   archive t1.tgz (a15fc4cf...) as base64 and the supervisor text with its digest
  sup_probe_01.sh  the read-only probe (from sup_probe.template.sh): the same supervisor text run with SUP_PROBE=1''',
          '''usage: python -I -B build_t1s8_01.py
  sup_t1s8_01.sh   the supervisor text (from sup_t1s8.template.sh), as it will be written to the r08 root
  run_t1s8_01.sh   the one script sent to 241 (from run_t1s8.template.sh): embeds p01.tgz (b35037e9...), the kit 05
                   archive t1.tgz (ae411dcf...) as base64 and the supervisor text with its digest''')
bld = rep(bld, '''ssh_log.py's refusal patterns after removing that form, as ssh_log.py does with --allow-term-own.  Writes only these
three new files here (refuses to overwrite)."""''', '''ssh_log.py's refusal patterns after removing that form, as ssh_log.py does with --allow-term-own.  Writes only these
two new files here (refuses to overwrite)."""''')
bld = rep(bld, "KIT_TGZ = 'a15fc4cfea7277b41cc09ebcb59412376fd3bbd56b799a7fc2c0368fdd123021'",
          "KIT_TGZ = 'ae411dcf1cb14fd26d13a003be674733e6b5f04f33efb26c3205e3c36b3d4294'")
bld = rep(bld, "KIT = '446804d2f8cb73f9da66321d80d75fa5e61865e2347206987eb5ccc083a9742d'",
          "KIT = 'ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6'")
bld = rep(bld, "kit = (R5 / 'kit04' / 't1.tgz').read_bytes()", "kit = (R5 / 'kit05' / 't1.tgz').read_bytes()")
bld = rep(bld, "assert sha((R5 / 'kit04' / 't1' / 'FILES.json').read_bytes()) == KIT",
          "assert sha((R5 / 'kit05' / 't1' / 'FILES.json').read_bytes()) == KIT")
bld = rep(bld, "sup = tpl('sup_t1s7.template.sh',", "sup = tpl('sup_t1s8.template.sh',")
bld = rep(bld, "run = tpl('run_t1s7.template.sh',", "run = tpl('run_t1s8.template.sh',")
bld = rep(bld, "probe = tpl('sup_probe.template.sh', ('__SUP__', '__SUP_SHA__')).replace('__SUP_SHA__', SUP_SHA).replace('__SUP__', sup)\n", '')
bld = rep(bld, "for name, text in (('sup_t1s7_01.sh', sup), ('run_t1s7_01.sh', run), ('sup_probe_01.sh', probe)):",
          "for name, text in (('sup_t1s8_01.sh', sup), ('run_t1s8_01.sh', run)):")
bld = rep(bld, "    if name != 'sup_t1s7_01.sh':", "    if name != 'sup_t1s8_01.sh':")
bld = rep(bld, """with open(HERE / 'sup_t1s7_01.sh', 'xb') as f:
    f.write(sup.encode('utf-8'))
with open(HERE / 'run_t1s7_01.sh', 'xb') as f:
    f.write(run.encode('utf-8'))
with open(HERE / 'sup_probe_01.sh', 'xb') as f:
    f.write(probe.encode('utf-8'))
for name in ('sup_t1s7_01.sh', 'run_t1s7_01.sh', 'sup_probe_01.sh'):""", """with open(HERE / 'sup_t1s8_01.sh', 'xb') as f:
    f.write(sup.encode('utf-8'))
with open(HERE / 'run_t1s8_01.sh', 'xb') as f:
    f.write(run.encode('utf-8'))
for name in ('sup_t1s8_01.sh', 'run_t1s8_01.sh'):""")
assert 't1s7' not in bld.split('r08 version of build_t1s7_01.py', 1)[1] and 'kit04' not in bld and 'probe' not in bld.split('"""', 2)[2]
for name, text in (('sup_t1s8.template.sh', sup), ('run_t1s8.template.sh', run), ('build_t1s8_01.py', bld)):
    with open(HERE / name, 'xb') as f:
        f.write(text.encode('utf-8'))
    print(name, sha(text.encode('utf-8')))
print('from', 'sup_t1s7.template.sh', SUP7, 'run_t1s7.template.sh', RUN7, 'build_t1s7_01.py', BLD7)
