"""Stand-in of serial_20261006_20261007/formal_supervisor.launch.json for a given pid, in seed_control.py's format.
Usage: python3 -B write_launch_json.py <pid> <out>"""
import datetime
import json
import sys
from pathlib import Path

pid = int(sys.argv[1])
st = Path(f'/proc/{pid}/stat').read_text()
ticks = st[st.rindex(')') + 2:].split()[19]
Path(sys.argv[2]).write_text(json.dumps(dict(pid=pid, start_ticks=ticks,
                                             boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),
                                             argv=['stand-in', 'seed_control.py', 'supervise', 'formal', '3'],
                                             time=datetime.datetime.now().astimezone().isoformat())))
