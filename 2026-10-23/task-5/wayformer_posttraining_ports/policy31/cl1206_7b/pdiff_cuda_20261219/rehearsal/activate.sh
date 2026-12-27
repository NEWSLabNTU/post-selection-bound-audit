nvidia-smi
set -euo pipefail
umask 077
ulimit -c 0
builtin printf '%s' '{"code":[["cl449/__init__.py","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],["cl449/codefiles.py","b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990"],["cl449/receipt.py","3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef"],["cl449/wire.py","47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913"],["cl449/supervisor.py","9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8"],["cl449/worker.py","15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"],["cl449/realbind.py","6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f"],["cl449/inputs.py","9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9"],["cl449/truth.py","1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc"],["cl449/fitcore.py","90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5"],["cl449/pdiff.py","c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957"],["cl449/seal.py","2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f"],["frozen/cl259/cl240_core.py","bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e"],["frozen/cl259/cl243_core.py","5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8"],["frozen/cl259/cl244_core.py","97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c"],["frozen/cl259/cl245_core.py","d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb"],["frozen/cl259/cl247_core.py","4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db"],["frozen/cl259/cl248_core.py","2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de"],["frozen/cl259/cl253_core.py","e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2"],["frozen/cl259/cl259_core.py","1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68"],["frozen/cl162v12/cl162/__init__.py","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],["frozen/cl162v12/cl162/core.py","9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a"],["frozen/cl162v12/cl162/features_v1.py","7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af"],["frozen/cl131/cl131/__init__.py","989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"],["frozen/cl131/cl131/cache_build.py","b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3"],["frozen/cl131/cl131/common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],["frozen/cl131/cl131/invariants.py","d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0"],["frozen/cl131/cl131/ledger.py","45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"],["frozen/cl131/cl131/lw_report.py","a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4"],["frozen/cl131/cl131/model_adapter.py","24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"],["frozen/cl131/cl131/native_rows.py","a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"],["frozen/cl131/cl131/predictor_quality.py","e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e"],["frozen/cl131/cl131/scoring.py","3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"],["frozen/cl131/cl131/semantics.py","ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"],["frozen/cl131/cl131/speed.py","795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2"],["frozen/wfledger/wfledger/__init__.py","1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782"],["frozen/wfledger/wfledger/adapter.py","21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"],["frozen/wfledger/wfledger/history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],["frozen/wfledger/wfledger/ledger.py","8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"],["frozen/wfledger/wfledger/storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],["frozen/scorer/ego_scorer.py","2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"],["frozen/scorer/reference_predictors.py","c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb"],["launch/blindfit_launch.sh","6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35"]],"files":[["series.py","53d8b7225f732447d11c7d0f63db7a2eb6593a177ef5a0386d661b271f693159"],["compare.py","69cf5add2f5bd6ce04aae9ddfb20ea9c7c36510bec59bdfe4aff558cb1082359"],["20261006.json","a98146c670074a9db478914387f8f659c93b18604cec318e07f272a9193333db"]],"gpu_name":"NVIDIA GeForce RTX 5090","inputs":[[20261006,"features_manifest","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/MANIFEST.json","47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267"],[20261006,"folds_csv","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv","7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf"],[20261006,"ledger_header","/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal/HEADER.json","147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b"],[20261006,"ledger_index","/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal/INDEX.json","0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95"],[20261006,"cache_index","/home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json","7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d"],[20261006,"eval_window_list","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb"],[20261006,"feature/eval_windows.csv","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb"],[20261006,"feature/windows_index.csv","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/windows_index.csv","a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127"],[20261006,"feature/index_oi.npy","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/index_oi.npy","ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312"],[20261006,"feature/hcv_m_o.npy","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/hcv_m_o.npy","6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db"],[20261006,"feature/hcv_m_i.npy","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/hcv_m_i.npy","4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6"],[20261006,"feature/x_o.npy","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/x_o.npy","c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4"],[20261006,"feature/columns_v1_0.csv","/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/columns_v1_0.csv","576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a"]],"manifest":"1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8","need_free_mib":7449,"old_public":["/home/thsxw/cl788/cl1273_standin/20261006/public/standin1273_20261006/RECEIPT.json","1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f"],"packages":[["aiohappyeyeballs","2.7.1","aiohappyeyeballs-2.7.1.dist-info","7442e0d54b959311e093107d09a824f00af39403f600af13e6305a67f58433c2","e68d1bf48aec9dcc2767343dedec25e12860085cba180e10bc3d3bdd031602ba"],["aiohttp","3.14.5","aiohttp-3.14.5.dist-info","d33e5527bebc023b413f5fbba86f8f8b90c65e816d669a385df90011ab4398cd","50b29a2268649f7ce5b22c0a41b60896d246fee58e2a74b468f66848e469834c"],["aiosignal","1.4.0","aiosignal-1.4.0.dist-info","2de89cdfb08b7835526d5267bcb32b513e18987454ae0512872e7ccbc5e84310","09247ef1da8bc696728d47130e702e4307f6f7d101d6c485bff9f3a71ce7008d"],["annotated-types","0.8.0","annotated_types-0.8.0.dist-info","fdba84175c23174fbc72dbed163264690ba87561491166e4b48ab39b5c8eb0ff","614985b278f601b8ef863f82783b991cc3ada4b89f592eb71c7c48c5f2ef2298"],["antlr4-python3-runtime","4.9.3","antlr4_python3_runtime-4.9.3.dist-info","2d0fbcecae0b7107ad86224f5bb17e14e77d5010a6280e150122c38b6aefbee6","bf325e5155318385a2fcc4680742da710bbadf13a3d1c0979a98b3487980f261"],["anyio","4.15.1","anyio-4.15.1.dist-info","3a121514543f9b0528c746a0e31fba1da972caae4a4d57684b59fae48444059a","043aecb571af7189e8a6c528f5d8e32545f1b2cdfaaf761d51e6d5b67ea3ca81"],["argcomplete","3.7.2","argcomplete-3.7.2.dist-info","b2482efb1bc09d0bfa55e3fce98c4802fae16517b6cddccfd05f96222ceab6c5","4026c68df050b923c0ac92bbbbd34248b341daeeedfc3d3f234979667f4e958a"],["asttokens","3.0.2","asttokens-3.0.2.dist-info","de2c982667430a607ba85113698c7666483e755970da57768d0568ed9d3873e1","8b3567b29654e6e9a60ab50fde2c317899152790acadaab7868a708bf931c3d3"],["async-timeout","5.0.1","async_timeout-5.0.1.dist-info","bb94535e2816ef310a86518cfb88e94069189cc1b3574e0cc5983200413cfe95","4550cd1083d820124a3ec8d38490da2915f587bf7ee1061036e04b4973c8b54f"],["attrs","26.1.0","attrs-26.1.0.dist-info","54341b8c2856b0fced870ed87fc7b2e782e7707f8e6cd09a090a34c98413e16b","4cd40e690f23bf37cbcad34efd6758e062df1df07c86833f7e3ce95bf1fa38cc"],["av","17.1.0","av-17.1.0.dist-info","fcf53f5ca9cf6d41857d577457b8647b45e7c4b577c0325008f3c7d0574c191f","89c2df8ac110b9ecb42c2e8958fbb6e9ddcfe7a94c5d7dcc27775f43c742c410"],["av2","0.3.6","av2-0.3.6.dist-info","13c0f8a623d72620931b9cf38a6afd2fd1d06ad5520e390a9f9bf003c40ecc58","d8bef009ebaae132906662c7e6dd9ef12c723a2383a91514883ad44e10bb1555"],["certifi","2026.7.22","certifi-2026.7.22.dist-info","9ada6a943d4067c8dab8f4a56522b710502405492907915403d3d57f9b168908","ef5af1638fbb23676ac3c5777dfcfc2cd9c348fe4172ed5ba3d277655b248090"],["charset-normalizer","3.5.2","charset_normalizer-3.5.2.dist-info","00e43bf88c44f061915998772c346019f192471a354e5624be91ed7a3e396c60","89ce6362bb7be88558f4be99a98f5d1b4da93d19cd0323e5ee0bac05cf883dfb"],["click","8.5.0","click-8.5.0.dist-info","b2a4964cb72ab96f61b555b008fa6ca2ea2dada048d7158bc432dcf220ac1875","e87bce0bd194de70dfb8e708e0a6b0483009f25611804eaf87bfeb63e6c20501"],["click-plugins","1.1.1.2","click_plugins-1.1.1.2.dist-info","fc3f961b3102feb4356f95b278d0c5fec52ec5a60cf03c29393f5cc00df21b96","c80a7c96f421277fd4e9db73a74cdf875f35aa7b58b484412ecfbf327e4a3c6c"],["cligj","0.7.2","cligj-0.7.2.dist-info","9889ff112db582d001fcc2341c32556ba8c9af05c1587721d0a68c897b1eacce","d0ceef78b49b08d255179ee3b796a1e384b8ddabe38d3bbdc2e0c2e6aafdd6d4"],["cloudpickle","3.1.2","cloudpickle-3.1.2.dist-info","eba18f2bbc071b32144ab944c5e1a9097ef52ac22918af568dd7ea814199130f","3d0263bfe9ee4f23b244bdcaff73acbe7a1957ebf82743b6ae42693adc48d721"],["colorlog","6.12.0","colorlog-6.12.0.dist-info","a33f220a060abe7d4e498c8583eae08e52a6178186401d95cbed62a0c6c835b0","47710c536b6c8a8eb074a08923a881e2ba76437ff633151675466c315c5c07b6"],["contourpy","1.3.2","contourpy-1.3.2.dist-info","084bc0c7c2c9f3dd30b251dddfcccdd19971b76cbe369689f4245ecadb510eaf","0d860f7cb8af8e85005c209499e0ca25da8515b4b67915ee8b88b8852c316c08"],["cuda-bindings","12.9.7","cuda_bindings-12.9.7.dist-info","7e08988dce6be903a9c9c8e35014e209a9cb89716b33285e751acb225eba8c01","263ab7ff9325afd2b2bc749313477d12de9b3514981b77cbd7d0fd5dfcfcc3fe"],["cuda-pathfinder","1.6.0","cuda_pathfinder-1.6.0.dist-info","cf0c92be91859fe66b05505070c88e844a38d2d18257a6bf5fda50054be86f23","0b224d8df48997cd2d336dbf9debc7a7afa000cc242e1555c5c90ac654cccb7f"],["cuda-toolkit","12.8.1","cuda_toolkit-12.8.1.dist-info","8a25fcbb2bcc51414f8968aaed9e27253a34814c5ef5067fb062169667eaddc6","e91c046f5f28312b1c9e1a22807800ac05f5c8e1738b0e02b680539249e6650b"],["cycler","0.12.1","cycler-0.12.1.dist-info","cc7e94d56e5f6d77f3fc63948b54dccb481f6970595ee8ab6eda43d868e22261","23289e19b76f1e01394227696e6af2b6cd1ce79e89731209bf9195148b18ed36"],["decorator","5.3.1","decorator-5.3.1.dist-info","e88d544eaad85db227ad1370df7734722ff7502ce0d22c7b89fe87c3df5d8dae","2133792485403bbd739e1db5960228bedbcde6d00c0acc052b27f39dbae5b5c4"],["dependency-groups","1.3.2","dependency_groups-1.3.2.dist-info","c80cdb582a8df1677ac01a406f54a03e551884861978691960eeeddd982daa51","651630ffb57ebfa33e31c7a25f52dbd5f1d34703424b9493d761e89a699f6737"],["distlib","0.4.3","distlib-0.4.3.dist-info","f5266404308f4e16e0040dcc2678adbfa1a68b2aa02fc8b509727c5279353392","6c988f8c23faa0ef8734f6863b32976d65f5851333161e8a8df3d80fc57e080d"],["easydict","1.13","easydict-1.13.dist-info","08795473c671eb65b22c4ed47ba3484d75ee2322dda2875e24edbcc5ab613cda","60fae9c1fdf48a3cc9001b20e83fa05488236559a740f87f1a0801da26da9416"],["einops","0.8.2","einops-0.8.2.dist-info","408ba972607236299a836ce7c72e5c0134e61915951c45f24104409d5cc69e23","0bd65db043688a44f4a29608c1cba521c932f7ff76f238bbd869441e15012653"],["exceptiongroup","1.3.1","exceptiongroup-1.3.1.dist-info","669a02cf632e1e4e1896c7b3680be256683aea53e11a0ed823c90501030dd746","81984a523a2f7a522ad12bea784a8bb85edec0805ebbd0fb4e350169a36dd802"],["executing","2.3.0","executing-2.3.0.dist-info","8c98302fad49cb89453012a1e5b5538c679387be4954770a4fdb4fa7c22f9ebd","d619489e8b06a0bcd934e4dae17fe86bd651b2aea0b3a4d2964221fd66c55db0"],["Farama-Notifications","0.0.6","farama_notifications-0.0.6.dist-info","9127d3c729f8ec68bfcc97895579e9d7f5ef1528036ee2f0ced32691a79892c8","aa6a96a09328edb70604a65fca1b2d0b0d444c26801e5cf36f325662835c199c"],["filelock","3.32.3","filelock-3.32.3.dist-info","6a979fa0763c35d8fc614ebca027de9f665fbfc4a9bf3e8214cb633e3ef7fc06","2d80f43bd905689145c00b3133bc95895d654ced70a96a1802e9237e0d66599f"],["fiona","1.10.1","fiona-1.10.1.dist-info","9f9a577fb3b85f53e824d68cafe42fe1c78d18c8040a1a892340f2b8c016663b","23d04b26434c18d1d3b4fe5254e8edfe463f07ab1d75518ced8b05764d87c05b"],["fonttools","4.65.0","fonttools-4.65.0.dist-info","a609f5084d77e4481670b9dd2085f555cac4dd3b31ee99c2488fd774e97acaa0","767c772df5fec424631e48baa13cfa55498f4d7be9b41d1071b34bf52cc28fa8"],["frozenlist","1.8.0","frozenlist-1.8.0.dist-info","8193601ecc4390e165624942bb81fb2b8471dcd60cdb8ce638a38a9f077dd720","946c22dc9f7e2c76f2d698f00a4306dbe49a820e2b3f1a0e22fe5286cbec35f1"],["fsspec","2026.7.0","fsspec-2026.7.0.dist-info","eda3028cbb124322c8d7cd103470d6bbfbc0018d85393a970076df503bd16803","88b1657585de14e3bb82aa5278aa9595b30aa4ca74ead073d8950615c808099d"],["geopandas","0.14.4","geopandas-0.14.4.dist-info","668c3b079aface6d8c3be0bf016dccdfd9197989af44e6e117e0e2fc089fe922","84bfcfd57b82c8b7b450757a1eb9bf1d5be1b975c9e730c5725727116972aaee"],["googleapis-common-protos","1.75.5","googleapis_common_protos-1.75.5.dist-info","7adb3954af3a3c26085a59a53def67f6385c6d13a4a9c700964343398d48ae8b","972d4190abd8f2109a51aa590721a3d499a36b49b013e213466ba04f508e3736"],["gymnasium","1.4.0","gymnasium-1.4.0.dist-info","5aa2c6ba1936beac1a31ee71ea91728a21d09fb981c53eeb5a8e088b325fdb09","0298da13dd405e80fe6330dda41c56b397d99a3803b82be51a729d12b8386486"],["h11","0.16.0","h11-0.16.0.dist-info","fb9ce0853bf149aa7cbe868c1c128e8408ae933145e032b102d384759fd7a4ed","28f326098ac09fcba79b8f180f96087c841fe2456215cb7b872a9c7d5cd19d64"],["h5py","3.16.0","h5py-3.16.0.dist-info","72dc04c8d88656b24fc9e34a63c83a5a77322d71dce767e647777c956f95b93e","e461fcf7eb9fee6242205f9225cc178455a0212d1c0cb8f997f7eebf8cd9695e"],["hf-xet","1.7.0","hf_xet-1.7.0.dist-info","a34bca3263dc3a4b2ac000f56d28053ec441bb33686ab60db7970eaa535cd70d","05975b1239f188bb418539f178ef68a693ea6824f20c30583a02eea94faf650a"],["httpcore2","2.13.1","httpcore2-2.13.1.dist-info","c304583bf2b028df089f52661fbf812eb44f815a6def5e40cd4c9f4729c715c0","37a0ea0674e98b7c3a1f99c17d9bb5457de27a0f93c8b6560c9d17d525139abb"],["httpx2","2.13.1","httpx2-2.13.1.dist-info","479e638303e17090f3c86ce0e785c74d84d5270798b77e74c863a7a07dfd5119","b75b03a003b5593e000907cf7239fcc3f688b8f17db4ecff883d11221ea988fc"],["huggingface_hub","2.2.0","huggingface_hub-2.2.0.dist-info","bc5bbadbf9063bc2303776de4033e16f21eb0add387187db5f53d9f1a5e275ec","fec7fc2879fa91b7cbf7a21b1434087215d62869b2bc69fb59654c328d9a3d14"],["humanize","4.16.0","humanize-4.16.0.dist-info","3af92917d5a29af1400bd5c199bc6ff254743c61b782407b38c7c9ec44d8ce09","2b76d8fcee2af353edfada9ee319e4b76a4d280d99bfb04f0f9b6bf6ba64aa90"],["hydra-core","1.3.7","hydra_core-1.3.7.dist-info","a44abf42b8ab216862c013b930097b04d524d0fc03ee6838eee231973f66a358","4cfccd8210edb3ae4cce8f88a9216bd2829f7e5b53db2fa6e5840cc5d1acf8a9"],["idna","3.20","idna-3.20.dist-info","507cd570587a168b0e458c08e40a1c72e5a4915ae98c5fed28c1303cf44f8531","dbd8c14c1e4ca1e0c9824a6dbc7cbbf78884f38eb52d91148cd3025f671e4b85"],["ipython","8.39.0","ipython-8.39.0.dist-info","8c11ef2a4f01579de400b58d3c1f3f860eae6df62fe0f0c315379246e8cf170d","91f8aad15630af8a0972e7e1365d7b3ea2ea64147a80142b544c1874080cd3aa"],["jedi","0.20.1","jedi-0.20.1.dist-info","8bcbba8d4f6cf5dc41c81f82c14e3d96a498bc573a6e91047541b565683e5b94","b9450ab995663c682c807066e067a2f4c176de4754901c61c95ba9144291516a"],["Jinja2","3.1.6","jinja2-3.1.6.dist-info","9b5a86efc4f4a4d9fce05c6586c1d7d36358add798cfd99135247a2e4908ab09","68c5548fb67c4132a13898d9b31ec50c6bea2abdd915d921f214355c3a6499c8"],["joblib","1.6.0","joblib-1.6.0.dist-info","9a2d310f19e38cff06d9d87c0558ddae0278790d695e2752e2a83a2e9788e6ef","c5fd6509906c5795fd6724d97bc1709d1f266b78aff92c0156d6cf5ad7c045e3"],["kiwisolver","1.5.1","kiwisolver-1.5.1.dist-info","392d964303ba7cdf8cd67c2f9cadc4ea97fc0531f7a9ea40e91adaaffc8bf59b","f07b7b6c0c9c2a624c8a31f931e16712f2cf3490e7dfd51643d68e9d42d4b2c9"],["kornia","0.8.2","kornia-0.8.2.dist-info","0885d1598d01dca52709f9812d785cf35bd5e327d457f28665e04cddd85cdc25","5ba80dab3b4357a292aaab93f3d6db4b7a3dd27f9c4d52a7287ec6fec900322c"],["kornia_rs","0.2.0","kornia_rs-0.2.0.dist-info","280030d9d7d5b61bd1dc4cd36aeb829851fc9830add8807b785db3a6c630037e","73598e35c87932c8a5cde3d7de1c06214a9c4fa6be7d919f1b76b14fac968d93"],["lightning-utilities","0.15.3","lightning_utilities-0.15.3.dist-info","ed28d1e80e34ddf74660a64141a1c775b199398d02f122a71b4783240c371429","ac702eed93d1de9bc66702a71930d833bfe44b59d6a318025e752e28bbaf1e26"],["llvmlite","0.50.0","llvmlite-0.50.0.dist-info","972b52b56feceb88bfaf567e8408887ca6e48b721ef8bd97da3538c92614242e","8f1269fc707c42d99b010322f95da3fc46a9ad3c542080fa0bc6d9deab6a9c05"],["lxml","6.1.3","lxml-6.1.3.dist-info","20549404ef7c101f46fc29916a89d2b3a08bb9d0b37527ae103e21920ef9f57e","aad89f8107bc74045b86c9b7f7c0984196102520dd7faed5e4e45693b7c315ef"],["markdown-it-py","4.2.0","markdown_it_py-4.2.0.dist-info","f1d078518a760556f92eca7b2b52bc904ea8ac5cd61bbac19d932ab84e1d6e6a","72c36ff516755443b1ecb61e17b2567a990230b49a504b0eb0c42d5f82448a9c"],["MarkupSafe","3.0.3","markupsafe-3.0.3.dist-info","e4b9ef2a396d23539ec5695a589216366d63053a5f3971325a8fa6881f49c91f","12b4cc61a7fa288cf7667ee3f213786d9619db57fb33ff6f934afbcb5c12ec81"],["matplotlib","3.10.9","matplotlib-3.10.9.dist-info","c2bebd3b8fcf7f7f1e641ef8009dca19dc0179ac9c57642f0ba5fd03e4def1fc","bea8a4672bbe4f26b7a4fe5bc5e5023a08c4fb7069cc951f39eef26a403c7ea6"],["matplotlib-inline","0.2.2","matplotlib_inline-0.2.2.dist-info","30dea88f28cd3aa083b1975b7517e319e54d283e6cbc8c4c12408f1e1ab6c746","fedb3d587ec2d3fa4b0a81fd5353df697d2534c8ee714dbf050009afc60bcab7"],["mdurl","0.1.2","mdurl-0.1.2.dist-info","ac75482cb541d9fb7b1aeb97099113d3bf4a81618a25f5361b7434921ea7b484","b53b29d48f499367053fda3c81e7ce27d2558380ebbf83e66023b02eb7ddd25d"],["mediapy","1.2.7","mediapy-1.2.7.dist-info","b9d92cb16a65f57ad30d5590b80de078242f568dfab630371fcca7bf2480a2e9","4ac328c143d8f9abb1c9f1621881d4fbf7bfa7a0772c2e2cac5a11b90bcca915"],["metadrive-simulator","0.4.3","metadrive_simulator-0.4.3.dist-info","8ffd7a39774aa0f73aaa8a2788eccfaae32e69e003b2a73fa4c5b80065825032","565e3aeda2d55dccdbe2979cefece21b1fe2fe0b25e7513dd69a8475b5e79a02"],["mpmath","1.3.0","mpmath-1.3.0.dist-info","205c72eaa5058bc221713222d6533b28218df8104321e6fb945137b639a06527","44b66ea444b9c0d19ae94815d356bf047ae6b680c19268b5c265687cd6a81406"],["multidict","7.1.0","multidict-7.1.0.dist-info","69af9a61bc60da9d0f3fe778eb039822b64cacdfb6404dadcb120e303d542194","fe2db435bc86c7e62a42cc1f5b0c0650ba4fd1b05a420413f14085f8a3730e62"],["networkx","3.4.2","networkx-3.4.2.dist-info","441c9c9d2aeac36e6e07f100f389b7b266d885482602bdda189ea2463353299f","2e5265dda876ef3c44fefa9e9553499bc564c89a16c95e38bdaf9babc556d1d7"],["nox","2026.8.17","nox-2026.8.17.dist-info","8852c851ab99d8ca7ae6b00f9fbdfc266383d2e1e9816367b97ecdbbc713c629","7730add0666f96f3d742ae8df5cbe1a168ddcd6135149bc3c64b8ad3efa13780"],["numba","0.68.0","numba-0.68.0.dist-info","948e017f3b9041fba3f22038b223eb67fb9a189142553174c3bb3b285ecc3fc1","b3bbd7c095b9d0b410d778176e2824ea5be21e982e63e8d4fc7c8fdb82f98df7"],["numpy","2.2.6","numpy-2.2.6.dist-info","f442b742aa1b061f8cc276ceaf277dd0088ca1fad8204378df66c584534dba79","22d648f53848429464ca643b40d73b49a920d47876fc77c395d4dca4e834904a"],["nvidia-cublas-cu12","12.8.4.1","nvidia_cublas_cu12-12.8.4.1.dist-info","4ec4f3c03688c2b9798c8283891889924c912d9f10249ea738d49a8b059b4992","310556f1c2c31ec517d4b049eaf12374081d1c52c8ef4d8eceab2aaf1edff2df"],["nvidia-cuda-cupti-cu12","12.8.90","nvidia_cuda_cupti_cu12-12.8.90.dist-info","eee5867e3555171204aea4c25670dec828740846bed8417005f634eba1613ec4","6df7fa2fcdfa046eb952f3f8c172f524b2e19a654ec037da3dbb32e93d9671d1"],["nvidia-cuda-nvrtc-cu12","12.8.93","nvidia_cuda_nvrtc_cu12-12.8.93.dist-info","77c610ac1e6e27a1d070abb956a608cd09fe929973932a715152254e25896bd4","376458a22054b4a36e110dfab570df4bc658c037a2fb47184bdc4dff7ab90d23"],["nvidia-cuda-runtime-cu12","12.8.90","nvidia_cuda_runtime_cu12-12.8.90.dist-info","ba1368540d79d023f71652b7379b842f43cbfa320d75ce338b7b1e0fc741e8fa","00431338ea983d4be2f46f9fd29cec2fd9bfa39553933ca59fd37192e7d0f82f"],["nvidia-cudnn-cu12","9.19.0.56","nvidia_cudnn_cu12-9.19.0.56.dist-info","9daa20b61a743c551003c62b7528bf3f3038cafd555b1cdd241ceac24c6d8ce5","6906fd82893c5191eb22d607154a5da6eee5c8eee6976f79fac4ea0aa1c4f64d"],["nvidia-cufft-cu12","11.3.3.83","nvidia_cufft_cu12-11.3.3.83.dist-info","03af0be1f3d62e90bd7d544eaa2cf815cd0738aaeb55af896b5731c9fc0ba375","ed11d2273b98e3897dc87ae88fcd7a0661b8a4c96529b93a5d22799fd4898de5"],["nvidia-cufile-cu12","1.13.1.3","nvidia_cufile_cu12-1.13.1.3.dist-info","e6c35c5f837625a9262dae1e75ecf5b1a1d497143e05d7f3db467c8825a76368","df713a26389a8052d17fee3c1521563e060b24a037983b3889fff54f906ef288"],["nvidia-curand-cu12","10.3.9.90","nvidia_curand_cu12-10.3.9.90.dist-info","f6fe4f221e481bc11d8cb35de6dd681b37ac561b6ddb811941cd6b9aebe2ed74","7d4df14884c3de2ec922c546d995cee62f9a0e5225b3eaf2d8951520212cbf6f"],["nvidia-cusolver-cu12","11.7.3.90","nvidia_cusolver_cu12-11.7.3.90.dist-info","e5340dcd8c243d629c4419406bde2c4352ed7d6505f1245b9d260991a28941b0","1f06a55dc8f2aef9eb20f018044bfa7731124698ba7b435d11c250c62eaf4dc3"],["nvidia-cusparse-cu12","12.5.8.93","nvidia_cusparse_cu12-12.5.8.93.dist-info","ce6105d4b51ac515ac3689216b4173d78b5a2c8ccc671de1ac2d9fca4042282c","e83b3bf81e6a2c1dc4d4ddcd73b283a88e6f7f9d20385d280ec030dbf5384f22"],["nvidia-cusparselt-cu12","0.7.1","nvidia_cusparselt_cu12-0.7.1.dist-info","2646b45c57b97659cd6ab998cde6728cbb6b196f899408e28e983ccaf6ad6e4e","b264cea6951b70b52a3fd2ffaa88f9109eaf379633aa8d6e0832ecc92ddf6fba"],["nvidia-nccl-cu12","2.28.9","nvidia_nccl_cu12-2.28.9.dist-info","2e3a6fe2eafb8cfde1ce4552bb88e33349a90fd63957f7cca113a181a5f7e14b","e44ff242acbfcf4bba39e6459b66f817dea4f99a89e51f0b172674af7f8de3c3"],["nvidia-nvjitlink-cu12","12.8.93","nvidia_nvjitlink_cu12-12.8.93.dist-info","4ae53e483ec1748b81718c79ba2ed9289dcafe6d4c3db3e029084096f7e504dd","776feab012c1f3efce8918975dc08aa01793aa33832d87b377caa0448cad4435"],["nvidia-nvshmem-cu12","3.4.5","nvidia_nvshmem_cu12-3.4.5.dist-info","12176171d4cfd65f00c475be8738756709082f5ba9dcc5819f762aebc8bbd7c4","c6c10473179c8c2a45a5f06dbffa3ab5aface4a5363a810c6b68a72e2f8de452"],["nvidia-nvtx-cu12","12.8.90","nvidia_nvtx_cu12-12.8.90.dist-info","6f7d114109df1fdcd24855c60a1c57abf5b39a0e7bfbb4dae04a9a709d3011b4","c63c23e04e8cf04143721ff718cba87a2ae5630a50451b77f8357a0d26133cf1"],["omegaconf","2.3.1","omegaconf-2.3.1.dist-info","19b8f36bd68b88d4c7831de090b0db2f411ae439049d442d229861d0e821fedc","24dc07ea1b801810c63c386cc47376727a774cce4493bfddf6454fe8335eb84e"],["opencv-python","5.0.0.93","opencv_python-5.0.0.93.dist-info","9d962921dda3bcd35262bfe8bf5a561ed166ead54ae3e5a034cbea700bc42133","20749df4e7500c53075dee344cd02f63d4df0dce93526e49e7e1c90fbc094e3e"],["opentelemetry-api","1.45.1","opentelemetry_api-1.45.1.dist-info","58c35fde8b3a4381a847f22f79b912499143d2048f84601e3184cadc1a113c7c","5bc71e90cb421be92a43bf5ad5b0f25dccfa2a24ddceaa2877779879962a4c9e"],["opentelemetry-exporter-http-transport","0.66b1","opentelemetry_exporter_http_transport-0.66b1.dist-info","42010f122cb846288a708a2f569ad4582c6696f36fdcd896cfb9852aa82a1f16","13f918a456445f2ff6dc97b2f7ccca6ae803e649cf7888cc9fb70adc5504225d"],["opentelemetry-exporter-otlp-common","0.66b1","opentelemetry_exporter_otlp_common-0.66b1.dist-info","7ca7f36aaa878479bd2fd924bb3e22f99d05846649560d3b438cc6f1edbff189","a2fcd71a1e43d98acfb9fcb2c664d3d750a3b83fa68fa4330b90f948cea3b77d"],["opentelemetry-exporter-otlp-proto-common","1.45.1","opentelemetry_exporter_otlp_proto_common-1.45.1.dist-info","3a94362a2278c795d39240187ad534f8342c6accea547d9fa14febe4e73be993","95aed04d7e4ca7cecd6813b04666d3f5d069bea793cbda5131dcc7a44192b7d6"],["opentelemetry-exporter-otlp-proto-http","1.45.1","opentelemetry_exporter_otlp_proto_http-1.45.1.dist-info","96ab6ae485a1dabf922f0467d8825ab6189730eaab9c61cb183ef02db61a8b4b","93be2171f402c500e2b39ea70f4a6c7a9902c43e61e5987b3f23a576613947ce"],["opentelemetry-proto","1.45.1","opentelemetry_proto-1.45.1.dist-info","81b25264ad57afe93a4d878da79eb95dfae65461f017078de568660812697951","fb0c27d4250fd7f73926884d7788c3cdb8577a1c3485e3f73ebbd23f5ac6d30a"],["opentelemetry-sdk","1.45.1","opentelemetry_sdk-1.45.1.dist-info","cb070ebac0056f783d4242e24a52721b24bd853c9560911fded74c83495e4d77","0a353d0fa633a7ece2b51f6f2dd3f64f75563d0d8bc8716480489fc2f9476e34"],["opentelemetry-semantic-conventions","0.66b1","opentelemetry_semantic_conventions-0.66b1.dist-info","81b4820d5b2beaa38e73a62a7ae1036e48ca3cde631658486949b9d750100a51","0b21fb9e6e2c2c79b61c110c3235757606fc2d2d11eaa22840f2f66794efd61c"],["packaging","26.3","packaging-26.3.dist-info","39ed13b31ccdb768c1f1a205e5fbb4e75f76f49ffafebc9e768a207c07060dc7","70fdb89fc4d4a9a043bf7372b8972bcc883fddff34ab55e9cf80d73875384763"],["Panda3D","1.10.16","panda3d-1.10.16.dist-info","e17d3c791d571422a603b6c5d7171b445a9dcb930fcf719a8e4ea75b7dfb6b98","1ac66a499602552691faca6f6c21967464ada3a15deb505ecbc2405ce4bb992a"],["panda3d-gltf","0.15.0","panda3d_gltf-0.15.0.dist-info","5c90d93995cc266c8f0f1430c9afb3980c4cbdff28fab28fe7d4d79aeb66b213","0ad0790caf16181efc04f13ecbe8d067721b951f657c2a3fc0bda0dc71abc057"],["panda3d-simplepbr","0.10","panda3d_simplepbr-0.10.dist-info","e961f08d142b4965b951faa042f3cf3d52b5a5a576a21a73f92b09a0787944a7","e13785aeccbd46348ac0a222c1919523927b8c2d4fb2ee04b74b3acc23bbb1ef"],["pandas","2.3.3","pandas-2.3.3.dist-info","5c3d57ba0ed652ed33bc3ffd407f46b87eb661a1fd697872e275247b4a7032dc","40ee953dc7ca155840b639a1881ff84578075187fce0ac20eeda55a7fa0d9a90"],["parso","0.8.7","parso-0.8.7.dist-info","a9fc9efbc52dbb6fda9472ed8f72b59aaf4b51279c7b311772d246811f2df7c4","2fd8c9f8209218163a6c086ba8075d177122430645fea770cc02c53cd426119d"],["pathlib_abc","0.5.2","pathlib_abc-0.5.2.dist-info","9365af642dbea7ad808c391f483b104a7d21fee0be484bff4f3eb82e92cc23cd","d059bb0ecbd782595d550d0bedbd6700bae9136efe5809d53c4210e089ab9400"],["pexpect","4.9.0","pexpect-4.9.0.dist-info","2092ca7580cc6f18a8d049cf01472c7f65a3080d161a335c965a0e11178e92c6","2d7c5ac5fdefde4a0194ec522fbcc0ca70e99e1a2a956eea444168f8591650aa"],["pillow","12.3.0","pillow-12.3.0.dist-info","d178cdf25e90513ac168a18762712b6737d467e49909b8145e9a7fa194fbbb72","8fc07146cab33ef7582361dab6eac596d340b03ec648f18217da7894f73838c8"],["pip","26.2.1","pip-26.2.1.dist-info","1967e7a61aee10a86cbbb8234e02975a2527f81c5f6ffe19f612ba7ba0fe6440","b24017be6015980d95415353ffb2aef504d616ad6015833a1671d8fd3e7dea84"],["platformdirs","4.12.4","platformdirs-4.12.4.dist-info","a3ffc624fb118366ba1693a96c34775f72aed1a3e96ca4b960f93743f72b6a99","2418b715af2d19c99d62ebf721c2e02075f20479ac9c0557a06e119fdbe14a3f"],["polars","2.0.0","polars-2.0.0.dist-info","72ef8f9edbfd9d7718bba226bf33d9aed5708aa6166d7a4f0231824981fec03d","1b75c9cc1256a1360377e6ebcb91105c04c7ae2abefabacceca5eb9eaad92665"],["polars-runtime-32","2.0.0","polars_runtime_32-2.0.0.dist-info","53327b6f683ed71e768fab09a315edef48b372149dabdb2bc7088fa3e3bb61bb","752e36216fbfd76949b5056290c7b8e66e065381cc8da014311caae6210aef83"],["progressbar","2.5","progressbar-2.5.dist-info","335674e9dcc4a054db14758a946f8e7fdf336ff4544951c98951ed5c1d3735ab","3809acd58231ff87753bf5ab9bd5249ae5ead75bfe4cf0b15285214437df5db3"],["progressbar2","4.6.0","progressbar2-4.6.0.dist-info","40bf6267c00f39ca7868774ca1ba0856cb745fe59aa3c4bb13f36e8fe421aec2","c64b1d3898520c8fc963082467bdb259eb3df140f3f38c5faab769205e30cffa"],["prompt_toolkit","3.0.53","prompt_toolkit-3.0.53.dist-info","1dd9abeaa697aa5cea54318ea63e3ad6ee65bc2b3e4e4c5874b31a0cd065e475","d04994e4401b88abf884ca54fb3b85e50a8b4fb1fde1ed7eb3ece9d8bf5459a9"],["propcache","0.5.4","propcache-0.5.4.dist-info","c02ad6606ba21aa21f201feec3c5713c584223e007a6fece064a55a497c79e54","6ed3bac0ad43050ceaf8bd09878ba3d673c94c4da0d4498f903f86c36cc6fb57"],["protobuf","7.36.2","protobuf-7.36.2.dist-info","0cfc94a1f7667a968ed080dc9470fb023d31d5478589c2c323c5e9057d4ca416","445916389cc3a87d5f815d763192372a17a221339d474cb661523157bf07d61c"],["psutil","7.2.2","psutil-7.2.2.dist-info","d67f605c727f4a4e46d7618a4bfc86cac945a5495e37c4c4a61ee86fed22df68","525f8ba78523cf7bc3759d62a105e7c57fd679ea702402b9449fb0746aa0217f"],["ptyprocess","0.7.0","ptyprocess-0.7.0.dist-info","e7863a967aa86fd4a9c9f59882bd562f67918f7fc3b48e5cf8a52901e38d9fc3","c3c2b96b5d9a55da5958c34d08c18a0849f56609026cc46d5c95b8b77fcf3e0c"],["pure_eval","0.2.4","pure_eval-0.2.4.dist-info","dd2bef24ecd65b720113eb809e93b582d74905b9500dd6fb094b233c8e5586dd","4fe70f69411b9963d7275084210743afa819c2350899a29150bc43b1abf105d0"],["pyarrow","25.0.1","pyarrow-25.0.1.dist-info","c2dcf2fa7b2b8dc34341d235932b7329941deac039cd754385cf68de2ef04583","12ed8d0988a6f7153fec923ee47b7fc1d6134463a86b1b89fa36f24c250163ff"],["pydantic","2.14.1","pydantic-2.14.1.dist-info","30bca09ef8da65f37c4fa9c3690f0b90a04e2d57662588c418c0818a6f11ab64","4d4c8e8d5e6a27d5208f0d7949f25628e6747133034969d4d1399b1ad5394036"],["pydantic_core","2.50.1","pydantic_core-2.50.1.dist-info","042bb83f35118973c0f85955fb1d48626ce34267e4a684a27e63648f0f45678f","ae6817764b603fa2300cd31b9566ecc33476df46163c4150fffc353121a166f2"],["pygame","2.6.1","pygame-2.6.1.dist-info","9a3c3a6225e0860b8a4205dd8675f81b871b986ea3cc2d918bdf5bec956b17d2","51fb408e5cebe33b8d74525219c6ecf287a46494c160e1eb230325465bfa8718"],["Pygments","2.21.0","pygments-2.21.0.dist-info","c7ad4b8e47e9a46d6bf375441eceaf1cfe001b96b3a409dd72398bb9d16b3fc7","1dde075570136774c706bf0009183a793fe0ee262e4a5590cc6eff8453eedd43"],["pyogrio","0.13.0","pyogrio-0.13.0.dist-info","a3ceff18fac19ca3b3b6e8c051bc5b9c9b44e90c565beca29a47fadbf43e6444","fc580a34992c2a737891e948661325722f273ec24570d922a5cabd875be1c86e"],["pyparsing","3.3.3","pyparsing-3.3.3.dist-info","b7f0ed8782592b2c3e714c0a508aa39e99ca2b88fc18206e404e2af237d26b50","f2ca34052d720622d300023472ef8ae94fe5b57d69acbb28a8667f6dd0e13497"],["pyproj","3.7.1","pyproj-3.7.1.dist-info","a2b8ea27e3e29be4c003850e655391009a34bf93a2b9aaf8de6d6e3a103741bd","e9ac8ee81e0a046be6104016565ce3c3bcffd5d380ad01cbb4027afc19993caa"],["python-dateutil","2.9.0.post0","python_dateutil-2.9.0.post0.dist-info","1876f5982b4e1f1137988181f354b10fe2f28886dbe4ee638a96f5ed0e02a70e","a9d436da322be808332f98d88325998e87cb693a678a9969feb4cfad729a6e93"],["python-discovery","1.6.3","python_discovery-1.6.3.dist-info","00ae7f0ef0458b02ef047339e4fe4f578d102ca0cfbf5656e5b153fcd846a7ea","5ac6591f55abf35587f60f9e6b516d8f43ee92d0906ede9fb082b74d0ab3514f"],["python-utils","4.1.2","python_utils-4.1.2.dist-info","4c93a37d2862bec309f0340e2dd823b7a66e8a1a880fd23e73e88853031189e2","dc9e4570f0681b3dc653006aad554c43bb02226c9a9f48c7188de2ff650afa8b"],["pytorch-lightning","2.6.6","pytorch_lightning-2.6.6.dist-info","024410e21b2d64489e89836f62603ad1ad0d5af97af5d3779d4f0af253cd687c","6ebe69d0b709f28457d31216e61a6dbd5c65bcbd287159af2034a072313b1723"],["pytz","2026.5","pytz-2026.5.dist-info","90e394a2191424d1bdcd43a24580e67d1201df31de9aef2bec1fdc11fd9ca2f3","4d20d16f6004b1d7f9b01a96f4d3eb462c0c2a8413d9aa878effe50a21535929"],["PyYAML","6.0.3","pyyaml-6.0.3.dist-info","cb890276e02f3e482232f5c91a958e43830ffe7d7f9c26109ce7d6249607c735","03c3b415ed38d09faedc49360e930769b40c58f68585e6de00e2e4916a858d34"],["requests","2.34.2","requests-2.34.2.dist-info","a47be584947e4de680d12f7ffb7f18dbeaa11616c63df937130b2a854ff47e63","8c384ba3e979480faae2859d3c5e6c1276dd2c3616e322e124d52c8cfc556f27"],["rich","15.0.0","rich-15.0.0.dist-info","89f352b7d5635a572c4d7541189ef9f82c1ae4b5e7f468a03ae35cd680fb4ee8","fad34fc603fac4481bf81f8dd629492fc302c0ec31909c86644751512afb2e3b"],["safetensors","0.8.0","safetensors-0.8.0.dist-info","0bd272a413cbb8dcfb68ba3a42ef97f73e98dcc9a70785dcbb366036ead31c4c","645be7b8d55e91534f991d144dc9e279581ea8dbea1a8c5b0be14e529d01e345"],["scenarionet","0.0.1","scenarionet-0.0.1.dist-info","fa36cf0263d0d3a9a9b45a4731495f0a5a88ccf46110da9066ff235d25e7fd5b","a1a293ffae8a9301773033059c1f3144058901d904eb41067e877ab39b1e4aa8"],["scikit-learn","1.7.2","scikit_learn-1.7.2.dist-info","58fa16f3e8b676f61862bd3b44046ddad7b85de0fc455b14038c54e055f155d2","a301770d816e5ef5e2a262886115f1e6002637324f3bfe73f92378897dea8c63"],["scipy","1.15.3","scipy-1.15.3.dist-info","e5372c6fe03595e9d3dd6960d3fa23f0db13dfd6c26713f99e1c03ccb7fa1e68","c75caf32b67a13a9fc16aacf993a8bb883b7a69744ffe77cbbd4f3bfbad28f3d"],["setuptools","78.1.0","setuptools-78.1.0.dist-info","041646535c96187f8702f727708f8fc44d85ffeb5c1ca190b8e18bdb71733030","4444a6b549a8ebb02e1739f4375af7756c841f96f0c31077a183273c7462bd10"],["shapely","2.1.2","shapely-2.1.2.dist-info","aabfbc3318856ab4e9121c5f0f7235b0783a56a99772a344f1339b69bed41163","0dc2e9aed9d57f314be60e8855a0caec53865cbd4c96752b8ac4fff571d1a2da"],["six","1.17.0","six-1.17.0.dist-info","5fa0bbc20b0426d59bd09f011e1c92cdc63216baa92ca252550d3518a6ce4f2d","562042078c2752549f6d8a7c86dbc5dd708088a7be6d80672ec7b07100b72468"],["stack-data","0.6.3","stack_data-0.6.3.dist-info","6d92455fc3d319f15c1f7923b6143b7a97820881a64b7e47b3aaa57a4cb0595a","f28a66f2adde54e7031355e09a166e437bc0d023a31c10c973ac494288ca4c6f"],["sympy","1.14.0","sympy-1.14.0.dist-info","182823834510fd6a2ba388909a6ddd9b381d2aaf2671345e52b30837f0897ff0","b756c2fbfd5be05ac5bdb0ebca61f55618f30f633ed92d88a5687429313a7595"],["threadpoolctl","3.7.0","threadpoolctl-3.7.0.dist-info","4c16b467882e5df4e73d66e3168fe80cb217d33c9fd872abafa6544f2c1cb3c3","09b19e721560cd12246402d44e53c1ede5194b8398ef60822f02cab86ccf8d1f"],["timm","1.0.30","timm-1.0.30.dist-info","235deb7526b71a43d78722cbc982cf663c73994208fefe04fe11f85e3a9239ba","385c77b58e59de4193487c5056e92ac0f3c8422df103880f5a5e521afef1b815"],["tomli","2.5.0","tomli-2.5.0.dist-info","f7aa6ac753c285d76eed71ba65e7a47fd18636c311e073df8dfd8f73b3d9ce2b","91899b0158243d859ca66a875d693bc98c2d979a52854b70d1ee0699f22b5d76"],["torch","2.11.0+cu128","torch-2.11.0+cu128.dist-info","3a19d922651aba2b8ef1ed70963f2668a73ee09a3b81dd347cbe5fe760c58240","de881a744ff66b27fffc338c1624660cf7c87d3019574ad71e3dda886b2a172b"],["torch-geometric","2.8.1","torch_geometric-2.8.1.dist-info","51a600bbb951f4564b4ad512be6876abaf7fc2693f67255b657470c261a6cf25","3ac29f6efe0593786c23e72c545713b164d6ba7aee0c5c558829cc528daee495"],["torchmetrics","1.9.0","torchmetrics-1.9.0.dist-info","8661b43df89bf19358858c2a9d170141cf25610091d3304d00e03abf40cba185","e9a6b10f6e5cabee5150afc30ed70fdd14e556b1b856979a3341d2cba21baadd"],["torchvision","0.26.0+cu128","torchvision-0.26.0+cu128.dist-info","c245ac36feaef17c9d49dcc8cec5a9732d3f5586a550fec4609e438569daca5f","ed84a853aefa31a229ba89c179202f6a7292f8a589e7b0dd21c7b85c14563ac4"],["tqdm","4.70.1","tqdm-4.70.1.dist-info","8074421818a7cbf729aa1d5663f29ba54592c4989f6db85706c1ace3f8e1e39c","a5da70b966afea3a759716041bad7187f2ece02c22348cf9e7c0a512bbf15f57"],["traitlets","5.16.1","traitlets-5.16.1.dist-info","aa4c02c1e9b8c9e326ce103138a886e432593a711c3aea313af56a5abb6c9f68","e42b503240c058625ffb30c390818d72933117840cb25060614cb24f0be9e587"],["triton","3.6.0","triton-3.6.0.dist-info","ba8ce6ebde073c751bf19ec5815f563b72e7e8d3de1484b01e21271d6922c787","5c9071db9b057bec89cd6d7f76f61e5f28a5e8d3717ff6c85420cf8015ee0321"],["truststore","0.10.5","truststore-0.10.5.dist-info","00eb4ea0f99fa0d83f65e9747d6eaa2d15529d6fb3600ba8d7328e9222a0a41b","1fd496f290853214e630d96f7163d2dd916f84ebe634b58aa827d6853e8f8610"],["typing_extensions","4.16.0","typing_extensions-4.16.0.dist-info","64951562feccc6ed53bc5bab5a8a471e7bff2fa704eb84308e1bcb5255f4121d","b05084ca1d50879865178d9fff9fabeab61bdfb1f361bfbde95421ffc8f9be46"],["typing-inspection","0.4.4","typing_inspection-0.4.4.dist-info","0522c53935908afea08df2c7dc8c0965d859b0d72d0641ccb56271a1fccdda47","bad3d9e6342ef6750cf5128ec942327b8bebdce0b6e4d6f67cb15b27ae5118da"],["tzdata","2026.5","tzdata-2026.5.dist-info","424b4f6007cc7d8c96214c6db655cbe643334a99607a5e8d9f77bb8c23a28bee","e0780e8b6dc8882ce87e871a9d4589d59cb05a0c2d64f58b1ba62cde1ee91f6a"],["universal_pathlib","0.3.10","universal_pathlib-0.3.10.dist-info","560a33e6d6a3f115ca7d57c6d421dad366b483c90f2ea41d2839a8efb337d385","c0ff9a45fb6b6f1af0ffbe1abb4a5eca67be4478d784cf8241ddf13ee59610bf"],["urllib3","2.8.0","urllib3-2.8.0.dist-info","4744cd4239c0c46c5881c2f4fe6a3dcc3ebf4a9520db9a74d9a215bd6511edf0","10898c620e8007c030e07fa5622b68358a43010025dfbd78a1cb797699de2bb4"],["virtualenv","21.14.8","virtualenv-21.14.8.dist-info","85f7a0863362430a3df7aead13f5d32d5d918dbf40e1dee6641ba0c3651f0fe4","f0eb0efd520283454c3d9ee268a7f9acf17d9347f51b65f927fe06a2347913e5"],["wandb","0.30.0","wandb-0.30.0.dist-info","585f59db85960a9f21b64db6b4cf75e7e297926f345e4826cf5c8e64ba3772ce","21ed2a51d6f29407c267ce1d7669adac2b83f61ff4503a849dc25eda811cbcce"],["wcwidth","0.9.2","wcwidth-0.9.2.dist-info","17d7a5e46356765444eb0434cfc5df75b01c359fb17222796c779c29d23c71be","cce73426c72bcd655c08f6229262e5868bf69c1e9e10130119b275ebd200e2b8"],["wheel","0.48.0","wheel-0.48.0.dist-info","ec113dc809e0b7c7cb0a5a86b665b17dd7ba5d624b92af3f0cc663754e8d6619","5d85a45b9a417b20e8f9051106b89fc2e24aa3e8ad6055f0f1e4153f015c91e3"],["xxhash","4.0.1","xxhash-4.0.1.dist-info","d094957b3215e0cba8db69470a113ba7f645d95bf445ea1d8b3f42ce393cac95","c09b864a32b9501a18e6c0e88cf5ee34c8ff304475c59e6d825812f136f3cb38"],["yapf","0.43.0","yapf-0.43.0.dist-info","0583c1f58ca91f4ad7ae24e3ccad754db851cd52be102f63e9a3d3f1d3214902","b5a571db83a30e818340987e1adfc68022877c1211ccb95740f48d24d400f5e4"],["yarl","1.25.1","yarl-1.25.1.dist-info","6e77d981e949b14d07d0612c1a48044da4f4625778300379bf70b09c8f4495b1","fd6baa258a11c4d7e7008272a69180d4d34aa04a6a5afda36ac5e55aa0aa4f41"]],"python":["/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python","3.10.22 | packaged by conda-forge | (main, Oct  6 2026, 23:02:24) [GCC 14.4.0]","181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"]}

