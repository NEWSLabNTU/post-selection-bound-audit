from pathlib import Path
from hashlib import sha256
a=[["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],["cl_mainline_coord_resume_20261226\\takeover\\P12_FIRST_PAIR_29H.md","fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067"],["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_FIRST_PAIR_29H.txt","84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c"],["cl_mainline_coord_resume_20261226\\takeover\\P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_P06_APPOINTMENTS_29H.txt","73ffed96d256d03e637eca93e0843f8da4b71ec3fd56de67e3f7a14508200f57"]]
for i in [2,4,0,1,3]:
    p,h=a[i]
    d=Path(p).read_bytes()
    print(p,'expected',h,'observed',sha256(d).hexdigest())
    assert sha256(d).hexdigest()==h
    if i in [2,4]:
        lines=d.decode('utf-8-sig').splitlines()
        print('expected RESULT: PASS observed',lines[-1],'expected',a[i-1][1],'observed',lines[1])
        assert lines[-1]=='RESULT: PASS' and a[i-1][1] in lines[1]
print('PASS')