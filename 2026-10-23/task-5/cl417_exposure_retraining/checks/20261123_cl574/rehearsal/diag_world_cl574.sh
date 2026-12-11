#!/usr/bin/env bash
# CL574 diagnostic (note 02 r2 B.2) for the failed rehearsal_01 of the query: prints raw values only, judges nothing.
# Runs in WSL inside a throw-away user, mount and PID namespace; writes only that namespace's tmpfs; signals nothing (its sleeps end
# with the namespace).  Asks: which remount makes a tmpfs read-only here; whether ns_last_pid places a child; whether a process of the
# outer namespace root can be read (environ, ownership, pgrep) from a nested uid-1000 namespace; whether the venv stand-in imports its torch.
# usage: bash diag_world_cl574.sh
unshare -Urm --pid --fork --mount-proc sh -c '
mount -t tmpfs -o size=200g tmpfs /home; echo "mount_home_rc=$?"
mount -t tmpfs tmpfs /mnt; echo "mount_mnt_rc=$?"
grep -E " /home | /mnt " /proc/self/mounts
mount -o remount,ro /home; echo "remount_ro_rc=$?"
mount -o remount,bind,ro /home; echo "remount_bind_ro_rc=$?"
grep -E " /home " /proc/self/mounts
touch /home/x 2>&1; echo "touch_after_rc=$?"
echo 3011939 > /proc/sys/kernel/ns_last_pid; echo "ns_last_pid_write_rc=$?"
env -i FOO=bar CL574_DIAG_SECRET=s3 PATH=/usr/bin:/bin sleep 30 & p=$!
echo "child_pid=$p"
sleep 0.3
echo "children_file=$(cat /proc/$$/task/$$/children)"
mkdir -p /mnt/v/bin /mnt/v/lib/python3.10/site-packages/torch
printf "home = /usr/bin\ninclude-system-site-packages = false\nversion = 3.10.12\n" > /mnt/v/pyvenv.cfg
ln -s /usr/bin/python3 /mnt/v/bin/python
printf "__version__ = \"2.11.0+cu128\"\nimport types as _t\nbackends = _t.SimpleNamespace(cpu=_t.SimpleNamespace(get_cpu_capability=lambda: \"AVX2\"))\n" > /mnt/v/lib/python3.10/site-packages/torch/__init__.py
printf "import os, sys, torch\nprint(torch.__version__, torch.backends.cpu.get_cpu_capability(), sys.prefix, os.path.realpath(sys.executable))\n" | env -u ATEN_CPU_CAPABILITY CUDA_VISIBLE_DEVICES= /mnt/v/bin/python -B -I -; echo "venv_probe_rc=$?"
mount -o remount,bind,ro /mnt; echo "remount_bind_ro_mnt_rc=$?"
unshare --user --map-user=1000 --map-group=1000 /bin/bash -c "
  echo id=\$(id -un):\$(id -u)
  echo stat_uid=\$(stat -c %u /proc/$p)
  if [ -O /proc/$p ]; then echo owned=yes; else echo owned=no; fi
  echo environ=\$(tr \"\\0\" \" \" < /proc/$p/environ); echo environ_rc=\$?
  echo pgrep_sleep=\$(pgrep -u \$(id -un) -f \"sleep 30\")
  echo nice=\$(nice)
  echo ionice=\$(ionice -p $p)
  echo cgroup=\$(cat /proc/$p/cgroup)
  echo limits_lines=\$(wc -l < /proc/$p/limits)
"
echo "inner_rc=$?"
'
echo "outer_rc=$?"
