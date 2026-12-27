W=/home/thsxw/cl131/cl1005_multiobj/womd; S=$W/cl1135/s06; G=$W/cl1135/s03/sign
L=221b68d1b1ffe87a0d952096e7148a1981b60695e88a22bb4ce3d5b5e0789376
C=071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
R=$W/formal_release/RELEASE.json
[ "$(sha256sum $G/make_release_filled_85f3acd5.py | cut -c1-64)" = eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721 ] || { echo "STOP: digest"; exit 3; }
/usr/bin/python3 -I -S -B $G/make_release_filled_85f3acd5.py $G/SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md $L $C /home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json 6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588
rc=$?; echo "release rc=$rc"; [ $rc = 0 ] || exit 3
H=$(sha256sum $R | cut -c1-64); echo "RELEASE_SHA256 $H"; cat $R; cat $R.sha256
( . $W/v4/env.sh && cd $W/v4 && python -B $S/verify_release.py $W/v4 $R $H $C $W/formal/root $L ); echo "verify rc=$?"
ls $W | grep '^formal'
date -Iseconds
