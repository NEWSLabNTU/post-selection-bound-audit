import os,pathlib
ROOT=pathlib.Path('/mnt/evo/thsxw/womd_train')
SHARD=os.environ.get('CL208_SHARD','00008')
assert len(SHARD)==5 and SHARD.isdigit()
PILOT=ROOT/'pilot'
LOGROOT=ROOT/'cl208_logs'
P=LOGROOT/'shards'/SHARD
CACHE=ROOT/'cache_v1'/('training-'+SHARD)
CONVERTED=ROOT/'converted_v1'/SHARD
ALLOWED=[str(ROOT/'cache_v1'),str(ROOT/'converted_v1'),str(LOGROOT)]
