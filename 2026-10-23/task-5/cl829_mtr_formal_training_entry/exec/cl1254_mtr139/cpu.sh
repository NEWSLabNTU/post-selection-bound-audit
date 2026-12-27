set -euCo pipefail
umask 077
date -Is
test ! -e /home/thsxw/cl1254_mtr139
sha256sum -c - <<'EOF'
59474588a312b6b6e73e5a42a59bf71e62b55416b6c9d5e4a6e1c630c2a9ecd4  /bin/bash
3d74bb246bbd5807f54a9ac7e593d7ea65515857f26dc1fc2219a27d35674b50  /usr/bin/nice
badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9  /usr/bin/python3
2254ae8a3629397425dda96789958e4ced86d6ad89760e75f6e34aa26067854c  /usr/bin/sha256sum
6684c9b0bd4af08461f9e476e0abee9c3f08daa5d55ed6fb7c663c000e09f83d  /usr/bin/tmux
7f56fc0bcfe9e80e8152f32262ec190c4db3b10bf2081c0db73e976285cab69e  /usr/lib/python3/dist-packages/apport_python_hook.py
c38b82e5f241e83edbbe9bcfdcb8747f11071b32fbc8b7c950e38260a0059edb  /usr/lib/python3/dist-packages/mpl_toolkits/__init__.py
71a8bfa29643ac74521dfcd5105795de1ce7dc54d2b82affe0d72f8e7b0da469  /usr/lib/python3/dist-packages/numpy/__config__.py
02e54b39a5825a5eb95c74639b22593a8af816212f9bb1fdcb78f17112a5d27f  /usr/lib/python3/dist-packages/numpy/__init__.py
2203e448adc7f5b82315e51f5ae5e18caae07ad425e73b545bead3ca31872b77  /usr/lib/python3/dist-packages/numpy/_distributor_init.py
5dc5b34f83986fbe323bb6365eb7637212a6d38d5793fb84c2d0a58cc9eff723  /usr/lib/python3/dist-packages/numpy/_globals.py
6b6998817f7767213dd715426af6b953053211619f0995033b84e756b06ad9d4  /usr/lib/python3/dist-packages/numpy/_pytesttester.py
fa09957f01000408667ad4a2aecffa4088c329dee7e9c67b0974da5562bf3363  /usr/lib/python3/dist-packages/numpy/_version.py
bc36833f0636a8110a8b1b087e3c0f8f229e5a2c9683490f25d81c4b1b9af11f  /usr/lib/python3/dist-packages/numpy/compat/__init__.py
f0c6bb4014707d258a78ad52849a4535cec20e113a7e4204ff0af5171ac6d40f  /usr/lib/python3/dist-packages/numpy/compat/_inspect.py
2fd850c3b429e0ae789137ec5787c10041b10d50ce38ed2cbb14c5b7299d4fc9  /usr/lib/python3/dist-packages/numpy/compat/py3k.py
afb5c63636de612010adf117219988a3492ecc58354a7479f237a640f37bec0a  /usr/lib/python3/dist-packages/numpy/core/__init__.py
3812686ba8bd3d8debcf0c91b784283587f31eecf89159978892a45a2c307161  /usr/lib/python3/dist-packages/numpy/core/_add_newdocs.py
a564bfe4f9d6064bb1823e9e99d2f6359928d4c3d6b88ce72538c99b9a5e9646  /usr/lib/python3/dist-packages/numpy/core/_add_newdocs_scalars.py
bdd4001de0bfdc8521a163fe919ab961d8d621957f0da84ec847c1cb355d4df7  /usr/lib/python3/dist-packages/numpy/core/_asarray.py
37f4bf8c02d94489da224844193364a8da0322176023086a784c84cfb34f6217  /usr/lib/python3/dist-packages/numpy/core/_dtype.py
56e8388bbc4a8739cadad7488e69f879b7250a5a5a089c1265496f128625d048  /usr/lib/python3/dist-packages/numpy/core/_dtype_ctypes.py
7bc91fc99b2394e20186287d897d1d859e91c2a0ce0998ede30e8adb0e6e5ea3  /usr/lib/python3/dist-packages/numpy/core/_exceptions.py
7b547feb57187a676896a893eec97ab0e32ea8dae3b1ac869ba79d308926dc95  /usr/lib/python3/dist-packages/numpy/core/_internal.py
712aabcb71b102590607b9439783ee376df0eb5d87b98ff6781b5f00d5ad5ab6  /usr/lib/python3/dist-packages/numpy/core/_methods.py
f4bd6f28616af21ca128ca787cf7dc21a92da5d5bb16d7a375be8874a3c26f90  /usr/lib/python3/dist-packages/numpy/core/_multiarray_tests.cpython-310-x86_64-linux-gnu.so
1f8966952e5cff48e07f98505371b92d7c478ed01926f1a1d01940084feb5daf  /usr/lib/python3/dist-packages/numpy/core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so
34618685a15d539786894023dc64c80683a05ace2bf5a4cd96c136afd3605fa4  /usr/lib/python3/dist-packages/numpy/core/_string_helpers.py
e9f43a5ab7f7070c3492fe7c9e1e48ab43576c6af8c6cb88cc46daeca07f9157  /usr/lib/python3/dist-packages/numpy/core/_type_aliases.py
960c8237523feab743a580b40e5d0b7c91858a316f32cefb08b7200fce8c60b2  /usr/lib/python3/dist-packages/numpy/core/_ufunc_config.py
2092ccceb21a697e93e5f91fd837860473f06b227a2ddadb648e1bd111106fa8  /usr/lib/python3/dist-packages/numpy/core/arrayprint.py
a6c001ffa5b0b774ebbacdb1b56df476893475f2c099cefa08e0f718d3f943b8  /usr/lib/python3/dist-packages/numpy/core/defchararray.py
5a3fdfe32a2787943be7fd46bb13b7762e0275c59a585caa5ba938529240e57e  /usr/lib/python3/dist-packages/numpy/core/einsumfunc.py
a9c49729c022641d7102811ac9f2222e32c9d12993ec8a438145afa2f8cc35d7  /usr/lib/python3/dist-packages/numpy/core/fromnumeric.py
d1a927047f92c312e373b7fede19a1c6fd07c6a4e59fd2316bce99f6d3b12e07  /usr/lib/python3/dist-packages/numpy/core/function_base.py
127a064b12b8dc795d72181049e3ce54586139bfc89258f1b1c2d9d615de0948  /usr/lib/python3/dist-packages/numpy/core/getlimits.py
dc04a7db7aab084a1d76798b7ac54bd5eff27030575df6a5fe393a4ca21dd789  /usr/lib/python3/dist-packages/numpy/core/machar.py
b480f280191ed7cfd09d8c36999370e690629670e1c9d168252f1a96ff0a98ff  /usr/lib/python3/dist-packages/numpy/core/memmap.py
e8abf5cba026607a3b651f0e27b7f5725fdac24c7787f1b44855cb03eddc4d40  /usr/lib/python3/dist-packages/numpy/core/multiarray.py
71953f384883596f0027b968d68e994553b2fb761dc029d732bfd0fa39e4b67a  /usr/lib/python3/dist-packages/numpy/core/numeric.py
3718cc8ef62a7ad6822dcee8988c3d38a735200c9b4ed3fd238773a557cb79a7  /usr/lib/python3/dist-packages/numpy/core/numerictypes.py
96dfffeca93ab99e845466feff6110fcd64de62dc300c484c73b4ebab38209c7  /usr/lib/python3/dist-packages/numpy/core/overrides.py
2264437e4ac212f9afd0ae9936f53fc73560f8316bd317f288a73c66fde7ffac  /usr/lib/python3/dist-packages/numpy/core/records.py
532c0677135fa1eb8275d741c1119d27381fddf0673fb577653c070ccee44986  /usr/lib/python3/dist-packages/numpy/core/shape_base.py
25b4ff4b19d9ff73049a3388f54b57dc2700cd7e50fb84439679e10c0109e55a  /usr/lib/python3/dist-packages/numpy/core/umath.py
9ea9a514c7f95fbd999f78aa1ee4c5cc84b56d7940762a86f452d1da01160817  /usr/lib/python3/dist-packages/numpy/ctypeslib.py
1ea8e617ab3f761d118b8519cd40ed38a6cd5327c07c90167b0ddedc42ff2949  /usr/lib/python3/dist-packages/numpy/fft/__init__.py
5e49bcc1c3f827204d31ba746681c85a13439609625f6e11ceb0eea36f6e464b  /usr/lib/python3/dist-packages/numpy/fft/_pocketfft.py
e320ce0a0bac9b73214b4b2f96ab77aa4a541c2d491c8947864ad86e4863ffcc  /usr/lib/python3/dist-packages/numpy/fft/_pocketfft_internal.cpython-310-x86_64-linux-gnu.so
68d8f501c2efb5fa17dba4622cec1c47e93641232e0599068f616ed027853c9b  /usr/lib/python3/dist-packages/numpy/fft/helper.py
15b15376a69e656f9eb85d2f79ba60d6313731812307cb52f5ea18211b675078  /usr/lib/python3/dist-packages/numpy/lib/__init__.py
f1080eb64de1e024efd6c85ccc33e3e56404fcdcb3227a88d1a072ec19de21a7  /usr/lib/python3/dist-packages/numpy/lib/_datasource.py
a48dd1e45b589de87033b6d9521a0319c1486f23874a17f72d3ebaa0b97eca13  /usr/lib/python3/dist-packages/numpy/lib/_iotools.py
eaf2bb73335207f2ab5b1dab649cc9d69c8e73bdd0d3b84081f2c1e48b540a75  /usr/lib/python3/dist-packages/numpy/lib/_version.py
3e82eb2261d816dfd5d7bfebd250df0e56158991ce3db2c48aab6898501d9715  /usr/lib/python3/dist-packages/numpy/lib/arraypad.py
be9b6218820a5017d7d16a65a67044781c0854a2775f61b03a260e8ce4c00253  /usr/lib/python3/dist-packages/numpy/lib/arraysetops.py
050f7b4b4d33bdf5115197deb34199a3ee61c9d60d46ebf05f52356cbcde4629  /usr/lib/python3/dist-packages/numpy/lib/arrayterator.py
e3eeb72b7d2125e75faba821b801ddda2e1ec77b5d7d91f02e6bf3c084842c62  /usr/lib/python3/dist-packages/numpy/lib/format.py
05e8798db07a1d7a72b53316de680d2145e943862b034168598e52af4ee0802e  /usr/lib/python3/dist-packages/numpy/lib/function_base.py
4a25eb7e4746a8eca34682d521e6ece62fb51dbb22236f57b634bd385b68d046  /usr/lib/python3/dist-packages/numpy/lib/histograms.py
2869386f40df0ac36b15f5bdca7b9407246c1ff88478c66c12e4d4f5667ae828  /usr/lib/python3/dist-packages/numpy/lib/index_tricks.py
6b02569fec17900e9f8374da3ef32d5f35166895572809fc7ceb775cb3c9ebdd  /usr/lib/python3/dist-packages/numpy/lib/mixins.py
81b2b9c5eae586bf6dc9e2f239565065d531d05991357ea7c385a87a5c76851c  /usr/lib/python3/dist-packages/numpy/lib/nanfunctions.py
1384d4d09c579d3c7ff247f4e142a943ecd4c0d91d9d4ac6deb5fbb410a96c62  /usr/lib/python3/dist-packages/numpy/lib/npyio.py
6bcfc441900e2b714d0e460cf6b17823cfe0352ad88fd1d09e745829ed304a08  /usr/lib/python3/dist-packages/numpy/lib/polynomial.py
98d44ef4ca4d144b49f83df2ff60ea787dfa72005c3cb350e5193ae6222dadb5  /usr/lib/python3/dist-packages/numpy/lib/scimath.py
90ebf0fdb1f76753aa3699b538f35581985a7be1c19b02b3e297588187445e54  /usr/lib/python3/dist-packages/numpy/lib/shape_base.py
53f7b01fb38f3dd078a190b9b8743c07168b9713e597648cadfeafa945081270  /usr/lib/python3/dist-packages/numpy/lib/stride_tricks.py
61296265633b3182666bb8784d010d4e7739df12f04a27eee6a0880be0cfe7e5  /usr/lib/python3/dist-packages/numpy/lib/twodim_base.py
58cdd08334bb76048e3056f1d11f11c977565bcf9a8c5f7767ee5ef8fbfe5313  /usr/lib/python3/dist-packages/numpy/lib/type_check.py
f1654da47b6de643a43d80e1be5987aa5f92c20e735747f4f5b2709d524da66d  /usr/lib/python3/dist-packages/numpy/lib/ufunclike.py
b067d276213d14d19badb7faebe1346447ec83e0d153cb54d096306b73edc51a  /usr/lib/python3/dist-packages/numpy/lib/utils.py
9a97651175ad4efa45ec89fbefa38d2f0a7a448ca8e14fc62cf4f52f5788267c  /usr/lib/python3/dist-packages/numpy/linalg/__init__.py
c07fc6b2a385ccd011b44ea93bbb77809892c68f1b1ac2ed3db67bea80d64355  /usr/lib/python3/dist-packages/numpy/linalg/_umath_linalg.cpython-310-x86_64-linux-gnu.so
4ca08302428f0b90e8c37c75d752557722ae8b048267da246e9c91db802a45c8  /usr/lib/python3/dist-packages/numpy/linalg/lapack_lite.cpython-310-x86_64-linux-gnu.so
231a40b6c9fac0780214c2b86a4e528a4cacddb66e5dfd58c107670893b26fd2  /usr/lib/python3/dist-packages/numpy/linalg/linalg.py
7603f459d9cea69876f0577a522aa8c832a17eb72dd07e905aa6c27044ec93a3  /usr/lib/python3/dist-packages/numpy/ma/__init__.py
3380ea00b5d14a67defa00ee13bcf07c0ca15416a68dd6f26c4814aac5c45bd9  /usr/lib/python3/dist-packages/numpy/ma/core.py
7d988cb71db04b2f6bc1770f026c258d0af799ded27c87ec385de0d2a3fde1c5  /usr/lib/python3/dist-packages/numpy/ma/extras.py
2f81832ffdd9f137feb3cbf986015b9c2cc230d4b3be7672744368499064588e  /usr/lib/python3/dist-packages/numpy/matrixlib/__init__.py
2bd79c4938d50044df82908b3c400b2a7e42bd3f90ca70c3150bcc9ffde09afd  /usr/lib/python3/dist-packages/numpy/matrixlib/defmatrix.py
07951c25c4ffdee3adc6dd103f56dd1cb276fd266602cc155f1f0edaeb2f3f25  /usr/lib/python3/dist-packages/numpy/polynomial/__init__.py
16f80ce79a7a92a6d82295b9386c70300a95c56de6b5ee04dcd5bf784b487ba7  /usr/lib/python3/dist-packages/numpy/polynomial/_polybase.py
8d736cba36b6722cb1ef90b98f89153b0c2126d82da207a857452796bb433bdb  /usr/lib/python3/dist-packages/numpy/polynomial/chebyshev.py
8a88db8a3fef1e79b718b6afec578b01fe70db4b7d6c6bac53e3c7b1747fc2c0  /usr/lib/python3/dist-packages/numpy/polynomial/hermite.py
0bd6eb4c7e0796032867d1ae6c63ea38bfda33aaee084eb1cce5c68832675e7b  /usr/lib/python3/dist-packages/numpy/polynomial/hermite_e.py
f64e25a4cccb16e0029e36377eeda0b5ba49545fb406a049452f5ca6ec881864  /usr/lib/python3/dist-packages/numpy/polynomial/laguerre.py
c8ec6650273d13043667dba4edce7f92aa592fd8da4646b7083c6e5884693bb2  /usr/lib/python3/dist-packages/numpy/polynomial/legendre.py
8e69c3bf0c92420b87f31c3d813d560cd9008cc7568e859d6ed7dccd01380d81  /usr/lib/python3/dist-packages/numpy/polynomial/polynomial.py
5313768b43b4b6a102eb1d7948478ce7428c60d9b9916ecfa7a62360fcb6f4e6  /usr/lib/python3/dist-packages/numpy/polynomial/polyutils.py
f354e19dec60e6e98de566700f94d1cb335cd98a7e775e01e940bb3418152a1f  /usr/lib/python3/dist-packages/numpy/random/__init__.py
682d74b69f225f39fc63125020fe2c1c3ae57adec32320bb41d4ca0cffcfb45a  /usr/lib/python3/dist-packages/numpy/random/_bounded_integers.cpython-310-x86_64-linux-gnu.so
5fa329ee1b00bbaa3011a7aba205ba148c7b735d60b3b4792004720e196d5d90  /usr/lib/python3/dist-packages/numpy/random/_common.cpython-310-x86_64-linux-gnu.so
1f6ec645992446e38acd7507a268d792dbbc24ec8c73816bb547e89efc3b9f1c  /usr/lib/python3/dist-packages/numpy/random/_generator.cpython-310-x86_64-linux-gnu.so
befc6510abb013184b4b6a66ad880259fd19b707b09946a0ea239b13bd938ad9  /usr/lib/python3/dist-packages/numpy/random/_mt19937.cpython-310-x86_64-linux-gnu.so
8253724385ed107d60062b4155905ae4561c3abec97e9ab88363262293d12583  /usr/lib/python3/dist-packages/numpy/random/_pcg64.cpython-310-x86_64-linux-gnu.so
53ec558d8f6e1024d276552b3fe10a5387d492ffe6d516560b887f807bce08c1  /usr/lib/python3/dist-packages/numpy/random/_philox.cpython-310-x86_64-linux-gnu.so
f9e74a6c02603945e8e2166f9914a01701cae87dbe003eb075f14750eceaae48  /usr/lib/python3/dist-packages/numpy/random/_pickle.py
0be46f7866af166d4b875181a43663a6e23d5c8f89f41cff97940e021a2765a8  /usr/lib/python3/dist-packages/numpy/random/_sfc64.cpython-310-x86_64-linux-gnu.so
92910c6a06b44f19a7bb51cb3365bf3a3b182641a4e479b46628fd4cbffb54cc  /usr/lib/python3/dist-packages/numpy/random/bit_generator.cpython-310-x86_64-linux-gnu.so
9f41757c34ddb8a2d57d63bf9e0b0e3e151f2ba49b21cbe864c6953b368185cf  /usr/lib/python3/dist-packages/numpy/random/mtrand.cpython-310-x86_64-linux-gnu.so
f89c73ddd072eb0eb166095f2b8238bfb0a7baec6f1a63545e8e42ad55ba2314  /usr/lib/python3/dist-packages/numpy/version.py
1be778dfcbcfc7b9bf92ce5ef574ed337bbb2c344ee5d492ba489bba45a6c8f3  /usr/lib/python3/dist-packages/zope/__init__.py
48560945f0f48a364ceff93de6e4cd2e2779b5effce505e70258506be4c67dba  /usr/lib/python3.10/_collections_abc.py
71248216fb1cc2b9a0a1faa305daa8c680d9c637141cb2db283e407684209cab  /usr/lib/python3.10/_compat_pickle.py
3ad5d60627477a60939ee44fc1bb3a05dbe8fb52f0f75039b8f5d8f1a278b981  /usr/lib/python3.10/_compression.py
b9388bc1d6d12ed6be12da420ab1feca40f99c0e33ec315d92b1e01cb69b25bc  /usr/lib/python3.10/_sitebuiltins.py
49fb432325ef836f89caa60e50b152eb6f32b700ed71fedcd4d56815723f77ba  /usr/lib/python3.10/_weakrefset.py
c702f783a7e81f9c37a1d22095c05360b11916d144d2730ff735c36f879523c5  /usr/lib/python3.10/abc.py
2bacf018a141dd55b5ab20e4e2cc39ca7390b26f06948f8a8cb6edbedc292829  /usr/lib/python3.10/ast.py
6fff1906d502cc2308fa0987ce09b3ebe6e6ebfb53a119efdae92ad167a2d21f  /usr/lib/python3.10/base64.py
e5b2ff166f48a06e70ae831d8c9b47283fcd0c254306eee12d3dae9c55e11526  /usr/lib/python3.10/bisect.py
76ab3252924e71e859d7d90e8d3db13b6554975cfcac0fdadced4de7f8779330  /usr/lib/python3.10/bz2.py
166ffd0f0fe40631bb7adef898ebfe59c7fb9efeb25f635b0fd50b68e9353b6a  /usr/lib/python3.10/codecs.py
5d7b9d899fb1407a614cb2ade46b6d2400ba797634e9fed7d770fc4b7e372760  /usr/lib/python3.10/collections/__init__.py
9cb4208f99128a0489b6c8e6c61637617dd7d4250c59e065491957eda084dd10  /usr/lib/python3.10/collections/abc.py
87ad5c8954dd56fbbca04517bf87477ff4dce575170c7dd1281d7ef1f4214ac8  /usr/lib/python3.10/concurrent/__init__.py
ff1f05fa12bc54681fa90da6197d7b2aaa09545e92b2a407769412b99b8966f9  /usr/lib/python3.10/concurrent/futures/__init__.py
6fc621cca6d246a19d3474f0e8b33cf24aecd0d89c649e92e2786709b9e24408  /usr/lib/python3.10/concurrent/futures/_base.py
b06f8899881193efc72cfc3ebf2836dce4e668b3856ad35f4016616d643a519e  /usr/lib/python3.10/concurrent/futures/thread.py
2e17d45cf3da698c9752c58a668c8a03d0ce2280fdffd6e352794a38a94d9f07  /usr/lib/python3.10/contextlib.py
65cc0a30e07e9768ff97c78391985459a237083dce0c9086abfb879dc517420b  /usr/lib/python3.10/copyreg.py
9b99fa34cb2c454490337a62a9d91f5828c1a4f1ac22d94d94fffea34a2d612e  /usr/lib/python3.10/ctypes/__init__.py
4c9944875236d4227e8fd80ca0439417870ef387a532403393da91bf7ff67e16  /usr/lib/python3.10/ctypes/_endian.py
92cdb4ad1ed394924cf3b7eaa601541e38aef1df98b3841f5eca733b2c5097b8  /usr/lib/python3.10/datetime.py
67075458fb59ec9e0d6206440df6b2f31944fcb4c480b9f6fe202094bc455d1d  /usr/lib/python3.10/dis.py
05f07fc2a0fbd9a9cc92aa7567df84f343ebbb17fc676432e108e127d81913df  /usr/lib/python3.10/encodings/__init__.py
6fdcc49ba23a0203ae6cf28e608f8e6297d7c4d77d52e651db3cb49b9564c6d2  /usr/lib/python3.10/encodings/aliases.py
ba0cac060269583523ca9506473a755203037c57d466a11aa89a30a5f6756f3d  /usr/lib/python3.10/encodings/utf_8.py
59a62af0e129ae688f5549d6a273c51c5db80b534521f98dae2e4ceb485d9f75  /usr/lib/python3.10/enum.py
8a47ad23c243c6af0314bca4fc59b077035b6074f1915b6fc2b7c00864a7c16d  /usr/lib/python3.10/fnmatch.py
1604a69d2d60921502b375a8af0d662702abe625987b773637a34c09c76a8a25  /usr/lib/python3.10/functools.py
9d58ad64056a89f12258a62596c2073cd9e52b459dde152f710edc0cffcd865b  /usr/lib/python3.10/genericpath.py
9d56ebad0263a48ac94e0b2b7a3723625f2ff4dc7707d1156580e008d40bc790  /usr/lib/python3.10/hashlib.py
0351667ed3afd3310ebd353526824d6f6f34d641ef0a785552c6893b7f95fdf3  /usr/lib/python3.10/heapq.py
a4790b3cfd1b58875879621dbe8f4c0a30fb50a8582045b0d5c1a712afc8c36b  /usr/lib/python3.10/hmac.py
49ad4fdc8139026f7f3773e3f50f09207ff6bd8e92a2c382545525235448e525  /usr/lib/python3.10/importlib/__init__.py
e24fa90513d1fd6e10df30dc28044dfcad857b88161c79de10f7109c18227e8d  /usr/lib/python3.10/importlib/_abc.py
11125bbe628d2f82afdcd480c6454f6248f229d9caf6a8ac1e231c3402facaa1  /usr/lib/python3.10/importlib/_bootstrap.py
a5eaa30689fd793ca058fce597a4c8781c36e5bce4930e441f899494071d3989  /usr/lib/python3.10/importlib/_bootstrap_external.py
b7b47efe3d95ae817e0c61d852682ddf8b8ce95aaf36ae4cf333e145416baf18  /usr/lib/python3.10/importlib/machinery.py
de645b9f6d595f5e415d117f4d04ce77f144ce5ad2a6477659a9b5547d54b9dd  /usr/lib/python3.10/importlib/util.py
98cc184ae793fa1c45de2f28de2539f6d63bf7bec8338df580549f8263baa905  /usr/lib/python3.10/inspect.py
ee094fcf87d17a3a25816c663b67bd8797dccc3eebabad5a23f6da162146a0a8  /usr/lib/python3.10/io.py
b2dc2c1f2bf13ca8b54a1f69b43a7dd20b81d8ef97bd1a5af717b18bc5cd0a1b  /usr/lib/python3.10/ipaddress.py
d5d41e2c29049515d295d81a6d40b4890fbec8d8482cfb401630f8ef2f77e4d5  /usr/lib/python3.10/json/__init__.py
9f02654649816145bc76f8c210a5fe3ba1de142d4d97a1c93105732e747c285b  /usr/lib/python3.10/json/decoder.py
06b881b824f71e95d72af4ab865de4c35553e791b6d959a125caac61401cc350  /usr/lib/python3.10/json/encoder.py
8604d9d03786d0d509abb49e9f069337278ea988c244069ae8ca2c89acc2cb08  /usr/lib/python3.10/json/scanner.py
afbe73afb68d32fa998e5ff3d081090deec457152470f5331cc2bd430a0e9d2a  /usr/lib/python3.10/keyword.py
116f29b403c616aad7d2b979c95b099ccbd20ffb97a186fea510138f8c3475e6  /usr/lib/python3.10/lib-dynload/_bz2.cpython-310-x86_64-linux-gnu.so
8aa307469f887260eeae668e32e30ead2c99adf55f13d290f1075ed61fdca174  /usr/lib/python3.10/lib-dynload/_ctypes.cpython-310-x86_64-linux-gnu.so
7252c9e414731145d4dd2ccd794293491c5532e8582200a6476b281c239cb391  /usr/lib/python3.10/lib-dynload/_hashlib.cpython-310-x86_64-linux-gnu.so
c00c251a75c58e4934b82042257fd2b1403f2a878b52797ae4b075cd0ef3d939  /usr/lib/python3.10/lib-dynload/_json.cpython-310-x86_64-linux-gnu.so
8d985f52e9d177ddbad3bef320a3b3217e436863b049e67257670d33e4f454e5  /usr/lib/python3.10/lib-dynload/_lzma.cpython-310-x86_64-linux-gnu.so
6a113aa996d2996db3f21e7b6d1edc7e7e4645ee481f7844f9fb08364a09b9ae  /usr/lib/python3.10/lib-dynload/_opcode.cpython-310-x86_64-linux-gnu.so
2453bc224f133165f6baeb72123738e8fd2b4a1606408e9269820ff04cdc384f  /usr/lib/python3.10/lib-dynload/_queue.cpython-310-x86_64-linux-gnu.so
e814839fc75010db274ae034f45b0fff7e529ccb702319048545fef84c2045b7  /usr/lib/python3.10/linecache.py
9069cd43c7a8aa8170b654b1ee21e0d35c15baebfb61e49ecb490df968dce07e  /usr/lib/python3.10/logging/__init__.py
58fb9d2fdc8a8af7b25e218f17ea3b51bdfa53bdf40f440ab33c605974ca5c2e  /usr/lib/python3.10/lzma.py
db35d89f9729091b0f518e155e041cc9f1001da7563efa2724cb0f9ddb1845f7  /usr/lib/python3.10/ntpath.py
6d70991643a109e9c99e94d6ea2734a995fa8e89114a70ea09737413fa9ae292  /usr/lib/python3.10/numbers.py
042223e56632d8ff283e63e190e0496f9af6945f0d6dfb692ac9d129aabc85dc  /usr/lib/python3.10/opcode.py
fd931e2bf493ddd239208b0c0a2249324602b48aabc984c85b7d8dcc4d99a17d  /usr/lib/python3.10/operator.py
70e420e105d021d5ba2ec4d8a9b2131561db6d93e800e8580ddeb86cbd6959c3  /usr/lib/python3.10/os.py
936f14a3ecc4ac5e896e4d673666d76b25a9d581f3b4c8d8d424e830fda2a69b  /usr/lib/python3.10/pathlib.py
f29792b7bad19b9b7a6096aae01e9a6a0a3ec28029576af74efc530ee331c412  /usr/lib/python3.10/pickle.py
7dfc78c916cdc7f7d976308e3bcfbc93989e0dc3d7cd515d2d3a31d006bb4d31  /usr/lib/python3.10/platform.py
b7fe3db38f32ea2cf16945b6e7d0c09265e0f73306387cc3d53c3f53aea92959  /usr/lib/python3.10/posixpath.py
f6c37fc37cd7440979f7d22d40ee818fa3b714c573610c08fa52911d541193f0  /usr/lib/python3.10/queue.py
ce80a2471965e64ae93caea14490f16850432e65dce87f15edfe25b6f562f8d1  /usr/lib/python3.10/random.py
018b1a2c70e8ef537cc328d1026afdeca5839392ce47235a7b8d22e1b788cdc7  /usr/lib/python3.10/re.py
dc786fbc528e10bc6ea3c1fa84e4178e85c4f3c9b937a4b191546aec317e9cb9  /usr/lib/python3.10/reprlib.py
695195792d0f738bbdcd22ab0493e787d7a167adb1ac453b2b400ce4ebf66842  /usr/lib/python3.10/secrets.py
b16e673c110fd6a362414308ef73ffc3c15125c87361333b309791735931040d  /usr/lib/python3.10/selectors.py
d96cf3b8b17c717f14dc67643cc8ad0943fb4b960d3e32981b2991613d39dde9  /usr/lib/python3.10/shutil.py
6ae9e49fe09b607bc161fc80067de9763aa48f523567a34992f00be06057f00a  /usr/lib/python3.10/signal.py
65c45a60fad444d6cca1a42302fc74df15ad8ead399774de8638a578c1e0b95d  /usr/lib/python3.10/site.py
43d81125d92376b1a69d53a71126a041cc9a18d8080e92dea0a2ae23be138b1e  /usr/lib/python3.10/sitecustomize.py
800f4c7df096e10336cd54f1aa6382721d6fcb974669463fe67f7a9189e52407  /usr/lib/python3.10/sre_compile.py
6d5f1ff40e42f4be9b98899b58684dffcdb9c0ef1b3b942c17a3fcafc0bbcdc1  /usr/lib/python3.10/sre_constants.py
dad10892e970f3b9d0ad874d893edde31c0303e39ea5e2678935129e29128c2f  /usr/lib/python3.10/sre_parse.py
052af0327eae6941b69b05c088b3e748f79995635f80ac4cc7125eb333eb4c77  /usr/lib/python3.10/stat.py
bc57c407a8397ee2bea8683d0ce0a563a060c74c785ff36fc6555d66a9c7a566  /usr/lib/python3.10/string.py
9c231f9497caf513a22dee8f790b07f969b0e45854a0bdd6dd84b492e08c2856  /usr/lib/python3.10/struct.py
53bb0d0780e166ef4ae94f3b2a817a8aae49a84d899db1f4c31f933d429057d6  /usr/lib/python3.10/subprocess.py
e9b05d1a93f70cbbccd254fc0997abaabc992925477b21202661401d7fd1dd41  /usr/lib/python3.10/sysconfig.py
e1541a31ac906294f915cadd0d780e1e5b256dc1897b560cdaf3fbf46d104cf0  /usr/lib/python3.10/textwrap.py
a21926e636bec8c2e5579f3e79cce144c36379ef93c4596252af29970983553d  /usr/lib/python3.10/threading.py
2cabb6a81cafa84b475fc852c20b6bad45955ec0f88063720a831495215f776b  /usr/lib/python3.10/token.py
b76fe3cc91541b872f16a879db6c9ff44c7ba4c2df366d40a3a211948edafba5  /usr/lib/python3.10/tokenize.py
5297dd527101c24fb7665a64fc4770a108a3e410ca2a77f82b1285c3aad29c42  /usr/lib/python3.10/traceback.py
5e6c3b3380332249908d7907bc4c1102c0bf14076248c8244d03314f6b2e2078  /usr/lib/python3.10/types.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /usr/lib/python3.10/urllib/__init__.py
182c08612deeb0c00861e2cca2ead81d365f43ae34382564cadc7d41d06917ab  /usr/lib/python3.10/urllib/parse.py
b8e7748e4c67eb65cea5d3b3bd888d245771c0ebe63117f747189a55a9b622db  /usr/lib/python3.10/warnings.py
dd8e03473ee5667c1a2caa43ede07797652bcb4035fabb60d60af10bb23a0886  /usr/lib/python3.10/weakref.py
485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/HEADER.json
3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/LEDGER.jsonl
a4d703562490b9822784a349942fc78afb4d67994962988ef359f3211eaa6254  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/READBACK.json
d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/RUN_IDENTITY.json
dcf9b2bbdc24734f3caf59d3fb0b4af67af6ca3c91a6fa704eb7bf69b1a363d6  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/HEADER.json
73c0518d361d7095cdf9c6291888ef680fc2e0b64e73c98f47c552a537118a0f  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/LEDGER.jsonl
24391143ae625786554837526a2858c53e6a1842a8ae6ebf5a5814e682a5913c  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/READBACK.json
f22fa81fee0e3a5e7f115bbb3651571b60c8056d89c5cb22bed73f9d2fc44194  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/RUN_IDENTITY.json
d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/HEADER.json
0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/LEDGER.jsonl
e12d4d93b8e07c1a8271c577c73305d8bfa2185e2c7cfdf51ac39e7549cabcf5  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/READBACK.json
4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/RUN_IDENTITY.json
1337c1342b76a2ab4e3b00c6422433114bb81b4e14d829dcc2ccd77137c09eff  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/HEADER.json
b8bd66330d5c7ef5baa6322dd32e3de45f7bd7b33961bf88fc0e1825ffcd9177  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/LEDGER.jsonl
005ccce3e48b1466210c5e081f9caa979b40e748f0e437d7db3fc0ad0c1d1e83  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/READBACK.json
96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/RUN_IDENTITY.json
da0775179b0d173ce31f1ae820de14fd31787cd120d9cfb681673d8ed583cda9  /home/thsxw/cl1244_mtr_pair_v1/roots07.json
dd3b16885e0aa0f41f8dd531eca63ca33f4d8868189307f63236ba2a10b1c6dc  /home/thsxw/cl1244_mtr_pair_v1/roots08.json
EOF
mkdir /home/thsxw/cl1254_mtr139
cd /home/thsxw/cl1254_mtr139
cat > run.sh <<'END54'
set -euCo pipefail
umask 077
trap 'rc=$?; echo "$(date -Is) $rc" > EXIT.txt' EXIT
sha256sum -c inputs.sha256 > deps.log
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=''
/usr/bin/nice -n 15 /usr/bin/python3 -IBu audit.py
sha256sum 0[78].* > outputs.sha256
END54
cat > audit.py <<'END54'
"""CL1254A derived from CL1244. Paired predictions stored on disk. CPU only. Do not import a model."""
import os, sys, json, io, hashlib, time, traceback, multiprocessing as mp
from pathlib import Path as P
import numpy as np
from itertools import zip_longest
def sha(b):return hashlib.sha256(b).hexdigest()
def objsha(z):return sha(json.dumps(z,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())
def need(ok,info):
    if not ok: raise ValueError(str(info))
def filehash(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(4194304),b''):h.update(b)
    return h.hexdigest()
def log(*xs):print(time.strftime('%Y-%m-%dT%H:%M:%S%z'),*xs,flush=True)
ROLE=('formal','certificate')
DT=np.dtype([('ordinal','<i4'),('row','<i4'),('L','<i4'),('action','i1'),('slot','<i2'),('candidate','<i4'),('formal_host','<i2'),('single_host','<i2'),('formal_top','u1'),('single_top','u1'),('kept_changed','u1'),('kept_set_changed','u1'),('max_mm','<f8'),('mean_mm','<f8')])
def manifests(cfg):
    s=cfg['s']
    entries=[]; heads=[]; provenance=None
    for phase in ROLE:
        spec=cfg[phase]; root=P(spec['root']); blobs={}
        for n,h in spec['pins'].items():
            content=(root/n).read_bytes()
            need(sha(content)==h,(s,phase,n,'digest'))
            if n!='READBACK.json': blobs[n]=content
        head=json.loads(blobs['HEADER.json']);heads.append(head)
        ident=json.loads(blobs['RUN_IDENTITY.json'])
        ids=[ident['part_A'],ident['part_B']] if 'merged_parts' in ident else [ident]
        if phase=='certificate':
            if s=='06':
                merge=json.loads(blobs['MERGE.json'])
                provenance=[]
                for z in merge['parts']:
                    lo,hi=z['range_zero_based']
                    need(lo==len(provenance) and lo<hi,(s,'MERGE bounds'))
                    provenance.extend([int(z['host'])]*(hi-lo))
            elif s=='07':
                need('/thsxw_mtr_womd07_139_' in ids[0]['model']['checkpoint'],'07 origin')
                provenance=[139]*5858
            else:
                parts=ident['merged_parts']
                provenance=[]
                for key,v in zip(('a','b'),ids):
                    lo,hi=parts[key+'_range']
                    need(lo==len(provenance) and hi-lo+1==parts[key+'_windows'],(s,key,'bounds'))
                    provenance.extend([int(v['host'][-3:])]*(hi-lo+1))
        need(head['packing']==phase and head['batch_size']==(128 if phase=='formal' else 1),(s,phase,'packing'))
        need(head['model']['checkpoint_sha256']==cfg['ck'] and head['model']['seed']==20261000+int(s),'header model')
        for identpart in ids:
            m=identpart['model']
            need(identpart['input_sha256']==head['cache_header_sha256']=='a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390','input')
            need(identpart['selection_sha256']=='630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e','selection')
            need(all(m[f]==heads[0]['model'][f] for f in ('checkpoint_sha256','seed','run_identity','mtr_source_sha256','run_config_sha256')),'run identity')
        rows=list(map(json.loads,blobs['LEDGER.jsonl'].splitlines()))
        need(len(rows)==5858 and sum(a['n_actions'] for a in rows)==3150786,'manifest dimensions')
        entries.append(rows)
    need(len(provenance)==5858,'provenance')
    if s=='06':
        for z in merge['parts']:
            lo,hi=z['range_zero_based']
            need(sum(r['n_actions'] for r in entries[1][lo:hi])==z['actions'],'merge actions')
    need(heads[0]['frame']==heads[1]['frame'],'frame')
    return entries,heads,provenance
def shard(root,rec):
    f=rec['file']
    need(f=='w/'+sha(rec['window_id'].encode())[:24]+'.npz',('pointer',f))
    path=P(root)/f
    data=path.read_bytes()
    need(sha(data)==rec['sha256'],('bad shard sha',str(path)))
    with np.load(io.BytesIO(data),allow_pickle=False) as z:
        meta=json.loads(z['side_json'].tobytes())
        a={k:z[k] for k in ('a_type','o_slot','i_index','probs','traj','kept_ids','top1')}
    return meta,a
def compare(k):
    records=[r[k] for r in INDEX]
    (f,a),(c,b)=[shard(CFG[p]['root'],row) for p,row in zip(ROLE,records)]
    n=records[0]['n_actions']; L=len(f['cand_ids']); nv=sum(v is not None for v in f['slot_ids'])
    bad=[]; reject=[]; h1=int(CFG['host']); h2=ORIGIN[k]
    for col in ('window_id','target_id','slot_ids','cand_ids','seed','frame','checkpoint_sha256','input_sha256','fixed_window_fields_sha256','n_actions'):
        if f[col]!=c[col]:reject.append(col)
    for i,side in enumerate((f,c)):
        rec=records[i]
        if not side['window_id']==rec['window_id']==HEADS[i]['window_order'][k]:reject.append('window_order')
        if not (side['seed']==20261000+int(CFG['s']) and side['frame']==HEADS[i]['frame'] and side['checkpoint_sha256']==CFG['ck']):reject.append('model')
        if not (side['n_actions']==rec['n_actions']==n and len(side['input_sha256'])==64 and all(len(side[q])==n for q in ['post_ids','post_ids_sha256','tensor_sha256'])):reject.append('manifest')
        if side['packing']!=ROLE[i] or side['batches']!=([1]*n if i else [min(128,n-j) for j in range(0,n,128)]):reject.append('batch')
    if nv+L*(nv-1)!=n or (L and nv!=32) or len(f['slot_ids'])!=32 or f['slot_ids'][0]!=f['target_id']:reject.append('dimensions')
    def rejectrow(j,why):
        def key(z):
            return tuple(int(z[t][j]) for t in ('a_type','o_slot','i_index')) if j<len(z['a_type']) else None
        return (k,j,why,key(a),key(b))
    if reject:
        raise ValueError([rejectrow(j,','.join(sorted(set(reject)))) for j in range(max(r['n_actions'] for r in records))])
    need(all(o['probs'].shape==(n,64) and o['traj'].shape==(n,64,30,2) and o['kept_ids'].shape==(n,6) for o in [a,b]),(k,'shapes'))
    good=np.ones(n,bool)
    for j,(ka,kb) in enumerate(zip(zip(a['a_type'].tolist(),a['o_slot'].tolist(),a['i_index'].tolist()),zip(b['a_type'].tolist(),b['o_slot'].tolist(),b['i_index'].tolist()))):
        want=(0,-1,-1) if j==0 else ((1,j,-1) if j<nv else (2,1+(j-nv)//L,(j-nv)%L))
        why=[]
        if ka!=kb or ka!=want:why.append('key/order')
        if f['tensor_sha256'][j]!=c['tensor_sha256'][j] or len(f['tensor_sha256'][j])!=64:why.append('tensor')
        if f['post_ids_sha256'][j]!=c['post_ids_sha256'][j] or f['post_ids'][j]!=c['post_ids'][j]:why.append('post')
        if why:
            good[j]=False;bad.append(rejectrow(j,','.join(why)))
    need(all(len(o[q])==n for o in [a,b] for q in ('a_type','o_slot','i_index','top1')),(k,'array length'))
    need(not bad and h1==h2==139,(k,bad[:1]))
    probs=[];tops=[];gaps=[];errs=[];ties=[]
    for side in (a,b):
        p=side['probs'].astype(np.float64)
        need(np.isfinite(p).all() and np.isfinite(side['traj']).all(),(k,'finite'))
        err=abs(p.sum(axis=1)-1).max()
        t=p.argmax(axis=1)
        need(err<=1e-6 and np.array_equal(t,side['top1']),(k,err,'sum/top'))
        need(np.all(p[np.arange(n),side['kept_ids'][:,0].astype(int)]==p.max(axis=1)),(k,'kept winner'))
        q=np.sort(p,axis=1)
        gaps.append(q[:,-1]-q[:,-2]);tops.append(t);probs.append(p);errs.append(err)
        ties.append(int((gaps[-1]==0).sum()))
    dc=np.abs(a['traj'].astype(np.float64)-b['traj'].astype(np.float64)).reshape(n,-1).max(1)
    dp=np.abs(probs[0]-probs[1]).max(1)
    ch=np.flatnonzero(tops[0]!=tops[1])
    need(np.all(gaps[0][ch]<=2*dp[ch]),(k,'reach'))
    def row(j):
        return [k,int(j),f['window_id'],*[int(a[x][j]) for x in ('a_type','o_slot','i_index')],int(tops[0][j]),int(tops[1][j]),dc[j],gaps[0][j],gaps[1][j],dp[j]]
    return [n,int((dc>1e-4).sum()),int((dc>1e-3).sum()),len(ch),*ties], [*errs,dp.max()], row(dc.argmax()), [row(j) for j in ch], dc.tobytes(), [r['sha256'] for r in records]
for s,nw,na,nc in [('07',5858,3150786,1472),('08',3645,2031875,1148)]:
    CFG=json.loads((P('/home/thsxw/cl1244_mtr_pair_v1')/('roots'+s+'.json')).read_bytes())
    INDEX,HEADS,ORIGIN=manifests(CFG)
    need(ORIGIN==[139]*nw+[133]*(5858-nw),'origin')
    need(len(set(HEADS[0]['window_order'][:nw]))==nw,'distinct')
    ct=np.zeros(6,dtype=np.int64);mx=np.zeros(3);best=[None,None]
    with open(s+'.changes','x') as out, open(s+'.dc','xb') as raw,open(s+'.checked','x') as rec,mp.get_context('fork').Pool(5) as pool:
        for k,(counts,maxima,peak,changed,data,pins) in enumerate(pool.imap(compare,range(nw))):
            ct+=counts;mx=np.maximum(mx,maxima)
            if best[0] is None or peak[8]>best[0][8]:best[0]=peak
            for r in changed:
                if best[1] is None or r[9]>best[1][9]:best[1]=r
                print(json.dumps(r),file=out)
            raw.write(data);print(k,counts[0],*pins,file=rec)
            if k%500==0:log('OK',s,k)
    need(ct[0]==na and ct[3]==nc,(s,ct))
    with open(s+'.summary','x') as f:print(json.dumps(dict(seed=s,windows=nw,counts=ct.tolist(),maxima=mx.tolist(),selectors=best)),file=f)
    log('COMPLETE',s,ct.tolist())
END54
cat > inputs.sha256 <<'END54'
59474588a312b6b6e73e5a42a59bf71e62b55416b6c9d5e4a6e1c630c2a9ecd4  /bin/bash
3d74bb246bbd5807f54a9ac7e593d7ea65515857f26dc1fc2219a27d35674b50  /usr/bin/nice
badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9  /usr/bin/python3
2254ae8a3629397425dda96789958e4ced86d6ad89760e75f6e34aa26067854c  /usr/bin/sha256sum
6684c9b0bd4af08461f9e476e0abee9c3f08daa5d55ed6fb7c663c000e09f83d  /usr/bin/tmux
7f56fc0bcfe9e80e8152f32262ec190c4db3b10bf2081c0db73e976285cab69e  /usr/lib/python3/dist-packages/apport_python_hook.py
c38b82e5f241e83edbbe9bcfdcb8747f11071b32fbc8b7c950e38260a0059edb  /usr/lib/python3/dist-packages/mpl_toolkits/__init__.py
71a8bfa29643ac74521dfcd5105795de1ce7dc54d2b82affe0d72f8e7b0da469  /usr/lib/python3/dist-packages/numpy/__config__.py
02e54b39a5825a5eb95c74639b22593a8af816212f9bb1fdcb78f17112a5d27f  /usr/lib/python3/dist-packages/numpy/__init__.py
2203e448adc7f5b82315e51f5ae5e18caae07ad425e73b545bead3ca31872b77  /usr/lib/python3/dist-packages/numpy/_distributor_init.py
5dc5b34f83986fbe323bb6365eb7637212a6d38d5793fb84c2d0a58cc9eff723  /usr/lib/python3/dist-packages/numpy/_globals.py
6b6998817f7767213dd715426af6b953053211619f0995033b84e756b06ad9d4  /usr/lib/python3/dist-packages/numpy/_pytesttester.py
fa09957f01000408667ad4a2aecffa4088c329dee7e9c67b0974da5562bf3363  /usr/lib/python3/dist-packages/numpy/_version.py
bc36833f0636a8110a8b1b087e3c0f8f229e5a2c9683490f25d81c4b1b9af11f  /usr/lib/python3/dist-packages/numpy/compat/__init__.py
f0c6bb4014707d258a78ad52849a4535cec20e113a7e4204ff0af5171ac6d40f  /usr/lib/python3/dist-packages/numpy/compat/_inspect.py
2fd850c3b429e0ae789137ec5787c10041b10d50ce38ed2cbb14c5b7299d4fc9  /usr/lib/python3/dist-packages/numpy/compat/py3k.py
afb5c63636de612010adf117219988a3492ecc58354a7479f237a640f37bec0a  /usr/lib/python3/dist-packages/numpy/core/__init__.py
3812686ba8bd3d8debcf0c91b784283587f31eecf89159978892a45a2c307161  /usr/lib/python3/dist-packages/numpy/core/_add_newdocs.py
a564bfe4f9d6064bb1823e9e99d2f6359928d4c3d6b88ce72538c99b9a5e9646  /usr/lib/python3/dist-packages/numpy/core/_add_newdocs_scalars.py
bdd4001de0bfdc8521a163fe919ab961d8d621957f0da84ec847c1cb355d4df7  /usr/lib/python3/dist-packages/numpy/core/_asarray.py
37f4bf8c02d94489da224844193364a8da0322176023086a784c84cfb34f6217  /usr/lib/python3/dist-packages/numpy/core/_dtype.py
56e8388bbc4a8739cadad7488e69f879b7250a5a5a089c1265496f128625d048  /usr/lib/python3/dist-packages/numpy/core/_dtype_ctypes.py
7bc91fc99b2394e20186287d897d1d859e91c2a0ce0998ede30e8adb0e6e5ea3  /usr/lib/python3/dist-packages/numpy/core/_exceptions.py
7b547feb57187a676896a893eec97ab0e32ea8dae3b1ac869ba79d308926dc95  /usr/lib/python3/dist-packages/numpy/core/_internal.py
712aabcb71b102590607b9439783ee376df0eb5d87b98ff6781b5f00d5ad5ab6  /usr/lib/python3/dist-packages/numpy/core/_methods.py
f4bd6f28616af21ca128ca787cf7dc21a92da5d5bb16d7a375be8874a3c26f90  /usr/lib/python3/dist-packages/numpy/core/_multiarray_tests.cpython-310-x86_64-linux-gnu.so
1f8966952e5cff48e07f98505371b92d7c478ed01926f1a1d01940084feb5daf  /usr/lib/python3/dist-packages/numpy/core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so
34618685a15d539786894023dc64c80683a05ace2bf5a4cd96c136afd3605fa4  /usr/lib/python3/dist-packages/numpy/core/_string_helpers.py
e9f43a5ab7f7070c3492fe7c9e1e48ab43576c6af8c6cb88cc46daeca07f9157  /usr/lib/python3/dist-packages/numpy/core/_type_aliases.py
960c8237523feab743a580b40e5d0b7c91858a316f32cefb08b7200fce8c60b2  /usr/lib/python3/dist-packages/numpy/core/_ufunc_config.py
2092ccceb21a697e93e5f91fd837860473f06b227a2ddadb648e1bd111106fa8  /usr/lib/python3/dist-packages/numpy/core/arrayprint.py
a6c001ffa5b0b774ebbacdb1b56df476893475f2c099cefa08e0f718d3f943b8  /usr/lib/python3/dist-packages/numpy/core/defchararray.py
5a3fdfe32a2787943be7fd46bb13b7762e0275c59a585caa5ba938529240e57e  /usr/lib/python3/dist-packages/numpy/core/einsumfunc.py
a9c49729c022641d7102811ac9f2222e32c9d12993ec8a438145afa2f8cc35d7  /usr/lib/python3/dist-packages/numpy/core/fromnumeric.py
d1a927047f92c312e373b7fede19a1c6fd07c6a4e59fd2316bce99f6d3b12e07  /usr/lib/python3/dist-packages/numpy/core/function_base.py
127a064b12b8dc795d72181049e3ce54586139bfc89258f1b1c2d9d615de0948  /usr/lib/python3/dist-packages/numpy/core/getlimits.py
dc04a7db7aab084a1d76798b7ac54bd5eff27030575df6a5fe393a4ca21dd789  /usr/lib/python3/dist-packages/numpy/core/machar.py
b480f280191ed7cfd09d8c36999370e690629670e1c9d168252f1a96ff0a98ff  /usr/lib/python3/dist-packages/numpy/core/memmap.py
e8abf5cba026607a3b651f0e27b7f5725fdac24c7787f1b44855cb03eddc4d40  /usr/lib/python3/dist-packages/numpy/core/multiarray.py
71953f384883596f0027b968d68e994553b2fb761dc029d732bfd0fa39e4b67a  /usr/lib/python3/dist-packages/numpy/core/numeric.py
3718cc8ef62a7ad6822dcee8988c3d38a735200c9b4ed3fd238773a557cb79a7  /usr/lib/python3/dist-packages/numpy/core/numerictypes.py
96dfffeca93ab99e845466feff6110fcd64de62dc300c484c73b4ebab38209c7  /usr/lib/python3/dist-packages/numpy/core/overrides.py
2264437e4ac212f9afd0ae9936f53fc73560f8316bd317f288a73c66fde7ffac  /usr/lib/python3/dist-packages/numpy/core/records.py
532c0677135fa1eb8275d741c1119d27381fddf0673fb577653c070ccee44986  /usr/lib/python3/dist-packages/numpy/core/shape_base.py
25b4ff4b19d9ff73049a3388f54b57dc2700cd7e50fb84439679e10c0109e55a  /usr/lib/python3/dist-packages/numpy/core/umath.py
9ea9a514c7f95fbd999f78aa1ee4c5cc84b56d7940762a86f452d1da01160817  /usr/lib/python3/dist-packages/numpy/ctypeslib.py
1ea8e617ab3f761d118b8519cd40ed38a6cd5327c07c90167b0ddedc42ff2949  /usr/lib/python3/dist-packages/numpy/fft/__init__.py
5e49bcc1c3f827204d31ba746681c85a13439609625f6e11ceb0eea36f6e464b  /usr/lib/python3/dist-packages/numpy/fft/_pocketfft.py
e320ce0a0bac9b73214b4b2f96ab77aa4a541c2d491c8947864ad86e4863ffcc  /usr/lib/python3/dist-packages/numpy/fft/_pocketfft_internal.cpython-310-x86_64-linux-gnu.so
68d8f501c2efb5fa17dba4622cec1c47e93641232e0599068f616ed027853c9b  /usr/lib/python3/dist-packages/numpy/fft/helper.py
15b15376a69e656f9eb85d2f79ba60d6313731812307cb52f5ea18211b675078  /usr/lib/python3/dist-packages/numpy/lib/__init__.py
f1080eb64de1e024efd6c85ccc33e3e56404fcdcb3227a88d1a072ec19de21a7  /usr/lib/python3/dist-packages/numpy/lib/_datasource.py
a48dd1e45b589de87033b6d9521a0319c1486f23874a17f72d3ebaa0b97eca13  /usr/lib/python3/dist-packages/numpy/lib/_iotools.py
eaf2bb73335207f2ab5b1dab649cc9d69c8e73bdd0d3b84081f2c1e48b540a75  /usr/lib/python3/dist-packages/numpy/lib/_version.py
3e82eb2261d816dfd5d7bfebd250df0e56158991ce3db2c48aab6898501d9715  /usr/lib/python3/dist-packages/numpy/lib/arraypad.py
be9b6218820a5017d7d16a65a67044781c0854a2775f61b03a260e8ce4c00253  /usr/lib/python3/dist-packages/numpy/lib/arraysetops.py
050f7b4b4d33bdf5115197deb34199a3ee61c9d60d46ebf05f52356cbcde4629  /usr/lib/python3/dist-packages/numpy/lib/arrayterator.py
e3eeb72b7d2125e75faba821b801ddda2e1ec77b5d7d91f02e6bf3c084842c62  /usr/lib/python3/dist-packages/numpy/lib/format.py
05e8798db07a1d7a72b53316de680d2145e943862b034168598e52af4ee0802e  /usr/lib/python3/dist-packages/numpy/lib/function_base.py
4a25eb7e4746a8eca34682d521e6ece62fb51dbb22236f57b634bd385b68d046  /usr/lib/python3/dist-packages/numpy/lib/histograms.py
2869386f40df0ac36b15f5bdca7b9407246c1ff88478c66c12e4d4f5667ae828  /usr/lib/python3/dist-packages/numpy/lib/index_tricks.py
6b02569fec17900e9f8374da3ef32d5f35166895572809fc7ceb775cb3c9ebdd  /usr/lib/python3/dist-packages/numpy/lib/mixins.py
81b2b9c5eae586bf6dc9e2f239565065d531d05991357ea7c385a87a5c76851c  /usr/lib/python3/dist-packages/numpy/lib/nanfunctions.py
1384d4d09c579d3c7ff247f4e142a943ecd4c0d91d9d4ac6deb5fbb410a96c62  /usr/lib/python3/dist-packages/numpy/lib/npyio.py
6bcfc441900e2b714d0e460cf6b17823cfe0352ad88fd1d09e745829ed304a08  /usr/lib/python3/dist-packages/numpy/lib/polynomial.py
98d44ef4ca4d144b49f83df2ff60ea787dfa72005c3cb350e5193ae6222dadb5  /usr/lib/python3/dist-packages/numpy/lib/scimath.py
90ebf0fdb1f76753aa3699b538f35581985a7be1c19b02b3e297588187445e54  /usr/lib/python3/dist-packages/numpy/lib/shape_base.py
53f7b01fb38f3dd078a190b9b8743c07168b9713e597648cadfeafa945081270  /usr/lib/python3/dist-packages/numpy/lib/stride_tricks.py
61296265633b3182666bb8784d010d4e7739df12f04a27eee6a0880be0cfe7e5  /usr/lib/python3/dist-packages/numpy/lib/twodim_base.py
58cdd08334bb76048e3056f1d11f11c977565bcf9a8c5f7767ee5ef8fbfe5313  /usr/lib/python3/dist-packages/numpy/lib/type_check.py
f1654da47b6de643a43d80e1be5987aa5f92c20e735747f4f5b2709d524da66d  /usr/lib/python3/dist-packages/numpy/lib/ufunclike.py
b067d276213d14d19badb7faebe1346447ec83e0d153cb54d096306b73edc51a  /usr/lib/python3/dist-packages/numpy/lib/utils.py
9a97651175ad4efa45ec89fbefa38d2f0a7a448ca8e14fc62cf4f52f5788267c  /usr/lib/python3/dist-packages/numpy/linalg/__init__.py
c07fc6b2a385ccd011b44ea93bbb77809892c68f1b1ac2ed3db67bea80d64355  /usr/lib/python3/dist-packages/numpy/linalg/_umath_linalg.cpython-310-x86_64-linux-gnu.so
4ca08302428f0b90e8c37c75d752557722ae8b048267da246e9c91db802a45c8  /usr/lib/python3/dist-packages/numpy/linalg/lapack_lite.cpython-310-x86_64-linux-gnu.so
231a40b6c9fac0780214c2b86a4e528a4cacddb66e5dfd58c107670893b26fd2  /usr/lib/python3/dist-packages/numpy/linalg/linalg.py
7603f459d9cea69876f0577a522aa8c832a17eb72dd07e905aa6c27044ec93a3  /usr/lib/python3/dist-packages/numpy/ma/__init__.py
3380ea00b5d14a67defa00ee13bcf07c0ca15416a68dd6f26c4814aac5c45bd9  /usr/lib/python3/dist-packages/numpy/ma/core.py
7d988cb71db04b2f6bc1770f026c258d0af799ded27c87ec385de0d2a3fde1c5  /usr/lib/python3/dist-packages/numpy/ma/extras.py
2f81832ffdd9f137feb3cbf986015b9c2cc230d4b3be7672744368499064588e  /usr/lib/python3/dist-packages/numpy/matrixlib/__init__.py
2bd79c4938d50044df82908b3c400b2a7e42bd3f90ca70c3150bcc9ffde09afd  /usr/lib/python3/dist-packages/numpy/matrixlib/defmatrix.py
07951c25c4ffdee3adc6dd103f56dd1cb276fd266602cc155f1f0edaeb2f3f25  /usr/lib/python3/dist-packages/numpy/polynomial/__init__.py
16f80ce79a7a92a6d82295b9386c70300a95c56de6b5ee04dcd5bf784b487ba7  /usr/lib/python3/dist-packages/numpy/polynomial/_polybase.py
8d736cba36b6722cb1ef90b98f89153b0c2126d82da207a857452796bb433bdb  /usr/lib/python3/dist-packages/numpy/polynomial/chebyshev.py
8a88db8a3fef1e79b718b6afec578b01fe70db4b7d6c6bac53e3c7b1747fc2c0  /usr/lib/python3/dist-packages/numpy/polynomial/hermite.py
0bd6eb4c7e0796032867d1ae6c63ea38bfda33aaee084eb1cce5c68832675e7b  /usr/lib/python3/dist-packages/numpy/polynomial/hermite_e.py
f64e25a4cccb16e0029e36377eeda0b5ba49545fb406a049452f5ca6ec881864  /usr/lib/python3/dist-packages/numpy/polynomial/laguerre.py
c8ec6650273d13043667dba4edce7f92aa592fd8da4646b7083c6e5884693bb2  /usr/lib/python3/dist-packages/numpy/polynomial/legendre.py
8e69c3bf0c92420b87f31c3d813d560cd9008cc7568e859d6ed7dccd01380d81  /usr/lib/python3/dist-packages/numpy/polynomial/polynomial.py
5313768b43b4b6a102eb1d7948478ce7428c60d9b9916ecfa7a62360fcb6f4e6  /usr/lib/python3/dist-packages/numpy/polynomial/polyutils.py
f354e19dec60e6e98de566700f94d1cb335cd98a7e775e01e940bb3418152a1f  /usr/lib/python3/dist-packages/numpy/random/__init__.py
682d74b69f225f39fc63125020fe2c1c3ae57adec32320bb41d4ca0cffcfb45a  /usr/lib/python3/dist-packages/numpy/random/_bounded_integers.cpython-310-x86_64-linux-gnu.so
5fa329ee1b00bbaa3011a7aba205ba148c7b735d60b3b4792004720e196d5d90  /usr/lib/python3/dist-packages/numpy/random/_common.cpython-310-x86_64-linux-gnu.so
1f6ec645992446e38acd7507a268d792dbbc24ec8c73816bb547e89efc3b9f1c  /usr/lib/python3/dist-packages/numpy/random/_generator.cpython-310-x86_64-linux-gnu.so
befc6510abb013184b4b6a66ad880259fd19b707b09946a0ea239b13bd938ad9  /usr/lib/python3/dist-packages/numpy/random/_mt19937.cpython-310-x86_64-linux-gnu.so
8253724385ed107d60062b4155905ae4561c3abec97e9ab88363262293d12583  /usr/lib/python3/dist-packages/numpy/random/_pcg64.cpython-310-x86_64-linux-gnu.so
53ec558d8f6e1024d276552b3fe10a5387d492ffe6d516560b887f807bce08c1  /usr/lib/python3/dist-packages/numpy/random/_philox.cpython-310-x86_64-linux-gnu.so
f9e74a6c02603945e8e2166f9914a01701cae87dbe003eb075f14750eceaae48  /usr/lib/python3/dist-packages/numpy/random/_pickle.py
0be46f7866af166d4b875181a43663a6e23d5c8f89f41cff97940e021a2765a8  /usr/lib/python3/dist-packages/numpy/random/_sfc64.cpython-310-x86_64-linux-gnu.so
92910c6a06b44f19a7bb51cb3365bf3a3b182641a4e479b46628fd4cbffb54cc  /usr/lib/python3/dist-packages/numpy/random/bit_generator.cpython-310-x86_64-linux-gnu.so
9f41757c34ddb8a2d57d63bf9e0b0e3e151f2ba49b21cbe864c6953b368185cf  /usr/lib/python3/dist-packages/numpy/random/mtrand.cpython-310-x86_64-linux-gnu.so
f89c73ddd072eb0eb166095f2b8238bfb0a7baec6f1a63545e8e42ad55ba2314  /usr/lib/python3/dist-packages/numpy/version.py
1be778dfcbcfc7b9bf92ce5ef574ed337bbb2c344ee5d492ba489bba45a6c8f3  /usr/lib/python3/dist-packages/zope/__init__.py
48560945f0f48a364ceff93de6e4cd2e2779b5effce505e70258506be4c67dba  /usr/lib/python3.10/_collections_abc.py
71248216fb1cc2b9a0a1faa305daa8c680d9c637141cb2db283e407684209cab  /usr/lib/python3.10/_compat_pickle.py
3ad5d60627477a60939ee44fc1bb3a05dbe8fb52f0f75039b8f5d8f1a278b981  /usr/lib/python3.10/_compression.py
b9388bc1d6d12ed6be12da420ab1feca40f99c0e33ec315d92b1e01cb69b25bc  /usr/lib/python3.10/_sitebuiltins.py
49fb432325ef836f89caa60e50b152eb6f32b700ed71fedcd4d56815723f77ba  /usr/lib/python3.10/_weakrefset.py
c702f783a7e81f9c37a1d22095c05360b11916d144d2730ff735c36f879523c5  /usr/lib/python3.10/abc.py
2bacf018a141dd55b5ab20e4e2cc39ca7390b26f06948f8a8cb6edbedc292829  /usr/lib/python3.10/ast.py
6fff1906d502cc2308fa0987ce09b3ebe6e6ebfb53a119efdae92ad167a2d21f  /usr/lib/python3.10/base64.py
e5b2ff166f48a06e70ae831d8c9b47283fcd0c254306eee12d3dae9c55e11526  /usr/lib/python3.10/bisect.py
76ab3252924e71e859d7d90e8d3db13b6554975cfcac0fdadced4de7f8779330  /usr/lib/python3.10/bz2.py
166ffd0f0fe40631bb7adef898ebfe59c7fb9efeb25f635b0fd50b68e9353b6a  /usr/lib/python3.10/codecs.py
5d7b9d899fb1407a614cb2ade46b6d2400ba797634e9fed7d770fc4b7e372760  /usr/lib/python3.10/collections/__init__.py
9cb4208f99128a0489b6c8e6c61637617dd7d4250c59e065491957eda084dd10  /usr/lib/python3.10/collections/abc.py
87ad5c8954dd56fbbca04517bf87477ff4dce575170c7dd1281d7ef1f4214ac8  /usr/lib/python3.10/concurrent/__init__.py
ff1f05fa12bc54681fa90da6197d7b2aaa09545e92b2a407769412b99b8966f9  /usr/lib/python3.10/concurrent/futures/__init__.py
6fc621cca6d246a19d3474f0e8b33cf24aecd0d89c649e92e2786709b9e24408  /usr/lib/python3.10/concurrent/futures/_base.py
b06f8899881193efc72cfc3ebf2836dce4e668b3856ad35f4016616d643a519e  /usr/lib/python3.10/concurrent/futures/thread.py
2e17d45cf3da698c9752c58a668c8a03d0ce2280fdffd6e352794a38a94d9f07  /usr/lib/python3.10/contextlib.py
65cc0a30e07e9768ff97c78391985459a237083dce0c9086abfb879dc517420b  /usr/lib/python3.10/copyreg.py
9b99fa34cb2c454490337a62a9d91f5828c1a4f1ac22d94d94fffea34a2d612e  /usr/lib/python3.10/ctypes/__init__.py
4c9944875236d4227e8fd80ca0439417870ef387a532403393da91bf7ff67e16  /usr/lib/python3.10/ctypes/_endian.py
92cdb4ad1ed394924cf3b7eaa601541e38aef1df98b3841f5eca733b2c5097b8  /usr/lib/python3.10/datetime.py
67075458fb59ec9e0d6206440df6b2f31944fcb4c480b9f6fe202094bc455d1d  /usr/lib/python3.10/dis.py
05f07fc2a0fbd9a9cc92aa7567df84f343ebbb17fc676432e108e127d81913df  /usr/lib/python3.10/encodings/__init__.py
6fdcc49ba23a0203ae6cf28e608f8e6297d7c4d77d52e651db3cb49b9564c6d2  /usr/lib/python3.10/encodings/aliases.py
ba0cac060269583523ca9506473a755203037c57d466a11aa89a30a5f6756f3d  /usr/lib/python3.10/encodings/utf_8.py
59a62af0e129ae688f5549d6a273c51c5db80b534521f98dae2e4ceb485d9f75  /usr/lib/python3.10/enum.py
8a47ad23c243c6af0314bca4fc59b077035b6074f1915b6fc2b7c00864a7c16d  /usr/lib/python3.10/fnmatch.py
1604a69d2d60921502b375a8af0d662702abe625987b773637a34c09c76a8a25  /usr/lib/python3.10/functools.py
9d58ad64056a89f12258a62596c2073cd9e52b459dde152f710edc0cffcd865b  /usr/lib/python3.10/genericpath.py
9d56ebad0263a48ac94e0b2b7a3723625f2ff4dc7707d1156580e008d40bc790  /usr/lib/python3.10/hashlib.py
0351667ed3afd3310ebd353526824d6f6f34d641ef0a785552c6893b7f95fdf3  /usr/lib/python3.10/heapq.py
a4790b3cfd1b58875879621dbe8f4c0a30fb50a8582045b0d5c1a712afc8c36b  /usr/lib/python3.10/hmac.py
49ad4fdc8139026f7f3773e3f50f09207ff6bd8e92a2c382545525235448e525  /usr/lib/python3.10/importlib/__init__.py
e24fa90513d1fd6e10df30dc28044dfcad857b88161c79de10f7109c18227e8d  /usr/lib/python3.10/importlib/_abc.py
11125bbe628d2f82afdcd480c6454f6248f229d9caf6a8ac1e231c3402facaa1  /usr/lib/python3.10/importlib/_bootstrap.py
a5eaa30689fd793ca058fce597a4c8781c36e5bce4930e441f899494071d3989  /usr/lib/python3.10/importlib/_bootstrap_external.py
b7b47efe3d95ae817e0c61d852682ddf8b8ce95aaf36ae4cf333e145416baf18  /usr/lib/python3.10/importlib/machinery.py
de645b9f6d595f5e415d117f4d04ce77f144ce5ad2a6477659a9b5547d54b9dd  /usr/lib/python3.10/importlib/util.py
98cc184ae793fa1c45de2f28de2539f6d63bf7bec8338df580549f8263baa905  /usr/lib/python3.10/inspect.py
ee094fcf87d17a3a25816c663b67bd8797dccc3eebabad5a23f6da162146a0a8  /usr/lib/python3.10/io.py
b2dc2c1f2bf13ca8b54a1f69b43a7dd20b81d8ef97bd1a5af717b18bc5cd0a1b  /usr/lib/python3.10/ipaddress.py
d5d41e2c29049515d295d81a6d40b4890fbec8d8482cfb401630f8ef2f77e4d5  /usr/lib/python3.10/json/__init__.py
9f02654649816145bc76f8c210a5fe3ba1de142d4d97a1c93105732e747c285b  /usr/lib/python3.10/json/decoder.py
06b881b824f71e95d72af4ab865de4c35553e791b6d959a125caac61401cc350  /usr/lib/python3.10/json/encoder.py
8604d9d03786d0d509abb49e9f069337278ea988c244069ae8ca2c89acc2cb08  /usr/lib/python3.10/json/scanner.py
afbe73afb68d32fa998e5ff3d081090deec457152470f5331cc2bd430a0e9d2a  /usr/lib/python3.10/keyword.py
116f29b403c616aad7d2b979c95b099ccbd20ffb97a186fea510138f8c3475e6  /usr/lib/python3.10/lib-dynload/_bz2.cpython-310-x86_64-linux-gnu.so
8aa307469f887260eeae668e32e30ead2c99adf55f13d290f1075ed61fdca174  /usr/lib/python3.10/lib-dynload/_ctypes.cpython-310-x86_64-linux-gnu.so
7252c9e414731145d4dd2ccd794293491c5532e8582200a6476b281c239cb391  /usr/lib/python3.10/lib-dynload/_hashlib.cpython-310-x86_64-linux-gnu.so
c00c251a75c58e4934b82042257fd2b1403f2a878b52797ae4b075cd0ef3d939  /usr/lib/python3.10/lib-dynload/_json.cpython-310-x86_64-linux-gnu.so
8d985f52e9d177ddbad3bef320a3b3217e436863b049e67257670d33e4f454e5  /usr/lib/python3.10/lib-dynload/_lzma.cpython-310-x86_64-linux-gnu.so
6a113aa996d2996db3f21e7b6d1edc7e7e4645ee481f7844f9fb08364a09b9ae  /usr/lib/python3.10/lib-dynload/_opcode.cpython-310-x86_64-linux-gnu.so
2453bc224f133165f6baeb72123738e8fd2b4a1606408e9269820ff04cdc384f  /usr/lib/python3.10/lib-dynload/_queue.cpython-310-x86_64-linux-gnu.so
e814839fc75010db274ae034f45b0fff7e529ccb702319048545fef84c2045b7  /usr/lib/python3.10/linecache.py
9069cd43c7a8aa8170b654b1ee21e0d35c15baebfb61e49ecb490df968dce07e  /usr/lib/python3.10/logging/__init__.py
58fb9d2fdc8a8af7b25e218f17ea3b51bdfa53bdf40f440ab33c605974ca5c2e  /usr/lib/python3.10/lzma.py
db35d89f9729091b0f518e155e041cc9f1001da7563efa2724cb0f9ddb1845f7  /usr/lib/python3.10/ntpath.py
6d70991643a109e9c99e94d6ea2734a995fa8e89114a70ea09737413fa9ae292  /usr/lib/python3.10/numbers.py
042223e56632d8ff283e63e190e0496f9af6945f0d6dfb692ac9d129aabc85dc  /usr/lib/python3.10/opcode.py
fd931e2bf493ddd239208b0c0a2249324602b48aabc984c85b7d8dcc4d99a17d  /usr/lib/python3.10/operator.py
70e420e105d021d5ba2ec4d8a9b2131561db6d93e800e8580ddeb86cbd6959c3  /usr/lib/python3.10/os.py
936f14a3ecc4ac5e896e4d673666d76b25a9d581f3b4c8d8d424e830fda2a69b  /usr/lib/python3.10/pathlib.py
f29792b7bad19b9b7a6096aae01e9a6a0a3ec28029576af74efc530ee331c412  /usr/lib/python3.10/pickle.py
7dfc78c916cdc7f7d976308e3bcfbc93989e0dc3d7cd515d2d3a31d006bb4d31  /usr/lib/python3.10/platform.py
b7fe3db38f32ea2cf16945b6e7d0c09265e0f73306387cc3d53c3f53aea92959  /usr/lib/python3.10/posixpath.py
f6c37fc37cd7440979f7d22d40ee818fa3b714c573610c08fa52911d541193f0  /usr/lib/python3.10/queue.py
ce80a2471965e64ae93caea14490f16850432e65dce87f15edfe25b6f562f8d1  /usr/lib/python3.10/random.py
018b1a2c70e8ef537cc328d1026afdeca5839392ce47235a7b8d22e1b788cdc7  /usr/lib/python3.10/re.py
dc786fbc528e10bc6ea3c1fa84e4178e85c4f3c9b937a4b191546aec317e9cb9  /usr/lib/python3.10/reprlib.py
695195792d0f738bbdcd22ab0493e787d7a167adb1ac453b2b400ce4ebf66842  /usr/lib/python3.10/secrets.py
b16e673c110fd6a362414308ef73ffc3c15125c87361333b309791735931040d  /usr/lib/python3.10/selectors.py
d96cf3b8b17c717f14dc67643cc8ad0943fb4b960d3e32981b2991613d39dde9  /usr/lib/python3.10/shutil.py
6ae9e49fe09b607bc161fc80067de9763aa48f523567a34992f00be06057f00a  /usr/lib/python3.10/signal.py
65c45a60fad444d6cca1a42302fc74df15ad8ead399774de8638a578c1e0b95d  /usr/lib/python3.10/site.py
43d81125d92376b1a69d53a71126a041cc9a18d8080e92dea0a2ae23be138b1e  /usr/lib/python3.10/sitecustomize.py
800f4c7df096e10336cd54f1aa6382721d6fcb974669463fe67f7a9189e52407  /usr/lib/python3.10/sre_compile.py
6d5f1ff40e42f4be9b98899b58684dffcdb9c0ef1b3b942c17a3fcafc0bbcdc1  /usr/lib/python3.10/sre_constants.py
dad10892e970f3b9d0ad874d893edde31c0303e39ea5e2678935129e29128c2f  /usr/lib/python3.10/sre_parse.py
052af0327eae6941b69b05c088b3e748f79995635f80ac4cc7125eb333eb4c77  /usr/lib/python3.10/stat.py
bc57c407a8397ee2bea8683d0ce0a563a060c74c785ff36fc6555d66a9c7a566  /usr/lib/python3.10/string.py
9c231f9497caf513a22dee8f790b07f969b0e45854a0bdd6dd84b492e08c2856  /usr/lib/python3.10/struct.py
53bb0d0780e166ef4ae94f3b2a817a8aae49a84d899db1f4c31f933d429057d6  /usr/lib/python3.10/subprocess.py
e9b05d1a93f70cbbccd254fc0997abaabc992925477b21202661401d7fd1dd41  /usr/lib/python3.10/sysconfig.py
e1541a31ac906294f915cadd0d780e1e5b256dc1897b560cdaf3fbf46d104cf0  /usr/lib/python3.10/textwrap.py
a21926e636bec8c2e5579f3e79cce144c36379ef93c4596252af29970983553d  /usr/lib/python3.10/threading.py
2cabb6a81cafa84b475fc852c20b6bad45955ec0f88063720a831495215f776b  /usr/lib/python3.10/token.py
b76fe3cc91541b872f16a879db6c9ff44c7ba4c2df366d40a3a211948edafba5  /usr/lib/python3.10/tokenize.py
5297dd527101c24fb7665a64fc4770a108a3e410ca2a77f82b1285c3aad29c42  /usr/lib/python3.10/traceback.py
5e6c3b3380332249908d7907bc4c1102c0bf14076248c8244d03314f6b2e2078  /usr/lib/python3.10/types.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  /usr/lib/python3.10/urllib/__init__.py
182c08612deeb0c00861e2cca2ead81d365f43ae34382564cadc7d41d06917ab  /usr/lib/python3.10/urllib/parse.py
b8e7748e4c67eb65cea5d3b3bd888d245771c0ebe63117f747189a55a9b622db  /usr/lib/python3.10/warnings.py
dd8e03473ee5667c1a2caa43ede07797652bcb4035fabb60d60af10bb23a0886  /usr/lib/python3.10/weakref.py
485f81ce513c9e65e416981e58d62a8e79804bf91dd8aa440ca102ebaede5798  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/HEADER.json
3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/LEDGER.jsonl
a4d703562490b9822784a349942fc78afb4d67994962988ef359f3211eaa6254  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/READBACK.json
d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790  /var/tmp/thsxw_mtr_womd07_139_20261210/production/formal/RUN_IDENTITY.json
dcf9b2bbdc24734f3caf59d3fb0b4af67af6ca3c91a6fa704eb7bf69b1a363d6  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/HEADER.json
73c0518d361d7095cdf9c6291888ef680fc2e0b64e73c98f47c552a537118a0f  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/LEDGER.jsonl
24391143ae625786554837526a2858c53e6a1842a8ae6ebf5a5814e682a5913c  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/READBACK.json
f22fa81fee0e3a5e7f115bbb3651571b60c8056d89c5cb22bed73f9d2fc44194  /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate/RUN_IDENTITY.json
d02f57099d30aa57d5f7d9c672601778e8837b43fb86c34cd7387b6db5d11ee8  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/HEADER.json
0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/LEDGER.jsonl
e12d4d93b8e07c1a8271c577c73305d8bfa2185e2c7cfdf51ac39e7549cabcf5  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/READBACK.json
4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce  /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal/RUN_IDENTITY.json
1337c1342b76a2ab4e3b00c6422433114bb81b4e14d829dcc2ccd77137c09eff  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/HEADER.json
b8bd66330d5c7ef5baa6322dd32e3de45f7bd7b33961bf88fc0e1825ffcd9177  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/LEDGER.jsonl
005ccce3e48b1466210c5e081f9caa979b40e748f0e437d7db3fc0ad0c1d1e83  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/READBACK.json
96877d12e9cf8ca5eae8a3af26bea7b6ced18740d8967c2637adaa1ad271716d  /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate/RUN_IDENTITY.json
da0775179b0d173ce31f1ae820de14fd31787cd120d9cfb681673d8ed583cda9  /home/thsxw/cl1244_mtr_pair_v1/roots07.json
dd3b16885e0aa0f41f8dd531eca63ca33f4d8868189307f63236ba2a10b1c6dc  /home/thsxw/cl1244_mtr_pair_v1/roots08.json
END54
sha256sum -c - <<'EOF'
798994fd40e182d3f1e357e0eb308b1b8f3aea75118ca173a9fcd157960482e3  run.sh
db6f084af1d58d95b9a29f0205a7eafbdbcb47e108e6415102c7d3dd4b7b7e28  audit.py
5bfaa1894bf1618c5c356836cfdb2b2b08df5c944f2d5a814fd02cfed7901e15  inputs.sha256
EOF
sha256sum -c inputs.sha256 --quiet
tmux new-session -d -s cl1254cpu -c /home/thsxw/cl1254_mtr139 '/bin/bash run.sh > audit.log 2>&1'
date -Is
