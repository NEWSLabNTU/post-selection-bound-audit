"""Before the first run: the before/after listing of the earlier attempt is kept in a shell variable, not in a file outside this task's folders."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
for old, new in (("before > /dev/shm/mtr08a2_before.$$\n", 'WAS=$(before)\necho "$WAS"\n'),
                 ("before | diff /dev/shm/mtr08a2_before.$$ - && echo OLD_ATTEMPT_UNCHANGED\n", 'if [ "$WAS" = "$(before)" ]; then echo OLD_ATTEMPT_UNCHANGED; else echo OLD_ATTEMPT_DIFFERS; exit 6; fi\n'),
                 ("ls -la --time-style=+%%m-%%dT%%H:%%M:%%S $OLD $OLD/checkpoints $R/control/cl829-mtr-nuplan-s20261008 $A > /dev/null\n", "")):
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('fixed')
