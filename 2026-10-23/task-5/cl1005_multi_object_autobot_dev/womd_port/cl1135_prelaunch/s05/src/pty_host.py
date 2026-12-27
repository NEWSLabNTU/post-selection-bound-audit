"""Rehearsal only: a terminal that is read for READ seconds, then not read for HOLD seconds (it blocks), then closed (it is lost).
Takes the place of tmux new-session.  usage: pty_host.py READ HOLD LOG COMMAND.  Sends no signal itself; the kernel hangs the terminal up."""
import datetime
import os
import pty
import select
import sys
import time

read_s, hold_s, log, cmd = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
os.makedirs(os.path.dirname(log), exist_ok=True)


def say(x):
    with open(log, 'a') as f:
        f.write('%s %s\n' % (datetime.datetime.now().astimezone().isoformat(timespec='seconds'), x))


pid, fd = pty.fork()
if pid == 0:
    os.execv('/bin/sh', ['sh', '-c', cmd])
say('terminal opened')
t0, n = time.time(), 0
while time.time() - t0 < read_s:
    if select.select([fd], [], [], 0.5)[0]:
        n += len(os.read(fd, 65536))
say('terminal no longer read, bytes read so far %d' % n)
time.sleep(hold_s)
os.close(fd)
say('terminal closed')
os.waitpid(pid, 0)
say('session ended')
