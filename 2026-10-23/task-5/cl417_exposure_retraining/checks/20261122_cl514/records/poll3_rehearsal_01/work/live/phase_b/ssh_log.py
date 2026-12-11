import os, sys
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "calls")
n = len(os.listdir(d)) + 1
open(os.path.join(d, "%d" % n), "x").close()
low = 4 <= n <= 16
print("0, 13714 MiB, 53 %")
print("time=t%d\njob=alive\nentry=alive\nterminal=absent\nsteps=1\nsteps_stale=no\nstep_log_age_s=-1\nwatchers=0\nmy_deployed=no" % n)
print("evo_low=yes\nevo_free=49000000000" if low else "evo_low=no\nevo_free=143000000000")
print("probe_end")
print("\n[ssh_log] #%d host=10.4.42.241 rc=0" % n)
