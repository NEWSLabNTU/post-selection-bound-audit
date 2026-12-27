"""go_after.py <world>: driver, but one temporary file in BASE is there when the state AFTER the removal lists the folder and gone when it is looked at."""
import os, sys
w = sys.argv[1]
import driver
m = driver.m; k, r0, n = m.kind, m.rest, [0]
p = m.long(m.BASE + '\\tmp_of_the_session.txt')
def rest():
    n[0] += 1
    if n[0] == 2: open(p, 'w').close()
    return r0()
def kind(q):
    if q == p and n[0] == 2: os.unlink(p)
    return k(q)
m.rest, m.kind = rest, kind
sys.exit(m.main(sys.argv[2:]))
