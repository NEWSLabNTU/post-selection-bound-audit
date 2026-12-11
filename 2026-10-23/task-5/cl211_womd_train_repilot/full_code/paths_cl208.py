import os,pathlib
ROOT=pathlib.Path('/mnt/evo/thsxw/womd_train')
SHARD=os.environ.get('CL208_SHARD','00008')
RUN=os.environ['CL211_RUN']
assert RUN=='full'
PILOT=ROOT/'cl211_logs/dependency_evidence'
LOGROOT=ROOT/'cl211_logs'
P=LOGROOT/'shards'/SHARD
CACHE=ROOT/'cache_v2'/('training-'+SHARD)
CONVERTED=ROOT/'converted_v2'/SHARD
ALLOWED=[str(ROOT/'cache_v2'),str(ROOT/'converted_v2'),str(LOGROOT)]
