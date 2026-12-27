"""Build the self-contained packet for the cross-family review of the Wayformer nuPlan D2-B formal read (OpenAI API). Stops on any digest mismatch."""
import hashlib, os, sys
T5 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = 'wayformer_posttraining_ports/policy31/'
D = P + 'cl1025_postfit/'
S = 'cl131_post_seed2_tools/phase_b/ssh_log/7275_10.4.42.241/'
G = 'cl1078_gate_d2b_rehearsal_and_formal_prelaunch/'
FILES = [  # (T5-relative path, expected sha256, first line, last line or None = whole file, role)
 (G + 'WALK_WF_D2B_FORMAL_20261213.md', '7b3d38cd60ef7eaf9298f406b0285a5c61d84c32b2dc7d410ec5e0bd45f3dd75', 1, None, 'under review: walk of the formal run'),
 (G + 'EVIDENCE_WF_D2B_FORMAL_20261213.md', 'b72563998a694a6e8f6c1b985cb6beb59bd4e341c5540664a1af84ccfa576fb9', 1, None, 'under review: evidence inventory'),
 (G + 'DESIGN_WF_D2B_20261213.md', '48dc33b210ec447378ba7a9b8c3510b6c0eeafaa2073ca305ef05cc79b701262', 1, None, 'under review: design page'),
 (G + 'GATE_CL1078_D2B_REHEARSAL_ACCEPT_AND_FORMAL_PREP_r2.md', '42b3bea393fec91956fdb7ff54158aad1c68db42ceaced09c9703562c54413e7', 1, None, 'under review: gate record with pre-runs F-1 to F-8'),
 ('cl966_heldout7b_d2_dev_dependence/DESIGN_D2_DEV_DEPENDENCE_20261205.md', 'c019de96093cca69d03d1139027946a417ac9439b3cb5bb0a2094db9e84366b5', 1, None, 'design page of the same diagnostic for the AutoBot family (method reused)'),
 ('cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md', '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e', 70, 80, 'governing: Wayformer plan, table rows around the D2 row (line 77)'),
 (D + 'run_d2_b_cl1044_r2.sh', 'dff902c23ce593993515e6bc4a72e84aa3945676da2461c3f97c68123bb57553', 1, None, 'code: launcher (formal path is line 14)'),
 (D + 'run_d2_b_chain_cl1044.py', '483f58cbee2b65a88a74d4a609858ad3035d23c22ca6829b7dbe48c5db8caa08', 1, None, 'code: chain (entry as subprocess, then F1)'),
 (D + 'd2_dayseries_b.py', '0b72c4173a2474228020a67d6c40d2221bef75eff82b4a0e8d8c7264260d4bf5', 1, None, 'code: day-series program with the one label open'),
 (D + 'd2_b_entry.py', '332e84f026adcbed278b69094a7de40807a0ad980d7d1e9211bd789734e7df8e', 1, None, 'code: entry checks (setup, authority, unlock)'),
 (D + 'd2_lib.py', '75cd37398255d566cef150852365dcaca2a6194a76c924001f2c582a40619a8f', 1, None, 'code: shared library (frozen-module loader, action rebuild, independent aggregation)'),
 (D + 'd2_compare.py', '2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e', 1, None, 'code: comparator'),
 (D + 'd2_f1.py', '03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7', 1, None, 'code: F1 (label-free)'),
 (D + 'timed_d2_b_host_cl1044.py', '526c44c497fefc4b5bbcbe1fee8f37a37097681e059f1fbc6cd13e722721ce90', 1, None, 'code: timing wrapper used only by the rehearsal'),
 (D + 'prepare_d2_b_host_synthetic_cl1075_r2.py', '11fc0e2e28e55df62f752335f113787b4a3fe679e30054c0999629ae7ace67f3', 1, None, 'code: rehearsal preparation (dry run, synthetic table, synthetic reference)'),
 (P + 'cl1012_r1/labels_r4.py', 'e0e2a60345a9d0ffc332d466ad117d8cf0039a1b48fd0ede6e87aae633add9be', 1, None, 'frozen runtime: label module (open_label_table at 112-155)'),
 (P + 'cl1012_r1/report_r4.py', '09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78', 1, None, 'frozen runtime: reporter'),
 (P + 'variants_v12/core.py', '7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b', 56, 305, 'frozen runtime: core, data structures, aggregation (agg3 at 183-207), components'),
 (P + 'cl1012_r1/run_pipeline_r4.py', 'd4db6cda1e5f90ba724c093fda5edda932ae3a23076174dcac918c9f46dfe574', 130, 310, 'frozen runtime: fit pipeline, the part that writes CONFIG.json and report_P7.json'),
 (P + 'cl1012_r1/wrap_fit_241_r2.sh', '5da520baad8d32fc4d3b20b3136717c6dfdd4472c28a615802740e0bc0aba5a1', 1, None, 'fit wrapper (interpreter path used by the fit)'),
 ('cl1019_wf31_fit_release/AUTHORITY_CL1019_WF31_FIT.json', '2f26a79acbf53f5ec4fb496ca5a62cee3a43fa0451214d841a264736a2260c28', 1, None, 'authority file of the fit (format precedent; the D2-B authority does not exist yet)'),
 ('cl1019_wf31_fit_release/UNLOCK_CL1019_WF31_FIT.json', '6e8d6ff60fbdb458cb90d4ef3136b52aa94908250b216846f27afc43c3450baa', 1, None, 'unlock file of the fit (format precedent)'),
 (D + 'REPORT_CL1075_D2B_241_REHEARSAL_r3.md', '0371e1b8c48c08fed07d0b3aba6697daf4ad51c6974c518cbc09c023086b266d', 1, None, 'executor report: label-free dry run and synthetic rehearsal on the target host'),
 (S + 'stdout.txt', '0483ffdc2ea260aba7f66d8afd0c169af11a614a17c0b9196e64d467bf164cf9', 1, None, 'raw output of the rehearsal (stdout)'),
 (S + 'stderr.txt', '87fee643b4152f2d9217c61b247785335326ab0d24f25e114b360fdc31b945f3', 1, None, 'raw output of the rehearsal (stderr)'),
]
def sha(b): return hashlib.sha256(b).hexdigest()
out = ['# PACKET: Wayformer nuPlan D2-B, formal read of the development label table, cross-family review before release',
       '', 'Each file below is reproduced verbatim with line numbers (format "<n>: <text>"). The header of each file gives its path under T5 (the study root on the coordinator PC), its SHA-256, the line range included and its role. Files named in claims blocks but not reproduced here are not in this packet.', '']
for rel, exp, a, b, role in FILES:
    p = os.path.join(T5, *rel.split('/'))
    data = open(p, 'rb').read()
    d = sha(data)
    if d != exp:
        sys.exit('STOP digest mismatch: %s %s' % (rel, d))
    lines = data.decode('utf-8-sig').splitlines()
    b2 = len(lines) if b is None else b
    if not (1 <= a <= b2 <= len(lines)):
        sys.exit('STOP line range: %s %d-%d of %d' % (rel, a, b2, len(lines)))
    out.append('=' * 8 + ' FILE T5\\%s | sha256 %s | lines %d-%d of %d | %s ' % (rel.replace('/', '\\'), d, a, b2, len(lines), role) + '=' * 8)
    out += ['%d: %s' % (i, lines[i - 1]) for i in range(a, b2 + 1)]
    out.append('')
data = ('\n'.join(out) + '\n').encode('utf-8')
target = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PACKET_WF_D2B_FORMAL_READ_REVIEW.md')
if os.path.exists(target):
    old = open(target, 'rb').read()
    if old != data:
        sys.exit('STOP packet exists with other bytes: %s' % sha(old))
else:
    open(target, 'xb').write(data)
print('packet bytes', len(data), 'sha256', sha(data), 'files', len(FILES))