===WFPDIFF===
"""Two launches of one cuda:0 stand-in binding, then one comparison. Stand-in labels only. No real label, release or unlock path.
Derived from cl1273_full/series_r2.py. The supervisor and the 43 code files are the ones already placed for CL1258/CL1273."""
MANIFEST='"'"'1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8'"'"'
KEYS=['"'"'features_manifest'"'"', '"'"'folds_csv'"'"', '"'"'ledger_header'"'"', '"'"'ledger_index'"'"', '"'"'cache_index'"'"', '"'"'eval_window_list'"'"']
GPU_NAME='"'"'NVIDIA GeForce RTX 5090'"'"'
NEED_FREE_MIB=7449
RUNTIME={'"'"'cublas_workspace_config'"'"': '"'"':4096:8'"'"', '"'"'cuda'"'"': '"'"'12.8'"'"', '"'"'cuda_visible_devices'"'"': '"'"'0'"'"', '"'"'device'"'"': '"'"'cuda:0'"'"', '"'"'device_name'"'"': '"'"'NVIDIA GeForce RTX 5090'"'"', '"'"'numpy'"'"': '"'"'2.2.6'"'"', '"'"'threads'"'"': 4, '"'"'torch'"'"': '"'"'2.11.0+cu128'"'"'}
import datetime,hashlib,json,os,re,socket,subprocess,sys,threading,time
from pathlib import Path as P
R=P('"'"'/home/thsxw/cl788/wfpdiff_cuda_standin'"'"')
C=P('"'"'/home/thsxw/cl788/wf1206/code'"'"')
KEY='"'"'20261006'"'"'
LEGS=('"'"'a'"'"','"'"'b'"'"')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(ok,why):
    if not ok:raise ValueError(why)
