"""Reads the real launch record (ssh_log #10564) through receive5.launched and prints the lane -> process map."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import receive5 as rv
print('launch pids', rv.launched(rv.LOG))
