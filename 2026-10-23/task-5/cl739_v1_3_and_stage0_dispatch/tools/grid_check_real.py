"""CL739 own check (supplement 05): run run_planted.grid_check on a feature directory; print the result. Label-free."""
import sys
sys.path.insert(0, sys.argv[1])
from cl162 import run_planted as RPL
try:
    print('grid_check windows_checked=%d result=PASS' % RPL.grid_check(sys.argv[2]))
except RPL.Refused as e:
    print('grid_check result=REFUSED %s' % e)
