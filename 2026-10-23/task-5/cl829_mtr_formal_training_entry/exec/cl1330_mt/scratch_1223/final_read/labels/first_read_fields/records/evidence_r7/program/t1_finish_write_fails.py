"""An analysis failed and its failed document is stored. finish() computes it again, complete, but finish()'s own two writes fail.
What does unfinished() say, what is held, and what does the joint step get?"""
from common7 import *
which = sys.argv[1]
fault, arm = dict(proj=('paths_compute', 'F_projection'), ends=('ends_call', 'F_endpoint'), cert=('cert_call', 'C_profile'), prof=('bias_call', 'F_profile'))[which]
patch(fault)
z, box, _ = run('t1_' + which)
reset()
later = Box(HERE / 'runs' / ('t1_%s_later' % which), (arm + '_2', arm + '_3'))
left = staged.finish(z, later, d.draws)
files = Files(box, later)
print('  finish() on a fresh folder whose two writes fail returns', left, '| held', z.held is not None, '| state in memory', state(z))
print('  sealed names of', arm, [k for k in z.receipts if k.startswith(arm)], '| unrecorded', z.unrecorded)
print('  what the sealed bytes say is open:', truly_open(z, files))
try:
    staged.finish(z, Box(HERE / 'runs' / ('t1_%s_third' % which)), d.draws)
    print('  a further finish() is taken')
except Exception as e:
    print('  a further finish() raises', type(e).__name__, e)
x = staged.restore(json.loads(json.dumps(staged.handed(z))), files.read, d.index)
print('  restored for the joint step:', state(x))
