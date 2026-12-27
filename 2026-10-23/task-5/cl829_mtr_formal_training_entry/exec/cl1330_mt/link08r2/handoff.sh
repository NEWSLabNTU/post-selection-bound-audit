set -euC
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
date -Is
for f in MT139-CL1311-07-a01.CL1330_08 MT139-CL1311-07-a01.CL1323 MT139-CL1311-07-a01.CL1324/reserved/issue08.once MT139-CL1311-07-a01.CL1324/clearance.json MT139-CL1311-07-a01/COMMON_STOP MT139-CL1311-08-a01 /var/tmp/MT139-CL1311-08-a01 /mnt/wd/thsxw/MT139-CL1311-08-a01;do
if test -e "$f" || test -L "$f";then exit 39;fi
done
test "$(cat MT_CL1330_07B/EXIT)" = 0
test "$(sha256sum MT139-CL1311-07-a01.CL1330_07B/SUPPLEMENT|cut -c1-64)" = 654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46
test "$(sha256sum MT139-CL1311-07-a01.CL1324/reserved/transfer|cut -c1-64)" = d19ad556e7186c3d92715e74207e3aeffec5bdf3694fcb85a1e342e0040a425d
mkdir -m700 MT139-CL1311-07-a01.CL1330_08
cd MT139-CL1311-07-a01.CL1330_08
mkdir -m700 auto139 reviews source overlay
tar --keep-old-files -xf -
sha256sum --quiet -c - <<'PINS'
617e58930733a09b82123f7d9077e8e8790fe1346eb81eb80529d795c4d27004  auto139/DELTA.tsv
03d40e598058a6319b1d5674664d0a98d170550be28b931526bf3d3385b5b2b0  auto139/builder.py
946bd42da47170293f44b744533b61e728b01fa47a3f5fccc8096b218dfd7fdc  auto139/custody.py
6e558c3d33071808c1757611bcf034e962f4b017a119787168da922b1143aac8  auto139/entry.py
9c7d38b067c8aab81b446aec2cd8b972e3550ae9202c372342464fe4a18ae923  auto139/gate_pc.py
0b560dabe5fd2817ab513a782262c293d1fa6f7402a055cc496e3ceecad154a0  auto139/handoff.py
66c0a1b173b25fa379bc54579dd393aa59d6b9e3eb2bac4a574139e0313940cf  auto139/parent.py
567106f161d85cf4210ada9ec2314d9c8da2a0b7c31c6ee6af460893859f903e  auto139/terminal07.py
8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0  source/CHAIN.sha256
b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965  source/PACKAGE.sha256
471afd7df45536dbf3033fa76ce23c7572654ec3bc96ab5f243048b9ad54afa1  source/index.py
36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9  source/release.py
aba579e4785d636af4fd66bd4d9547916ef2fe80fa6c3846a0cd50a9e25e1af4  source/AFTER06.tsv
9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600  source/BINDINGS.tsv
56196e83b018293be4a9e4fe8db412ed36bd4e577de4642bfaabeedb9d6cd580  source/CLAIMS_REQUEST_139_CL1311.txt
102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae  source/OWNER_139_CL1311.txt
31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994  source/REQUEST_139_CL1311.md
4007c7e53156dad724972d1f24ef8b95a730ec8927397aadedc85fa197e9ba39  source/caller.py
9ed7e52ce4b2120505617156481933d0dc01bd54ddb90d4e8f52e01413a8c0ce  source/collect.py
edc08b1bd9e5b8dc8da6ff1ad137e7c281c33569251cbf3033f99ca72439d533  source/construct.py
756da731da80f99d1e48e3ae1d21129e7f9fc70e8dffda58b23ba3901f747390  source/control.py
a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca  source/downstream.py
a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034  source/env.sha256
120539a14db387ea96319dbef649fd975af1565b13d9a1d5cbd0d70f7bf8c44f  source/evidence.py
01216f80d8cbfeadaff8872753f00104286107c9ef1f6b5709cc69b46cf07424  source/launch.sh
c923345a3c6ab211bca4dba33e05765594bb2e862333f6ae78d6a018f732f173  source/metrics.py
ca2f9dabad30ae15b24dbcf6fe9e8a77ae77ad8f058cde0fd952d0afc144e847  source/pair139.py
fea32006bf0e96873a9c4aa3c9f712a0d0a30a1af69923a9f9048a3360bd6412  source/placement.py
cb054d0c81ce6079d8ce23f7d4614d6adbcd58610162c66a7420b7e44fb4856c  source/receipt.py
fb0f90c3edb74d59e8bc5d5ec324346d4dcc4d4dd093b8b3cd6700f28508aeb1  source/reconcile.py
63511c25f031363ba6bb3619e8465b4b9a2688982680198697808e316c052afd  source/site139.py
ed1fe15f3ff5996236dbba3168868d8af6a421fa022ab08e162c570e34011447  source/worker.py
6900300c83b7de8110129248bd283a78d49fc1a71ac1aa58b4c98522cfa8ff65  overlay/PACKAGE.sha256
04c599bfb9a7bc127db70ded24b4cfe9fda1dbea267135234ba15389392c6cfd  overlay/aggregate30.py
ace899d2e4947b40e43f5b0b58282139b7729337ed324d6cc59a9246b7b05115  overlay/control.py
893cebef79735e4ac42b1b523a80800e4f83040c0ae02323acdf7b1501db25a9  overlay/pair139.py
629362496f1d12721700621e9f82058ef26429269439d656436147a5c85347f2  overlay/site139.py
567106f161d85cf4210ada9ec2314d9c8da2a0b7c31c6ee6af460893859f903e  overlay/terminal07.py
c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d  source/release07.json
522fab41d42be08682ad34ae3e8fa2a29f406ff954930b63b24995ffd7d8a407  reviews/CHAIN_139_CL1311_r2_review2.md
4abe61de2eac9ff45a018b0258b694f148ac3160babddff3827d0a5651ed39df  reviews/CLAIMS_CHAIN_139_CL1311_r2_review2.txt
cb2957497fba907c6aa303531f0158e5be1b8ea11dbd3800874eec13e497253e  reviews/DECISION_139_CL1311_r2.json
3a7874fc7ea6e6b65a214e9856a1c0ea19b386c5f4bbcc5b266d69bde9f87aec  review08
8506c4522527ff1942bef13a222c7110444fa53cf6b5ff72d9917b1e4659a303  transfer.json
PINS
sha256sum auto139/DELTA.tsv overlay/PACKAGE.sha256 transfer.json
tmux new-session -d -s MT_CL1330_08_parent -c "$PWD" /bin/bash --noprofile --norc -c 'set -uC
umask 077
exec >parent.receipt 2>parent.errors
trap '"'"'rc=$?; echo "$rc" >parent.exit'"'"' EXIT
date -Is
/usr/bin/python3 -IB auto139/entry.py 617e58930733a09b82123f7d9077e8e8790fe1346eb81eb80529d795c4d27004 handoff 8506c4522527ff1942bef13a222c7110444fa53cf6b5ff72d9917b1e4659a303
exit $?'
echo HANDOFF_PARENT_ONLY
