from target import remote
from stage import stage
import sys
arm=sys.argv[1]
remote('observe_'+arm, 'cd '+stage+'/'+arm+' || exit 1\ndate -Is\nnvidia-smi -i 1 --query-gpu=memory.used,utilization.gpu --format=csv\ntail -c 1500 stdout.log\ntail -c 2000 stderr.log\nls -lh s1_minimal 2>/dev/null || true\n')
