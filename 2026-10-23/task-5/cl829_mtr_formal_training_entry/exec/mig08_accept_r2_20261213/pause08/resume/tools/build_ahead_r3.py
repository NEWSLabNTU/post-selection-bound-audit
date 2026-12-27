"""Write remote/start_ahead08_r3.sh from the released remote/start_ahead08.sh; only the shell lines around the program change (the program's bytes do not).
Why: the released script asks for the process in a way the SSH wrapper refuses, and it names attempt a0001.  usage: python -B build_ahead_r3.py OUT.sh"""
import hashlib
import sys
from pathlib import Path

src = (Path(__file__).resolve().parents[3] / 'remote/start_ahead08.sh').read_text(encoding='utf-8')


def once(old, new):
    global src
    assert src.count(old) == 1, (src.count(old), old)
    src = src.replace(old, new)


once("# Trial: read ONE file ahead of the seed-08 training.  ONLY after the owner's or the coordinator's yes.  supersedes remote/start_warm08.sh (never run).\n",
     "# Trial: read ONE file ahead of the resumed seed-08 training (attempt a0002).  ONLY when the conditions of CL1102 hold in epoch 2 and it is released.\n"
     "# supersedes remote/start_ahead08.sh (never sent: one word the SSH wrapper refuses; it named attempt a0001).  The program below is unchanged.\n")
once("kill -0 2694963\n", "J=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0002\n"
     "T=$(ls /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0002/runs/*/timing_rank0.jsonl)\ntest ! -e $J/terminal.json\n"
     "N=$(/usr/bin/python3 -I -S -c 'import json,sys; print(json.load(open(sys.argv[1]))[\"pid\"])' $J/training.json)\n"
     "tr '\\0' ' ' < /proc/$N/cmdline | grep -c 'RESUME_A0002.json'\n")
once("--log $D/ahead_01 --max-files 1 >", "--log $D/ahead_01 --max-files 1 --pid $N --timing $T >")
Path(sys.argv[1]).write_bytes(src.encode())
print(hashlib.sha256(src.encode()).hexdigest(), sys.argv[1])
