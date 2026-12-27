"""One shell script out of the two parts: the look and the host's settings. nvidia-smi first, my own cores, the seed's interpreter as the seeds are started."""
import json
from pathlib import Path
here = Path(__file__).resolve().parent
d = json.loads((here.parents[1] / 'RELEASE_CANDIDATE_MTR_WOMD_20261224.json').read_bytes())
look = (here / 'q02_look.py').read_text('utf-8')
assert "\nEND_OF_LOOK" not in look
s = '''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
date '+%%F %%T'
cd /
timeout 100 %s -B -s - %s %s %s %s <<'END_OF_LOOK'
%s
END_OF_LOOK
echo "look rc $?"
%s
date '+%%F %%T'
''' % (d['interpreter']['path'], d['labels']['bindings']['path'], d['labels']['bindings']['sha256'], d['labels']['converted_root'], d['code_root'], look.rstrip('\n'), (here / 'q02_host.sh').read_text('utf-8').rstrip('\n'))
with open(here / 'q02_labels_stat_host241.sh', 'x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print(len(s), 'bytes'); print('\n'.join(s.splitlines()[:5]))
