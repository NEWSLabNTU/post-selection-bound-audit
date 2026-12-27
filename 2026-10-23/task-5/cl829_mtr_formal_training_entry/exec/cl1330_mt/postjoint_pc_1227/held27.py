"""PC-only projection of a hypothetical *authorised* admin handoff. No opener, CLI or grant.
The holder, not this filter, must authenticate the host, path, release, approval and receipt.
No line, free text, seed, measurement, support size, file name or count is returned."""
import re

RELEASE = 'c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9'
REFERENCE = 'fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67'
ROOT = '/home/thsxw/mtr_womd_first_read_run1/root'
BIND = (ROOT+'/admin/JOINT_step_01.json', ROOT+'/admin/EXIT_joint_01.json',
        ROOT+'/joint/a01', RELEASE, REFERENCE)
END = 'COMPLETE, some values held back'
M = r'(?:L|K|p|TV_own|TV_donor)'
MARK = (r'(?:point/(?:(?:primary|switch|stay|top1)/(?:L|Kp)|(?:donor/(?:own|donor)/'
        r'(?:gain|loss|TV))|band_D_mm|B_mm|zero_counts|gain_side|max_bound_violation_mm)'
        r'|intervals/'+M+r'|companion/(?:top1|min6)/(?:delete|legal_delete)'
        r'(?:/(?:pearson|spearman|sign/[01]/(?:all|switch|stay)(?:/(?:action|window)(?:/donor)?)?))?)')
READ = {'an interpretable seed has no action with D < −1 mm': 'loss_support_absent',
        'values covered by the small-cell rule are suppressed': 'small_cell'}
# Unknown shapes, an endpoint with fewer than two passers or any other inconsistency
# with this run's three accepted seeds must be resolved by the original custodian.
class Hold(Exception):
    pass

def check(ok):
    if not ok:
        raise Hold('admin_unclassified')

def project(*, binding, exit_rc, status, acceptance, out):
    """Arguments are restricted projections. No implicit access by knowing the constants."""
    check(binding == BIND and all(type(v) is int for v in (exit_rc,status,acceptance)))
    check((exit_rc,status,acceptance) == (0,0,2))
    check(type(out) is str and out.endswith('\n') and '\r' not in out and '\ufffd' not in out)
    lines = out[:-1].split('\n')
    check(len(lines)>1 and lines[-1]==END)
    found=set()
    for row in lines[:-1]:
        check(row.startswith('HELD '))
        x=row[5:]
        if re.fullmatch(r'item 12b, arm [FC], 2026100[678]: [1-9][0-9]* cells with four or fewer windows',x):
            pair=('profile','small_cell')
        elif re.fullmatch('projection, three seeds: '+MARK,x):
            pair=('projection','small_cell')
        elif re.fullmatch('joint interval '+M+r', defined in (?:0|[1-9][0-9]{0,2}|1000) of 1000 draws',x):
            pair=('projection_interval','undefined')
        elif x.startswith('reading of the three seeds: '):
            why=x[len('reading of the three seeds: '):]
            check(why in READ)
            pair=('projection_reading',READ[why])
        elif re.fullmatch(r'MTR_F_SUPPLEMENT_PRIVATE\.tsv: (?:2026100[678]|mean), [0-9]+ blank cells, [^\x00-\x1f]+',x):
            # check_extra42.supplement emits this form only with own and why.
            # Deliberately discard the whole explanation without interpreting it.
            pair=('supplement','executed_share_unavailable')
        else:
            raise Hold('admin_unclassified')
        found.add(pair)
    return tuple(sorted(found))