def event(tag,**kw):
    raw=(json.dumps(dict(event=tag,at=datetime.datetime.now().astimezone().isoformat(),**kw),separators=('"'"','"'"','"'"':'"'"'))+'"'"'\n'"'"').encode()
    with (R/'"'"'events.jsonl'"'"').open('"'"'ab'"'"',buffering=0) as f:
        check(f.write(raw)==len(raw),'"'"'event'"'"')
        os.fsync(f.fileno())
def smi(query):
    return subprocess.check_output(['"'"'nvidia-smi'"'"','"'"'-i'"'"','"'"'0'"'"','"'"'--query-'"'"'+query,'"'"'--format=csv,noheader,nounits'"'"'],text=True,timeout=60)
def card():
    name,total,used=[x.strip() for x in smi('"'"'gpu=name,memory.total,memory.used'"'"').strip().split('"'"','"'"')]
    return name,int(total)-int(used),int(used)
def users():
    return [(int(p),int(m) if m.strip().isdigit() else 0) for p,m in (l.split('"'"','"'"') for l in smi('"'"'compute-apps=pid,used_memory'"'"').splitlines() if l.strip())]
def parent(pid):
    try:return int(re.search(r'"'"'^PPid:\s+(\d+)'"'"',P('"'"'/proc/%d/status'"'"'%pid).read_text(),re.M).group(1))
    except (OSError,AttributeError):return -1
