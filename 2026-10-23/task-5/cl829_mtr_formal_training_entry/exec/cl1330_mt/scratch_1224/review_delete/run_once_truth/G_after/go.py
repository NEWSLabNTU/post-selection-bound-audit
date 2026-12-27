import sys
sys.argv = ['driver.py', sys.argv[1]]
sys.path.insert(0, 'D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\scratch_1224\\review_delete\\run_once_truth')
import driver, os
m, k, n = driver.m, driver.m.kind, [0]
p = m.long(m.BASE + r'\\tmp_of_the_session.txt')
def rest(r=m.rest):
    n[0] += 1
    if n[0] == 2: open(p, 'w').close()
    return r()
def kind(q):
    if q == p: os.unlink(p)
    return k(q)
m.rest, m.kind = rest, kind
sys.exit(m.main(['delete', 'ca1182a82a8ba5e86e185aaa8b65186bbea3876d9ba25a0aff5ab71d367194a3', 'D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\scratch_1224\\review_delete\\run_once_truth\\G_after\\words.txt']))
