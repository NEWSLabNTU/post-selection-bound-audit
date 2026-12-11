import os,pathlib
ROOT=pathlib.Path('/mnt/evo/thsxw/womd_train')
SHARD=os.environ.get('CL208_SHARD','00008')
RUN=os.environ['CL211_RUN']
assert RUN in ('repilot_a','repilot_b')
PILOT=ROOT/'pilot'
LOGROOT=ROOT/'cl211_logs'
P=LOGROOT/RUN
CACHE=ROOT/RUN/'cache'/('training-'+SHARD)
CONVERTED=ROOT/RUN/'converted'/SHARD
ALLOWED=[str(ROOT/RUN),str(LOGROOT)]
