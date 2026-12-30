"""Offline role-by-role connection to release_q4.build. No site, writes or new authority.
The caller must authenticate the issuer, role, approved required modules and projection pin.
Host observations can only be compared after the release has been verified separately.
"""
from email.parser import BytesHeaderParser
from io import BytesIO
from pathlib import PurePosixPath
import re
import zipfile


def require(ok,where):
    if not ok:
        raise ValueError(where)


def independent(origin, role, original, raw, external_pin, prior, *, source):
    """source is externally assigned. A single approved document can serve both roles.
    A trusted original wheel uses its reviewed document hash and the exact selected members.
    """
    require(role in ('python','h5py') and source in (
        'TRUSTED_RELEASE_RECORD','APPROVED_SAME_BUILD_LOCK','ORIGINAL_WHEEL'),'source')
    value=origin.build(role,raw,external_pin,original,prior)
    # Reject a direct substitution of any of the administrative observation envelopes.
    require(origin.sha(original) not in (
        '283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1',
        '2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374')
        and b'P06_ID_Q7_OBSERVATION' not in original,'observed source')
    checked=None
    if source=='ORIGINAL_WHEEL':
        require(role=='h5py','wheel role')
        version=value['version']
        require(re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',version),'wheel version')
        info='h5py-'+version+'.dist-info/'
        root=PurePosixPath(value['entry']['path']).parents[1]
        checked={}
        with zipfile.ZipFile(BytesIO(original)) as archive:
            def member(name):
                data=archive.read(name)
                checked[name]=[origin.sha(data),len(data)]
                return data
            meta=BytesHeaderParser().parsebytes(member(info+'METADATA'))
            require(meta.get_all('Name',[])==['h5py'] and meta.get_all('Version',[])==[version],
                    'wheel metadata')
            member(info+'WHEEL')
            for row in [value['entry'],*value['native'].values()]:
                relative=PurePosixPath(row['path']).relative_to(root).as_posix()
                require('..' not in relative.split('/') and relative.startswith('h5py/'),'member')
                require(origin.sha(member(relative))==row['sha256'],'wheel bytes')
    return dict(role=role,value=value,source=source,checked=checked,
                documents={role:original},proof={role:raw,role+'_pin':external_pin},
                authorization=False)


def compare(origin, reader, prior, verified, observation):
    """An optional side comparison. Never populate a projection from a measured field."""
    k=verified['role']
    proof=verified['proof']
    own=independent(origin,k,verified['documents'][k],proof[k],proof[k+'_pin'],prior,
                    source=verified['source'])
    require(verified==own,'review changed')
    x=reader.frame(observation)
    v=own['value']
    if k=='python':
        require(x['reported']==v['version'] and x['python']==v['file']['path']
                and x['exe_sha256']==v['file']['sha256'],'patch')
    else:
        h=x['h5py']
        require(h['directory']=='h5py-'+v['version']+'.dist-info/','distribution')
        rows=h['declared']
        root=PurePosixPath(v['entry']['path']).parents[1]
        for item in [v['entry'],*v['native'].values()]:
            key=PurePosixPath(item['path']).relative_to(root).as_posix()
            require(key in rows and rows[key][0]==item['sha256'],'declared member')
        if own['checked'] is not None:
            require(all(rows.get(n)==row for n,row in own['checked'].items()),'archive rows')
    return dict(role=k,observation=origin.sha(observation),review=proof[k+'_pin'],
                match=True,loaded=False,authorization=False)
