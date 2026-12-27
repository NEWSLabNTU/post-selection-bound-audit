"""Builds staged_r6.py from staged_r5.py and mtr_sink34.py from mtr_sink32.py by exact replacements: supplement 04.
Writes the differences to the delivered versions and to the originals. Each old text must occur exactly once."""
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGED = [
('Supersedes staged_r4.py, staged_r3.py,', 'Supersedes staged_r5.py, staged_r4.py, staged_r3.py,'),
('''  C_profile     reply 03: item 12b on arm C with the windows and tiers of F, and C minus F, summaries only
''', '''  C_profile     reply 03: item 12b on arm C with the windows and tiers of F, and C minus F, summaries only
  F_endpoint    supplement 04: five endpoint aggregates (endpoint34), cells and replicate means only
'''),
('A fault inside projection33 or profile33 is that record\'s own state.\nBoth take the trajectories they need',
 'A fault inside projection33, profile33 or endpoint34\nis that record\'s own state. They take what they need'),
('give back the true endpoint. F_statistics holds one number per window instead, S_native_FDE_gain.\n',
 'give back the true endpoint. Supplement 04: no FDE of a single window either, only the five aggregates.\n'),
('import fields31, projection33, profile33\n', 'import fields31, projection33, profile33, endpoint34\n'),
('        self.last=b.last                # memory only, see endpoint_gain\n', ''),
('''def endpoint_gain(fit,ends):
    """Per window: FDE of S0 minus FDE of the input S chose, both uncorrected as in native27; 0 where S did not act."""
    gain=np.zeros(len(ends))
    for i,(s0,swaps) in enumerate(ends):
        if fit.acted['S|F0'][i]:
            gain[i]=s0-swaps[int(fit.s_choice[i])]
    return finite(gain,(len(fit.s_choice),))

def statistics_record(out,z,ends):
''', 'def statistics_record(out,z):\n'),
('''    more={}
    try:
        more['S_native_FDE_gain']=endpoint_gain(z.fit,ends)
        head['S_native_FDE_gain']='FDE of S0 minus FDE of the input S chose, uncorrected, mm; 0 where S did not act'
    except Exception as e:
        head['S_native_FDE_gain']='absent, '+type(e).__name__
    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice,**more)
''', '''    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice)
'''),
("arms=['F_product','F_statistics','F_projection','F_profile']+", "arms=['F_product','F_statistics','F_projection','F_profile','F_endpoint']+"),
('item12=state[\'item12\'],projection=None,profile=None,profile_C=None)', 'item12=state[\'item12\'],projection=None,profile=None,profile_C=None,endpoint=None)'),
("for part in ('F_statistics','F_projection','F_profile','C_profile'):", "for part in ('F_statistics','F_projection','F_profile','F_endpoint','C_profile'):"),
('paths,bias,ends=projection33.Held(core),profile33.Held(profile33.window),[]',
 'paths,bias,ends=projection33.Held(core),profile33.Held(profile33.window),profile33.Held(endpoint34.window)'),
('''            ends.append((jf.last[0],jf.last[[j for j,t in enumerate(m.physical) if t[0]==2]]))
            paths.add(m,a,y)
            bias.add(a,y,m.history,speeds[-1])
''', '''            paths.add(m,a,y)
            bias.add(a,y,m.history,speeds[-1])
            ends.add(m,a,y)
'''),
('projection=None,profile=None,profile_C=None,held=None)', 'projection=None,profile=None,profile_C=None,endpoint=None,held=None)'),
('lambda:statistics_record(out,z,ends))', 'lambda:statistics_record(out,z))'),
('# Supplement 02 and reply 03. No statement', '# Supplements 02 and 04 and reply 03. No statement'),
('''        out.held=dict(paths=paths,bias=bias)
    paths=None
''', '''        out.held=dict(paths=paths,bias=bias)
    try:
        out.endpoint=endpoint34.seed(seed,n,ends,draws,z.fit if passed else None)
    except Exception as e:
        out.endpoint=endpoint34.not_run(seed,'unexpected_'+type(e).__name__,'call')
    if out.endpoint['status']!='complete':
        out.held=dict(out.held or {},ends=ends,fit=z.fit if passed else None)
    paths=ends=None
'''),
('''    keep(out,private,'F_profile',lambda:supplement_record(out,out.profile))
''', '''    keep(out,private,'F_profile',lambda:supplement_record(out,out.profile))
    keep(out,private,'F_endpoint',lambda:supplement_record(out,out.endpoint))
'''),
('"""Supplement 02 and reply 03, after combined(). Adds two documents;', '"""Supplements 02 and 04 and reply 03, after combined(). Adds three documents;'),
('''    for name,build in (('projection',projection),('profile',profile)):
''', '''    def endpoint():
        return endpoint34.together({s:parts[s].endpoint for s in three.SEEDS},passers)
    for name,build in (('projection',projection),('profile',profile),('endpoint',endpoint)):
''')]
SINK = [
('Supersedes mtr_sink31.py,', 'Supersedes mtr_sink32.py, mtr_sink31.py,'),
('which follow the statistics and take result.projection and result.profile as staged_r4.beside() left them.\n',
 'and MTR_F_ENDPOINT_PRIVATE.json of supplement 04. They follow the statistics and take result.projection, .profile and\n'
 '.endpoint as staged_r6.beside() left them.\n'),
('statistics, projection, profile, exit record.', 'statistics, projection, profile, endpoint, exit record.'),
("profile='MTR_F_PROFILE_PRIVATE.json',\n             exit=", "profile='MTR_F_PROFILE_PRIVATE.json',\n             endpoint='MTR_F_ENDPOINT_PRIVATE.json', exit="),
('# The statistics tables, then supplement 02. Written', '# The statistics tables, then supplements 02 and 04. Written'),
("('projection', lambda: result.projection), ('profile', lambda: result.profile)):",
 "('projection', lambda: result.projection), ('profile', lambda: result.profile),\n                       ('endpoint', lambda: result.endpoint)):")]


def difference(old, new, out):
    a, b = old.read_text('utf-8').splitlines(True), (HERE / new).read_text('utf-8').splitlines(True)
    d = list(difflib.unified_diff(a, b, old.name, new, n=1))
    (HERE / out).write_text(''.join(d), 'utf-8', newline='\n')
    print(out, '+%d -%d' % (sum(l[0] == '+' for l in d) - 1, sum(l[0] == '-' for l in d) - 1))


def build(old, pin, new, edits):
    raw = (HERE / old).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == pin
    t = raw.decode('utf-8')
    for a, b in edits:
        assert t.count(a) == 1, (t.count(a), a[:90])
        t = t.replace(a, b)
    (HERE / new).write_text(t, 'utf-8', newline='\n')
    print(new, hashlib.sha256(t.encode('utf-8')).hexdigest())


if __name__ == '__main__':
    build('staged_r5.py', 'e6aab267f06f7752976b26bfd45b5b59bf0a7cec5d978da3581a7ae8eb971e10', 'staged_r6.py', STAGED)
    build('mtr_sink32.py', '4972d1257bd8f5007843506ef6e1bbc01265c57db98852ce854ab4868b16a421', 'mtr_sink34.py', SINK)
    difference(HERE / 'staged_r3.py', 'staged_r6.py', 'DIFF_staged_r6_from_r3.diff')
    difference(HERE / 'orig/staged.py', 'staged_r6.py', 'DIFF_staged_r6_from_original.diff')
    difference(HERE / 'mtr_sink31.py', 'mtr_sink34.py', 'DIFF_mtr_sink34_from_31.diff')