def wait_for_memory(leg):
    told=False
    while True:
        name,free,used=card()
        check(name==GPU_NAME,'"'"'card name'"'"')
        if free>=NEED_FREE_MIB:
            event('"'"'card'"'"',leg=leg,name=name,free_mib=free,used_mib=used,need_mib=NEED_FREE_MIB,others=users())
            return
        if not told:event('"'"'waiting'"'"',leg=leg,free_mib=free,need_mib=NEED_FREE_MIB)
        told=True
        time.sleep(60)
def sample(leg,pid,stop,peak):
    """Reads only. One line every 2 s: time, card used, memory of the direct child of our supervisor, number of other users."""
    with (R/('"'"'gpu_%s.tsv'"'"'%leg)).open('"'"'x'"'"') as f:
        while not stop.wait(2):
            try:
                rows=users()
                mine=sum(m for p,m in rows if parent(p)==pid)
                used=card()[2]
                f.write('"'"'%d\t%d\t%d\t%d\n'"'"'%(time.time(),used,mine,sum(parent(p)!=pid for p,_ in rows)))
                f.flush()
                peak['"'"'worker_mib'"'"']=max(peak['"'"'worker_mib'"'"'],mine)
                peak['"'"'card_mib'"'"']=max(peak['"'"'card_mib'"'"'],used)
                peak['"'"'samples'"'"']+=1
            except (OSError,ValueError,subprocess.SubprocessError):
                peak['"'"'misses'"'"']+=1
