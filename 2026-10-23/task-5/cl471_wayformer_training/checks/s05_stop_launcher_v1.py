"""CL471 supplement 05 rehearsal: the real entry_launcher.build (cwd = the entry directory), with the child script replaced by the stop child."""
import os
import sys

sys.path.insert(0, os.getcwd())
import entry_launcher

try:
    child, env, _ = entry_launcher.build(sys.argv[1:], os.environ, os.getcwd())
except entry_launcher.LaunchRefused as exc:
    print('LAUNCH_REFUSED %s' % exc, flush=True)
    sys.exit(entry_launcher.EXIT_LAUNCH)
child[2] = os.path.join(os.path.dirname(os.path.abspath(__file__)), 's05_stop_child_v1.py')
sys.stdout.flush()
os.execve(child[0], child, env)
