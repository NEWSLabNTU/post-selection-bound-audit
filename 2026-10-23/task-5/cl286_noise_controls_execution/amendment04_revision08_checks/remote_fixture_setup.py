"""Extract only a new fixture tree; bind dependency aliases to real production code."""
from pathlib import Path,PurePosixPath
import hashlib,json,os,sys,tarfile
ROOT=Path(__file__).resolve().parent
reference=json.loads((ROOT/'fixture_bundle_reference.json').read_bytes())
archive=ROOT/'fixture_bundle.tar'
assert hashlib.sha256(archive.read_bytes()).hexdigest()==reference['sha256']
with tarfile.open(archive) as bundle:
    members=bundle.getmembers()
    assert len(members)==len(reference['members'])
    bodies={}
    for item in members:
        name=PurePosixPath(item.name)
        assert item.isfile() and not name.is_absolute() and '..' not in name.parts
        assert item.name in reference['members'] and item.name not in bodies
        target=ROOT.joinpath(*name.parts)
        assert not target.exists(),str(target)
        body=bundle.extractfile(item).read()
        assert hashlib.sha256(body).hexdigest()==reference['members'][item.name]
        bodies[target]=body
    for target,body in bodies.items():
        target.parent.mkdir(parents=True,exist_ok=True)
        with target.open('xb') as stream:stream.write(body)
cfg=json.loads((ROOT/'production_config.json').read_bytes())
aliases={
    'cl131_post_seed2_tools/tools':cfg['paths']['cl131_root'],
    'cl152_seed2_oracle_descriptives/cl152_desc.py':cfg['paths']['desc'],
    'cl167_seed3_scoring_and_descriptives/cl167_wrap.py':cfg['paths']['desc_wrap'],
    'cl162_policy_pipeline_code/code/inputs/stat_inference.py':cfg['paths']['stat'],
    'cl100_f3_scorer':cfg['paths']['scorer'],
    'code_before/stageB/code/cl286_forward.py':cfg['paths']['forward'],
    'code_after/stageB/code/cl286_forward.py':cfg['paths']['forward']
}
for name,destination in aliases.items():
    target=ROOT/name
    assert not target.exists() and not target.is_symlink()
    assert Path(destination).exists()
    target.parent.mkdir(parents=True,exist_ok=True)
    target.symlink_to(destination,target_is_directory=Path(destination).is_dir())
for name in ('before_old','before_distinct','after_old','after_distinct'):
    (ROOT/'cases'/name).mkdir(parents=True,exist_ok=False)
print(json.dumps(dict(new_files=len(bodies),read_only_dependency_aliases=aliases,cases=4,truth_access=False)))
