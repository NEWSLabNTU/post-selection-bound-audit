"""Actual CLI route, with only the fixture Roles and Linux test bootstrap substituted."""
import test_support
import os
from pathlib import Path
import sys

freeze=Path(sys.argv[sys.argv.index('--freeze')+1])
sys.path.insert(0,str(freeze.parent/'amendment03'))
import cl286_truth as T
import cl286_preflight as P
from fixture import MemoryRoles

truth=T.run_truth_stage
preflight=P.run_preflight
def fixture_truth(auth,run,journal):
    return truth(auth,run,journal,create_roles=MemoryRoles)
def fixture_preflight(auth,run_id):
    return preflight(auth,run_id,create_roles=MemoryRoles,
                     destination=freeze.parent/'preflight_runs'/run_id)
T.run_truth_stage=fixture_truth
P.run_preflight=fixture_preflight
if __name__=='__main__':
    raise SystemExit(T.main())
