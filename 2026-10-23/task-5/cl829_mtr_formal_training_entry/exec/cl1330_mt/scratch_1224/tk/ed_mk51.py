from pathlib import Path
p = Path('../../first_read_two_kept/records/make_tests51.py'); t = p.read_text('utf-8')
a = "    (\"['F_gain: S acted in no window, so no value is compared with W1']\", \"['F_gain: no value could be compared with W1']\"),\n"
b = a + '''    ("""    Y = np.stack([s0, poor, s0, poor, good, poor, good, good])
""", """    for best, winners in ((good, [1., 2.]), (s0, [-1., 1.])):                                  # with s0 in the place of the good ones a gain of exactly 0 is the largest: nobody wins
        one_menu(t, s0, kind, np.stack([s0, poor, s0, poor, best, poor, best, best]), winners)


def one_menu(t, s0, kind, Y, winners):
"""),
    ("sorted(set(want))), (want, [[-1.] * 20] * 2, [20., 0., 0.], [1., 2.]))", "sorted(set(want))), (want, [[-1.] * 20] * 2, [20., 0., 0.], winners))"),
    ("check('of equal winners the first',", "check('of equal winners the first, and none where the largest gain is 0',"),
'''
assert t.count(a) == 1
p.write_text(t.replace(a, b), 'utf-8', newline='\n')
