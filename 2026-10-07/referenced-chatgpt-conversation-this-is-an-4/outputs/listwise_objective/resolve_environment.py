"""Resolve pinned runtime from PyPI JSON without downloading large wheels for metadata."""
from pathlib import Path
import json,urllib.request,sys
from pip._vendor.packaging.requirements import Requirement
from pip._vendor.packaging.version import Version,InvalidVersion
from pip._vendor.packaging.tags import sys_tags
from pip._vendor.packaging.utils import parse_wheel_filename,canonicalize_name
root=Path(__file__).absolute().parent;tags=set(sys_tags());python='.'.join(map(str,sys.version_info[:3]));constraints={};chosen={};queue=['torch==2.7.1','numpy==2.0.2','scipy==1.15.3'];cache={}
defaults={'filelock':'3.18.0','typing-extensions':'4.13.2','sympy':'1.14.0','networkx':'3.4.2','jinja2':'3.1.6','fsspec':'2025.3.2','mpmath':'1.3.0','markupsafe':'3.0.2','setuptools':'80.9.0'}
def fetch(name,version=None):
    key=(name,version)
    if key not in cache:
        url='https://pypi.org/pypi/'+name+('/'+version if version else '')+'/json'
        with urllib.request.urlopen(url,timeout=60) as r:cache[key]=json.load(r)
    return cache[key]
def candidates(files):
    from pip._vendor.packaging.specifiers import SpecifierSet
    out=[]
    for f in files:
        if f['packagetype']!='bdist_wheel' or f.get('yanked'):continue
        if f.get('requires_python') and not SpecifierSet(f['requires_python']).contains(python):continue
        try:
            if parse_wheel_filename(f['filename'])[3]&tags:out.append(f)
        except Exception:pass
    return out
while queue:
    req=Requirement(queue.pop(0))
    if req.marker and not req.marker.evaluate({'extra':''}):continue
    name=canonicalize_name(req.name);constraints.setdefault(name,[]).append(req.specifier)
    if name in chosen:
        assert all(s.contains(chosen[name]['version']) for s in constraints[name]),'Dependency conflict';continue
    pinned=[s.version for specs in constraints[name] for s in specs if s.operator=='==' and '*' not in s.version]
    if not pinned and name in defaults:pinned=[defaults[name]]
    if pinned:
        metadata=fetch(name,pinned[0]);metadata=dict(metadata,releases={pinned[0]:metadata['urls']});versions=[Version(pinned[0])]
    else:
        metadata=fetch(name);versions=[]
        for text in metadata['releases']:
            try:v=Version(text)
            except InvalidVersion:continue
            if not v.is_prerelease:versions.append(v)
        versions.sort(reverse=True)
    for v in versions:
        version=str(v)
        if not all(s.contains(version) for s in constraints[name]):continue
        wheels=candidates(metadata['releases'][version])
        if not wheels:continue
        # Prefer platform-specific wheel over pure only where both exist.
        file=sorted(wheels,key=lambda f:f['filename'])[0];detail=fetch(name,version);chosen[name]=dict(version=version,metadata=detail['info'],file=file)
        queue+=detail['info'].get('requires_dist') or [];print('RESOLVED',name,version,flush=True);break
    else:raise RuntimeError('No compatible wheel: '+str(req))
report=dict(install=[dict(metadata={'name':n,'version':v['version']},download_info=dict(url=v['file']['url'],archive_info=dict(hashes={'sha256':v['file']['digests']['sha256']}))) for n,v in chosen.items()])
(root/'download_plan.json').write_text(json.dumps(report,indent=2));print('METADATA_RESOLUTION_COMPLETE',len(chosen),flush=True)
