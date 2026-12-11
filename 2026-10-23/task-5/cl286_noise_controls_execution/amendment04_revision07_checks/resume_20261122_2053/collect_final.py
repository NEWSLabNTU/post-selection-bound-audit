from ops import *
stage('stage_collect_source',P/'collect_completed.py')
stage('stage_collect_wrapper',C/'remote_collect.py')
raw=remote_python('completed_collection','remote_collect.py',timeout=120)
result=json.loads(raw);save(R/'COMPLETED_COLLECTION.json',result)
print(json.dumps(dict(runs=len(result['runs']),passed=[r['passed'] for r in result['runs']],terminal=[r['terminal'] for r in result['runs']],live=[r['live'] for r in result['runs']])))