def launch(leg,binding,raw,b,h):
    root=R/('"'"'run_'"'"'+leg)
    name='"'"'standin_pdiffcuda_%s_%s'"'"'%(KEY,leg)
    root.mkdir(mode=0o700)
    env=dict(os.environ,HOME=str(root),TMPDIR=str(root),XDG_CACHE_HOME=str(root/'"'"'.cache'"'"'),CUBLAS_WORKSPACE_CONFIG=b['"'"'runtime'"'"']['"'"'cublas_workspace_config'"'"'],CUDA_CACHE_DISABLE='"'"'1'"'"',LC_ALL='"'"'C.UTF-8'"'"',PYTHONHASHSEED='"'"'0'"'"')
    call=[str(C/'"'"'cl449/supervisor.py'"'"'),str(binding),str(root),name,KEY]
    event('"'"'start'"'"',leg=leg,binding=h,id=name)
    t=time.time(); m=time.monotonic()
    peak=dict(worker_mib=0,card_mib=0,samples=0,misses=0)
    stop=threading.Event()
    p=subprocess.Popen([sys.executable,'"'"'-I'"'"','"'"'-B'"'"',*call],cwd=root,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    watcher=threading.Thread(target=sample,args=(leg,p.pid,stop,peak),daemon=True)
    watcher.start()
    rc=p.wait()
    stop.set()
    watcher.join(120)
    event('"'"'exit'"'"',leg=leg,rc=rc,wall_s=time.monotonic()-m,start_epoch=t,end_epoch=time.time(),gpu=peak)
    dest=root/'"'"'public'"'"'/name/'"'"'RECEIPT.json'"'"'
    check(dest.resolve()==dest,'"'"'public path'"'"')
    raw=dest.read_bytes()
    r=json.loads(raw)
    event('"'"'public'"'"',leg=leg,receipt=r,sha256=sha(raw))
    check(rc==0 and r['"'"'status'"'"']=='"'"'SUCCESS'"'"' and r['"'"'exit_status'"'"']==0 and r['"'"'schema'"'"']=='"'"'cl449-blindfit-receipt-v1'"'"' and r['"'"'entry_version'"'"']=='"'"'cl1025-wf-blindfit-1.0'"'"','"'"'status'"'"')
    check(r['"'"'launch_id'"'"']==name and r['"'"'system'"'"']==b['"'"'system'"'"'] and r['"'"'binding_sha256'"'"']==h and r['"'"'code_manifest_sha256'"'"']==MANIFEST,'"'"'identity'"'"')
    check(r['"'"'input_sha256'"'"']=={k:b['"'"'inputs'"'"'][k+'"'"'_sha256'"'"'] for k in KEYS},'"'"'inputs'"'"')
    check(r['"'"'h5_sha256'"'"'] is None and r['"'"'nonfinite_flag'"'"']==0 and re.fullmatch('"'"'[a-f0-9]{64}'"'"',r['"'"'handoff_sha256'"'"']),'"'"'flags'"'"')
    check(r['"'"'fold_counts_days_recordings_windows_replaceable'"'"']==b['"'"'expected_fold_counts'"'"'],'"'"'folds'"'"')
    slot=datetime.datetime.strptime(r['"'"'receipt_utc'"'"'],'"'"'%Y-%m-%dT%H:%M:%SZ'"'"').replace(tzinfo=datetime.timezone.utc).timestamp()
    check(t+900<=slot<=time.time(),'"'"'slot'"'"')
    event('"'"'accepted'"'"',leg=leg)
    return r['"'"'handoff_sha256'"'"']
def main():
    check(socket.gethostname()=='"'"'newslab-server-241'"'"' and P.cwd()==R and sha(P(__file__).read_bytes())==sys.argv[1],'"'"'runner'"'"')
    check(os.getpriority(os.PRIO_PROCESS,0)==19 and os.environ['"'"'CUDA_VISIBLE_DEVICES'"'"']=='"'"''"'"','"'"'policy'"'"')
    check(all(os.environ[k+'"'"'_NUM_THREADS'"'"']=='"'"'4'"'"' for k in ['"'"'OMP'"'"','"'"'MKL'"'"','"'"'OPENBLAS'"'"']),'"'"'threads'"'"')
    priority=subprocess.check_output(['"'"'ionice'"'"'],text=True).strip()
    check('"'"'best-effort'"'"' in priority and priority.endswith('"'"'7'"'"'),'"'"'ionice'"'"')
    event('"'"'active'"'"',pid=os.getpid(),nice=19,ionice=priority,threads=4)
    check(sha((R/'"'"'compare.py'"'"').read_bytes())==sys.argv[2],'"'"'compare'"'"')
    binding=R/(KEY+'"'"'.json'"'"')
    raw=binding.read_bytes()
    h=sys.argv[3]
    check(sha(raw)==h,'"'"'binding'"'"')
    b=json.loads(raw)
    check(b['"'"'mode'"'"']=='"'"'standin'"'"' and b['"'"'labels'"'"']==dict(kind='"'"'standin'"'"',family='"'"'A'"'"',label_seed=1273) and b['"'"'fixture'"'"'] is None and b['"'"'run_root'"'"']==str(R) and str(b['"'"'system'"'"'])==KEY,'"'"'scope'"'"')
    check(b['"'"'runtime'"'"']==RUNTIME,'"'"'runtime'"'"')
    for n,d in b['"'"'code'"'"'].items():check(sha((C/n).read_bytes())==d,n)
    digests=[]
    for leg in LEGS:
        wait_for_memory(leg)
        digests.append(launch(leg,binding,raw,b,h))
    event('"'"'pair'"'"',handoff_sha256=digests,identical=digests[0]==digests[1])
    with (R/'"'"'compare.log'"'"').open('"'"'xb'"'"') as log:
        p=subprocess.run([sys.executable,'"'"'-I'"'"','"'"'-B'"'"',str(R/'"'"'compare.py'"'"'),h,*digests],cwd=R,env=dict(os.environ,HOME=str(R),TMPDIR=str(R)),stdin=subprocess.DEVNULL,stdout=log,stderr=log)
    check(p.returncode==0,'"'"'compare exit %d'"'"'%p.returncode)
    event('"'"'result'"'"',**json.loads((R/'"'"'RESULT.json'"'"').read_bytes()))
    event('"'"'done'"'"')
if __name__=='"'"'__main__'"'"':
    try:main()
    except BaseException as e:
        event('"'"'STOP'"'"',reason=str(e) if type(e) is ValueError else type(e).__name__)
        sys.exit(1)

===WFPDIFF===
"""Stand-in comparison. Opens three STAND-IN handoffs of this line only: run a, run b (cuda:0) and the CL1273 one (cpu).
Prints and stores counts and digests; no label, no truth file, no threshold, no decision. CPU only.
A sealed stand-in directory and file have mode 0: each is opened for the owner, read once and set back to its recorded mode."""
import hashlib,json,os,stat,sys
from pathlib import Path as P
import numpy as np
R=P('"'"'/home/thsxw/cl788/wfpdiff_cuda_standin'"'"')
C='"'"'/home/thsxw/cl788/wf1206/code'"'"'
OLD=P('"'"'/home/thsxw/cl788/cl1273_standin'"'"')
KEY='"'"'20261006'"'"'
FRACTIONS=(10,20,50)
OLD_PUBLIC='"'"'1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f'"'"'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(ok,why):
    if not ok:raise ValueError(why)
def open_sealed(folder,want):
    """Read HANDOFF.bin of one sealed stand-in folder; always restore both modes; the digest must be the public one."""
    f=folder/'"'"'HANDOFF.bin'"'"'
    d0=stat.S_IMODE(os.stat(folder,follow_symlinks=False).st_mode)
    check(d0==0,'"'"'sealed folder mode'"'"')
    os.chmod(folder,0o500)
    try:
        f0=stat.S_IMODE(os.stat(f,follow_symlinks=False).st_mode)
        check(f0==0,'"'"'sealed file mode'"'"')
        os.chmod(f,0o400)
        try:raw=f.read_bytes()
        finally:os.chmod(f,f0)
        check(stat.S_IMODE(os.stat(f).st_mode)==f0,'"'"'file mode not restored'"'"')
    finally:os.chmod(folder,d0)
    check(stat.S_IMODE(os.stat(folder).st_mode)==d0,'"'"'folder mode not restored'"'"')
    check(sha(raw)==want,'"'"'handoff digest'"'"')
    return raw
def same(x,y):
    return x.dtype==y.dtype and x.shape==y.shape and np.ascontiguousarray(x).tobytes()==np.ascontiguousarray(y).tobytes()
def flat(o,at='"'"''"'"'):
    if type(o) is dict:
        out={}
        for k in o:out.update(flat(o[k],at+'"'"'/'"'"'+str(k) if at else str(k)))
        return out
    return {at:json.dumps(o)}
def keydiff(a,b):
    a,b=flat(a),flat(b)
    return sorted(k for k in set(a)|set(b) if a.get(k)!=b.get(k))
def section2(x,y):
    """Every sealed field outside pdiff.* : C-med, N6, N6-1se, S, M1/M2 references and both candidate tables."""
    kx,ky=[sorted(k for k in z if not k.startswith('"'"'pdiff.'"'"')) for z in (x,y)]
    differ=sorted(set(kx)^set(ky))+[k for k in kx if k in y and not same(x[k],y[k])]
    return dict(fields=len(kx),differing=differ,identical=not differ and len(kx)>0)
# next two functions: verbatim from apply/actions.py 6508c241
def quintiles(scores, excess):
    replaceable = excess > 0
    support = replaceable & np.isfinite(scores)
    q = np.full(len(scores), -1, dtype=np.int8)
    counts = np.zeros((5, 3), dtype=np.int64)
    band = np.where(replaceable, np.searchsorted([19, 44], excess, side='"'"'left'"'"'), -1)
    cuts = np.quantile(scores[support], [.2, .4, .6, .8], method='"'"'linear'"'"') if support.any() else None
    if cuts is not None:
        q[support] = np.searchsorted(cuts, scores[support], side='"'"'left'"'"') + 1
        np.add.at(counts, (q[support] - 1, band[support]), 1)
    return {'"'"'cuts'"'"': cuts, '"'"'quintile'"'"': q, '"'"'L_band'"'"': band, '"'"'counts'"'"': counts,
            '"'"'unavailable'"'"': int(np.sum(replaceable & ~support)),
            '"'"'status'"'"': ('"'"'empty'"'"' if cuts is None else '"'"'degenerate'"'"' if np.ptp(scores[support]) == 0 else '"'"'defined'"'"')}
def pdiff_scores(arrays, features, pc):
    import torch

    values = features[:, :20].copy()
    finite = np.isfinite(values).all(axis=1)
    constant = arrays['"'"'pdiff.const_mask'"'"'].astype(bool)
    standardizer = pc.Standardizer(arrays['"'"'pdiff.mean'"'"'], arrays['"'"'pdiff.sd'"'"'], constant)
    net = pc.make_net(20, 0)
    state = {key.removeprefix('"'"'pdiff.state.'"'"'): torch.from_numpy(value.copy())
             for key, value in arrays.items() if key.startswith('"'"'pdiff.state.'"'"')}
    net.load_state_dict(state, strict=True)
    net.eval()
    result = np.full(len(values), np.nan)
    with torch.inference_mode():
        result[finite] = net(torch.from_numpy(standardizer.transform(values[finite]))).numpy().astype(np.float64) * 100.0
    return result
def top(scores,keys,percent):
    """Highest score first, ties by window ID in UTF-8 byte order; the first len*percent//100 rows."""
    check(np.isfinite(scores).all(),'"'"'nonfinite score'"'"')
    order=sorted(range(len(scores)),key=lambda i:(-float(scores[i]),keys[i].encode('"'"'utf-8'"'"')))
    return set(order[:len(order)*percent//100])
def section4(new,old,features,excess,keys,pc):
    states=sorted(k for k in new if k.startswith('"'"'pdiff.state.'"'"'))
    check(len(states)==8 and states==sorted(k for k in old if k.startswith('"'"'pdiff.state.'"'"')),'"'"'state keys'"'"')
    per={k:float(np.max(np.abs(new[k].astype(np.float64)-old[k].astype(np.float64)))) for k in states}
    s1,s0=pdiff_scores(new,features,pc),pdiff_scores(old,features,pc)
    q1,q0=quintiles(s1,excess),quintiles(s0,excess)
    out=dict(windows=len(keys),weight_max_abs_difference=max(per.values()),weight_max_abs_difference_by_tensor=per,
             quintile_status=[q1['"'"'status'"'"'],q0['"'"'status'"'"']],quintile_membership_differs=int(np.sum(q1['"'"'quintile'"'"']!=q0['"'"'quintile'"'"'])))
    for pct in FRACTIONS:
        a,b=top(s1,keys,pct),top(s0,keys,pct)
        out['"'"'top%d'"'"'%pct]=dict(selected=len(a),windows_only_in_one_side=len(a-b),symmetric_difference=len(a^b))
    out['"'"'standardizer_and_seeds_identical'"'"']=all(same(new[k],old[k]) for k in ('"'"'pdiff.mean'"'"','"'"'pdiff.sd'"'"','"'"'pdiff.const_mask'"'"','"'"'pdiff.seed'"'"','"'"'pdiff.init_seed'"'"','"'"'pdiff.n_updates'"'"'))
    return out
def main():
    check(sys.flags.isolated and os.environ['"'"'CUDA_VISIBLE_DEVICES'"'"']=='"'"''"'"','"'"'policy'"'"')
    h,ha,hb=sys.argv[1:4]
    raw=(R/(KEY+'"'"'.json'"'"')).read_bytes()
    check(sha(raw)==h,'"'"'binding'"'"')
    b=json.loads(raw)
    check(b['"'"'mode'"'"']=='"'"'standin'"'"','"'"'scope'"'"')
    old_public=(OLD/KEY/'"'"'public'"'"'/('"'"'standin1273_'"'"'+KEY)/'"'"'RECEIPT.json'"'"').read_bytes()
    check(sha(old_public)==OLD_PUBLIC,'"'"'CL1273 receipt'"'"')
    ho=json.loads(old_public)['"'"'handoff_sha256'"'"']
    sys.path[:0]=[C]+[C+'"'"'/frozen/'"'"'+x for x in ('"'"'cl259'"'"','"'"'cl162v12'"'"','"'"'cl131'"'"','"'"'wfledger'"'"')]
    from cl449 import seal,inputs
    from cl162 import core as PC,features_v1 as FV
    from wfledger import ledger as LG,history as HC
    data={n:open_sealed(folder/'"'"'sealed'"'"'/('"'"'s'"'"'+KEY),want) for n,folder,want in (('"'"'a'"'"',R/'"'"'run_a'"'"',ha),('"'"'b'"'"',R/'"'"'run_b'"'"',hb),('"'"'cpu'"'"',OLD/KEY,ho))}
    parsed={n:seal.parse(x) for n,x in data.items()}
    for n,(meta,_) in parsed.items():
        check(meta['"'"'identity'"'"']['"'"'mode'"'"']=='"'"'standin'"'"' and meta['"'"'identity'"'"']['"'"'standin'"'"']==dict(family='"'"'A'"'"',label_seed=1273),'"'"'stand-in identity '"'"'+n)
    ident={n:meta['"'"'identity'"'"'] for n,(meta,_) in parsed.items()}
    A,B,O=(parsed[n][1] for n in ('"'"'a'"'"','"'"'b'"'"','"'"'cpu'"'"'))
    out=dict(binding=h,handoff_sha256=dict(a=ha,b=hb,cpu_cl1273=ho),bytes_length={n:len(x) for n,x in data.items()})
    out['"'"'P4_two_launches_identical_bytes'"'"']=data['"'"'a'"'"']==data['"'"'b'"'"']
    out['"'"'P4_fields_differing'"'"']=sorted(k for k in set(A)|set(B) if k not in A or k not in B or not same(A[k],B[k]))
    out['"'"'P5_section2_against_cpu'"'"']=section2(A,O)
    out['"'"'identity_keys_differing_from_cpu'"'"']=keydiff(ident['"'"'a'"'"'],ident['"'"'cpu'"'"'])
    lf=inputs.LabelFree(PC,FV,LG,HC,b,int(KEY))
    X20=np.ascontiguousarray(lf.F0[:,:20])
    keys=[lf.dev.window_id[int(k)] for k in lf.r_idx]
    for n in ident:
        t=ident[n]['"'"'pdiff_training'"'"']
        check(t['"'"'x20_sha256'"'"']==sha(X20.tobytes()) and t['"'"'window_ids_sha256'"'"']==sha('"'"'\n'"'"'.join(keys).encode('"'"'utf-8'"'"')) and t['"'"'rows'"'"']==len(keys),'"'"'feature table '"'"'+n)
    import torch
    torch.set_num_threads(4)
    out['"'"'section4_cuda_a_against_cpu'"'"']=section4(A,O,lf.F0,lf.dev.L[lf.r_idx],keys,PC)
    with (R/'"'"'RESULT.json'"'"').open('"'"'x'"'"') as f:json.dump(out,f,sort_keys=True)
    print(json.dumps(out,indent=1,sort_keys=True))
if __name__=='"'"'__main__'"'"':main()

===WFPDIFF===
{"code":{"cl449/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","cl449/codefiles.py":"b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990","cl449/fitcore.py":"90ab50ec12b19031ed4af292ce143d402e60db510e2284eff1f665b6188296e5","cl449/inputs.py":"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9","cl449/pdiff.py":"c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957","cl449/realbind.py":"6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f","cl449/receipt.py":"3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef","cl449/seal.py":"2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f","cl449/supervisor.py":"9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8","cl449/truth.py":"1c3960f6d19811e78711bb3e7385ef598048abad5399599964789f8d331e85bc","cl449/wire.py":"47d06b0cf9be920c2e37168ef42539b61991e7ff84fbfc64577cfb66cb647913","cl449/worker.py":"15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30","frozen/cl131/cl131/__init__.py":"989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126","frozen/cl131/cl131/cache_build.py":"b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3","frozen/cl131/cl131/common.py":"26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa","frozen/cl131/cl131/invariants.py":"d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0","frozen/cl131/cl131/ledger.py":"45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5","frozen/cl131/cl131/lw_report.py":"a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4","frozen/cl131/cl131/model_adapter.py":"24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb","frozen/cl131/cl131/native_rows.py":"a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa","frozen/cl131/cl131/predictor_quality.py":"e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e","frozen/cl131/cl131/scoring.py":"3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231","frozen/cl131/cl131/semantics.py":"ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289","frozen/cl131/cl131/speed.py":"795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2","frozen/cl162v12/cl162/__init__.py":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","frozen/cl162v12/cl162/core.py":"9650470ad37c7748c40030811652e6c4d6b6f3ddbe8eac18847f3b7f6b25743a","frozen/cl162v12/cl162/features_v1.py":"7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af","frozen/cl259/cl240_core.py":"bcc8709adcda5cc2c3fe98326764340e065ba5968338b49ff849cf50bf54eb0e","frozen/cl259/cl243_core.py":"5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8","frozen/cl259/cl244_core.py":"97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c","frozen/cl259/cl245_core.py":"d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb","frozen/cl259/cl247_core.py":"4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db","frozen/cl259/cl248_core.py":"2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de","frozen/cl259/cl253_core.py":"e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2","frozen/cl259/cl259_core.py":"1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68","frozen/scorer/ego_scorer.py":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5","frozen/scorer/reference_predictors.py":"c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb","frozen/wfledger/wfledger/__init__.py":"1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782","frozen/wfledger/wfledger/adapter.py":"21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a","frozen/wfledger/wfledger/history.py":"14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f","frozen/wfledger/wfledger/ledger.py":"8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a","frozen/wfledger/wfledger/storage.py":"3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65","launch/blindfit_launch.sh":"6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35"},"expected_fold_counts":[[10,47,940,466],[9,34,680,454],[9,27,540,378],[7,23,455,385],[5,15,300,232]],"fixture":null,"inputs":{"cache_dir":"/home/thsxw/cl788/full01_20261130_s05/full/cache","cache_index_sha256":"7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d","checkpoint_sha256":"aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f","eval_window_list":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features/eval_windows.csv","eval_window_list_sha256":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","features_dir":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features","features_files":{"columns_v1_0.csv":"576ee53028d1a1a3017c202c1ca44e116a8c8f54e73cf875e807dbc65f3e658a","eval_windows.csv":"f3de2eeff35d05a1acfe4aaf488028a9bddbd7572bb3343864d4c85a062c44eb","hcv_m_i.npy":"4946e9060409f1562613f8318ee4148a42739e3559c5c6997299d804607657d6","hcv_m_o.npy":"6a5b69d35672f9d630bfd5fcfc7646fc828bb700b705c7673e7a102a24a717db","index_oi.npy":"ad7a37776d032a9e6e243cfaddca1e6be6cd47132b0024eb05aac101bc5d4312","windows_index.csv":"a5f79848ec724cbb9e1df3e343f6114bf6aba0d454250d5b3487581a0145f127","x_o.npy":"c47c7c790a07f068c3a5c3d5eb4a2bd395f2770808c79b5feeb2a8eeeefeb4e4"},"features_manifest_sha256":"47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267","folds_csv":"/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv","folds_csv_sha256":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_batch_size":128,"ledger_dir":"/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal","ledger_header_sha256":"147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b","ledger_index_sha256":"0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95","ledger_model":{"checkpoint_sha256":"aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f","config_sha256":"15c9bc888dad5d11dfbe55351c66365865c43bb012443ff501b5d6d3bc53574c","deterministic":true,"device":"cuda:0","epoch":150,"model":"Wayformer","precision":"float32/highest","source_sha256":"f9152a398b7610a69ebbf725f849e34f9c784bf0ab87285869783db82256505c","torch":"2.11.0+cu128"},"run_id":"formal-s20261006-v1","split":"dev"},"labels":{"family":"A","kind":"standin","label_seed":1273},"max_runtime_s":28800,"mode":"standin","publish_delay_s":900,"publish_period_s":900,"run_root":"/home/thsxw/cl788/wfpdiff_cuda_standin","runtime":{"cublas_workspace_config":":4096:8","cuda":"12.8","cuda_visible_devices":"0","device":"cuda:0","device_name":"NVIDIA GeForce RTX 5090","numpy":"2.2.6","threads":4,"torch":"2.11.0+cu128"},"schema":"cl449-blindfit-binding-v1","system":20261006}
' | env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c '"""241 preflight and exclusive staging of the cuda:0 stand-in. Standard library only. Derived from cl1273_full/stage.py."""
import hashlib,importlib.metadata as md,json,os,socket,stat,subprocess,sys,time
from pathlib import Path as P
R=P('"'"'/home/thsxw/cl788/wfpdiff_cuda_standin'"'"')
C=P('"'"'/home/thsxw/cl788/wf1206/code'"'"')
def check(ok,why):
    if not ok:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def log(*fields):print(time.time_ns(),*fields,sep='"'"'\t'"'"',flush=True)
def measure(role,path,want):
    p=P(path)
    check(p.resolve(strict=True)==p and p.is_file(),p)
    h=hashlib.sha256()
    with p.open('"'"'rb'"'"') as f:
        for chunk in iter(lambda:f.read(4194304),b'"'"''"'"'):h.update(chunk)
    got=h.hexdigest()
    log(role,p,want,got)
    check(got==want,p)
    return got
check(socket.gethostname()=='"'"'newslab-server-241'"'"' and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize,'"'"'host/flags'"'"')
check(not os.path.lexists(R) and R.parent.resolve()==R.parent,'"'"'occupied'"'"')
packet=sys.stdin.buffer.read()
check(sha(packet)==sys.argv[1],'"'"'plaintext request'"'"')
parts=packet.split(b'"'"'\n===WFPDIFF===\n'"'"')
cfg=json.loads(parts[0])
check(len(parts)==4,'"'"'files'"'"')
name,total,used=[x.strip() for x in subprocess.check_output(['"'"'nvidia-smi'"'"','"'"'-i'"'"','"'"'0'"'"','"'"'--query-gpu=name,memory.total,memory.used'"'"','"'"'--format=csv,noheader,nounits'"'"'],text=True,timeout=60).strip().split('"'"','"'"')]
log('"'"'card'"'"',name,total,used,cfg['"'"'need_free_mib'"'"'])
check(name==cfg['"'"'gpu_name'"'"'] and int(total)-int(used)>=cfg['"'"'need_free_mib'"'"'],'"'"'card memory, nothing created'"'"')
exe,ver,digest=cfg['"'"'python'"'"']
check(exe==sys.executable and ver==sys.version,'"'"'python'"'"')
env=P(exe).parent.parent
target=env/'"'"'bin/python3.10'"'"'
check(P(exe).resolve()==target,'"'"'interpreter'"'"')
log('"'"'host'"'"',socket.gethostname(),exe,ver)
measure('"'"'python'"'"',target,digest)
lib=env/'"'"'lib/python3.10/site-packages'"'"'
pkgs=[]
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
    p=dist._path
    check(p.resolve()==p and p.parent==lib and len(pkgs)<len(cfg['"'"'packages'"'"']),p)
    name,v,folder,record,metadata=cfg['"'"'packages'"'"'][len(pkgs)]
    check(p.name==folder,'"'"'distribution order'"'"')
    measure('"'"'RECORD'"'"',p/'"'"'RECORD'"'"',record)
    measure('"'"'METADATA'"'"',p/'"'"'METADATA'"'"',metadata)
    check([dist.metadata['"'"'Name'"'"'],dist.version]==[name,v],p)
    pkgs.append(name)
check(len(pkgs)==len(cfg['"'"'packages'"'"']),'"'"'packages'"'"')
lines=[]
for name,h in cfg['"'"'code'"'"']:
    lines.append(measure('"'"'code'"'"',C/name,h)+'"'"'  '"'"'+name+'"'"'\n'"'"')
check(sha('"'"''"'"'.join(lines).encode())==cfg['"'"'manifest'"'"'],'"'"'manifest'"'"')
log('"'"'manifest'"'"',cfg['"'"'manifest'"'"'],len(lines),len(pkgs))
for seed,role,path,h in cfg['"'"'inputs'"'"']:measure(str(seed)+'"'"':'"'"'+role,path,h)
measure('"'"'cl1273 public receipt'"'"',cfg['"'"'old_public'"'"'][0],cfg['"'"'old_public'"'"'][1])
os.umask(0o077)
R.mkdir(mode=0o700)
check(stat.S_IMODE(R.stat().st_mode)==0o700,'"'"'mode'"'"')
pins=[]
for (name,h),data in zip(cfg['"'"'files'"'"'],parts[1:],strict=True):
    check(sha(data)==h,name)
    p=R/name
    with p.open('"'"'xb'"'"') as f:f.write(data)
    pins.append(measure('"'"'stage'"'"',p,h))
    check(stat.S_IMODE(p.stat().st_mode)==0o600,p)
tm=['"'"'tmux'"'"','"'"'-S'"'"',str(R/'"'"'session.sock'"'"'),'"'"'-f'"'"','"'"'/dev/null'"'"','"'"'new-session'"'"','"'"'-d'"'"','"'"'-s'"'"','"'"'wfpdiff'"'"','"'"'-c'"'"',str(R)]
job=['"'"'/usr/bin/env'"'"','"'"'-i'"'"','"'"'PATH=/usr/bin:/bin'"'"','"'"'LANG=C.UTF-8'"'"','"'"'CUDA_VISIBLE_DEVICES='"'"','"'"'OMP_NUM_THREADS=4'"'"','"'"'MKL_NUM_THREADS=4'"'"','"'"'OPENBLAS_NUM_THREADS=4'"'"','"'"'nice'"'"','"'"'-n'"'"','"'"'19'"'"','"'"'ionice'"'"','"'"'-c2'"'"','"'"'-n7'"'"',exe,'"'"'-IBS'"'"',str(R/'"'"'series.py'"'"'),*pins]
subprocess.run(tm+job,check=True,env=dict(os.environ,HOME=str(R),TMPDIR=str(R),TMUX_TMPDIR=str(R)))
log('"'"'tmux_submitted'"'"','"'"'wfpdiff'"'"')
' 62b4dcadc96a45cd30533bf9d30eab942501bd879e2087b3301452a7516e180c
