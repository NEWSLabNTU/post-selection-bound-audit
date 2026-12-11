"""CL308 card choice (dispatch ruling 2): an idle card (no compute apps, >= 8192 MiB free) first, else the card with
the most free memory >= 8192 MiB, else NONE.  Prints the UUID."""
import subprocess

q = subprocess.check_output(['nvidia-smi', '--query-gpu=uuid,memory.free', '--format=csv,noheader,nounits'], text=True)
apps = subprocess.check_output(['nvidia-smi', '--query-compute-apps=gpu_uuid', '--format=csv,noheader'], text=True)
busy = {line.strip() for line in apps.splitlines() if line.strip()}
cards = [(u.strip(), int(f)) for u, f in (line.split(',') for line in q.splitlines())]
idle = [c for c in cards if c[0] not in busy and c[1] >= 8192]
print(max(idle or [c for c in cards if c[1] >= 8192] or [('NONE', 0)], key=lambda c: c[1])[0])
