"""Authorized repair freeze, after all original and new artificial-data tests pass."""
import sys,json,hashlib,time
from pathlib import Path
R=Path('/root/autodl-tmp/h_run_v1'); A=R/'analysis_code_r2'
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    assert sys.dont_write_bytecode
    assert not (A/'FREEZE.json').exists(), 'r2 already frozen'
    old=json.loads((R/'analysis_code'/'FREEZE.json').read_text())
    for p,v in old['files_sha256'].items(): assert h(R/'analysis_code'/p)==v, 'old frozen file changed'
    for p in ('hstats.py','hrecords.py','test_hstats.py'): assert h(A/p)==old['files_sha256'][p], 'unrelated copied code changed'
    original=(R/'logs'/'repair_original_tests.log').read_text(); added=(R/'logs'/'repair_new_tests.log').read_text()
    assert original.rstrip().endswith('TESTS 10  PASSED 10  FAILED 0')
    assert added.rstrip().endswith('NEW TESTS 4  PASSED 4  FAILED 0')
    assert not (A/'test_tmp').exists(), 'synthetic test files not cleaned up'
    (A/'test_output.txt').write_text(original.rstrip()+'\n'+added.rstrip()+'\nALL TESTS 14  PASSED 14  FAILED 0\n',encoding='utf-8')
    names=['hstats.py','hrecords.py','analyze.py','test_hstats.py','test_rank_units.py','test_output.txt']
    hashes={p:h(A/p) for p in names}
    (A/'SHA256SUMS.txt').write_text(''.join(v+'  '+p+'\n' for p,v in hashes.items()),encoding='utf-8')
    freeze=dict(frozen_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),files_sha256=hashes,
                tests='ALL TESTS 14  PASSED 14  FAILED 0',percentile_rule=old['percentile_rule'],
                original_freeze=old,reason='Authorized correction of missing relative units in nine rank tables; no old numerical definitions or values changed',
                rank_relative_definition='original event-equal cell mean divided by the mean of metric-specific J_1(S0) over distinct represented windows, window-equal',
                diff_sha256=h(R/'repair'/'analyze_r2.diff'),field_audit_sha256=h(R/'repair'/'UNIT_AUDIT.md'),
                parity_script_sha256=h(R/'repair'/'compare_analysis.py'),
                formal_forwards_repeated=0,verification_forwards_repeated=0,
                results_read_before_repair='Only SF rank_swap, rank_delete, rank_shift headers and first two rows; completion metadata, ledgers, cell counts; field/header audit only thereafter')
    (A/'FREEZE.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (R/'repair'/'DEVIATION.json').write_text(json.dumps(dict(reason=freeze['reason'],old_freeze_utc=old['frozen_utc'],new_freeze_utc=freeze['frozen_utc'],
        old_analyze_sha256=old['files_sha256']['analyze.py'],new_analyze_sha256=hashes['analyze.py'],diff_file='repair/analyze_r2.diff',diff_sha256=freeze['diff_sha256'],
        old_code='analysis_code',new_code='analysis_code_r2',old_outputs='analysis',new_outputs='analysis_r2',results_read_before_repair=freeze['results_read_before_repair'],
        old_mm_values_unchanged='to be verified before reporting; any mismatch stops',excluded_timestamp_fields=['meta.started_utc','meta.finished_utc'],
        local_pid_deviation='Initial copy saved tool session 90833 but no OS PID; 161 hashes matched. Subsequent copy OS PIDs recorded in transfer/local_pids.tsv.'),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('REPAIR FROZEN',freeze['frozen_utc'],'analyze.py',hashes['analyze.py'],'TESTS 14/14')
if __name__=='__main__': main()
