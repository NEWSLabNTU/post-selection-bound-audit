set -eu
umask 077
ulimit -c 0
root=/home/thsxw/cl788/cl1229c_synth
exe=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
[ "$(readlink -f "$exe")" = "$exe"3.10 ]
[ "$(sha256sum "$exe")" = "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  $exe" ]
export CUDA_VISIBLE_DEVICES='' HOME="$root" TMPDIR="$root"
{
printf '%s\n' ''
} | "$exe" -IBS -c '
import os,sys,hashlib,socket,stat,json,pathlib,subprocess,shutil,base64,zlib,fcntl,importlib.metadata as md
P=pathlib.Path
z=P("/home/thsxw/cl788/cl1229c_synth")
mode="run"
ft="ba6707d234ca11abe735870746fe48d5ef98b103857407751650c4688d42eb5a"
platform={"manifest": "877298ea42d7edc4b66cab48be4bee6d345969c6236c5f0935041c056928462c", "packages": [["aiohappyeyeballs", "2.7.1", "7442e0d54b959311e093107d09a824f00af39403f600af13e6305a67f58433c2"], ["aiohttp", "3.14.5", "d33e5527bebc023b413f5fbba86f8f8b90c65e816d669a385df90011ab4398cd"], ["aiosignal", "1.4.0", "2de89cdfb08b7835526d5267bcb32b513e18987454ae0512872e7ccbc5e84310"], ["annotated-types", "0.8.0", "fdba84175c23174fbc72dbed163264690ba87561491166e4b48ab39b5c8eb0ff"], ["antlr4-python3-runtime", "4.9.3", "2d0fbcecae0b7107ad86224f5bb17e14e77d5010a6280e150122c38b6aefbee6"], ["anyio", "4.15.1", "3a121514543f9b0528c746a0e31fba1da972caae4a4d57684b59fae48444059a"], ["argcomplete", "3.7.2", "b2482efb1bc09d0bfa55e3fce98c4802fae16517b6cddccfd05f96222ceab6c5"], ["asttokens", "3.0.2", "de2c982667430a607ba85113698c7666483e755970da57768d0568ed9d3873e1"], ["async-timeout", "5.0.1", "bb94535e2816ef310a86518cfb88e94069189cc1b3574e0cc5983200413cfe95"], ["attrs", "26.1.0", "54341b8c2856b0fced870ed87fc7b2e782e7707f8e6cd09a090a34c98413e16b"], ["av", "17.1.0", "fcf53f5ca9cf6d41857d577457b8647b45e7c4b577c0325008f3c7d0574c191f"], ["av2", "0.3.6", "13c0f8a623d72620931b9cf38a6afd2fd1d06ad5520e390a9f9bf003c40ecc58"], ["certifi", "2026.7.22", "9ada6a943d4067c8dab8f4a56522b710502405492907915403d3d57f9b168908"], ["charset-normalizer", "3.5.2", "00e43bf88c44f061915998772c346019f192471a354e5624be91ed7a3e396c60"], ["click", "8.5.0", "b2a4964cb72ab96f61b555b008fa6ca2ea2dada048d7158bc432dcf220ac1875"], ["click-plugins", "1.1.1.2", "fc3f961b3102feb4356f95b278d0c5fec52ec5a60cf03c29393f5cc00df21b96"], ["cligj", "0.7.2", "9889ff112db582d001fcc2341c32556ba8c9af05c1587721d0a68c897b1eacce"], ["cloudpickle", "3.1.2", "eba18f2bbc071b32144ab944c5e1a9097ef52ac22918af568dd7ea814199130f"], ["colorlog", "6.12.0", "a33f220a060abe7d4e498c8583eae08e52a6178186401d95cbed62a0c6c835b0"], ["contourpy", "1.3.2", "084bc0c7c2c9f3dd30b251dddfcccdd19971b76cbe369689f4245ecadb510eaf"], ["cuda-bindings", "12.9.7", "7e08988dce6be903a9c9c8e35014e209a9cb89716b33285e751acb225eba8c01"], ["cuda-pathfinder", "1.6.0", "cf0c92be91859fe66b05505070c88e844a38d2d18257a6bf5fda50054be86f23"], ["cuda-toolkit", "12.8.1", "8a25fcbb2bcc51414f8968aaed9e27253a34814c5ef5067fb062169667eaddc6"], ["cycler", "0.12.1", "cc7e94d56e5f6d77f3fc63948b54dccb481f6970595ee8ab6eda43d868e22261"], ["decorator", "5.3.1", "e88d544eaad85db227ad1370df7734722ff7502ce0d22c7b89fe87c3df5d8dae"], ["dependency-groups", "1.3.2", "c80cdb582a8df1677ac01a406f54a03e551884861978691960eeeddd982daa51"], ["distlib", "0.4.3", "f5266404308f4e16e0040dcc2678adbfa1a68b2aa02fc8b509727c5279353392"], ["easydict", "1.13", "08795473c671eb65b22c4ed47ba3484d75ee2322dda2875e24edbcc5ab613cda"], ["einops", "0.8.2", "408ba972607236299a836ce7c72e5c0134e61915951c45f24104409d5cc69e23"], ["exceptiongroup", "1.3.1", "669a02cf632e1e4e1896c7b3680be256683aea53e11a0ed823c90501030dd746"], ["executing", "2.3.0", "8c98302fad49cb89453012a1e5b5538c679387be4954770a4fdb4fa7c22f9ebd"], ["Farama-Notifications", "0.0.6", "9127d3c729f8ec68bfcc97895579e9d7f5ef1528036ee2f0ced32691a79892c8"], ["filelock", "3.32.3", "6a979fa0763c35d8fc614ebca027de9f665fbfc4a9bf3e8214cb633e3ef7fc06"], ["fiona", "1.10.1", "9f9a577fb3b85f53e824d68cafe42fe1c78d18c8040a1a892340f2b8c016663b"], ["fonttools", "4.65.0", "a609f5084d77e4481670b9dd2085f555cac4dd3b31ee99c2488fd774e97acaa0"], ["frozenlist", "1.8.0", "8193601ecc4390e165624942bb81fb2b8471dcd60cdb8ce638a38a9f077dd720"], ["fsspec", "2026.7.0", "eda3028cbb124322c8d7cd103470d6bbfbc0018d85393a970076df503bd16803"], ["geopandas", "0.14.4", "668c3b079aface6d8c3be0bf016dccdfd9197989af44e6e117e0e2fc089fe922"], ["googleapis-common-protos", "1.75.5", "7adb3954af3a3c26085a59a53def67f6385c6d13a4a9c700964343398d48ae8b"], ["gymnasium", "1.4.0", "5aa2c6ba1936beac1a31ee71ea91728a21d09fb981c53eeb5a8e088b325fdb09"], ["h11", "0.16.0", "fb9ce0853bf149aa7cbe868c1c128e8408ae933145e032b102d384759fd7a4ed"], ["h5py", "3.16.0", "72dc04c8d88656b24fc9e34a63c83a5a77322d71dce767e647777c956f95b93e"], ["hf-xet", "1.7.0", "a34bca3263dc3a4b2ac000f56d28053ec441bb33686ab60db7970eaa535cd70d"], ["httpcore2", "2.13.1", "c304583bf2b028df089f52661fbf812eb44f815a6def5e40cd4c9f4729c715c0"], ["httpx2", "2.13.1", "479e638303e17090f3c86ce0e785c74d84d5270798b77e74c863a7a07dfd5119"], ["huggingface_hub", "2.2.0", "bc5bbadbf9063bc2303776de4033e16f21eb0add387187db5f53d9f1a5e275ec"], ["humanize", "4.16.0", "3af92917d5a29af1400bd5c199bc6ff254743c61b782407b38c7c9ec44d8ce09"], ["hydra-core", "1.3.7", "a44abf42b8ab216862c013b930097b04d524d0fc03ee6838eee231973f66a358"], ["idna", "3.20", "507cd570587a168b0e458c08e40a1c72e5a4915ae98c5fed28c1303cf44f8531"], ["ipython", "8.39.0", "8c11ef2a4f01579de400b58d3c1f3f860eae6df62fe0f0c315379246e8cf170d"], ["jedi", "0.20.1", "8bcbba8d4f6cf5dc41c81f82c14e3d96a498bc573a6e91047541b565683e5b94"], ["Jinja2", "3.1.6", "9b5a86efc4f4a4d9fce05c6586c1d7d36358add798cfd99135247a2e4908ab09"], ["joblib", "1.6.0", "9a2d310f19e38cff06d9d87c0558ddae0278790d695e2752e2a83a2e9788e6ef"], ["kiwisolver", "1.5.1", "392d964303ba7cdf8cd67c2f9cadc4ea97fc0531f7a9ea40e91adaaffc8bf59b"], ["kornia", "0.8.2", "0885d1598d01dca52709f9812d785cf35bd5e327d457f28665e04cddd85cdc25"], ["kornia_rs", "0.2.0", "280030d9d7d5b61bd1dc4cd36aeb829851fc9830add8807b785db3a6c630037e"], ["lightning-utilities", "0.15.3", "ed28d1e80e34ddf74660a64141a1c775b199398d02f122a71b4783240c371429"], ["llvmlite", "0.50.0", "972b52b56feceb88bfaf567e8408887ca6e48b721ef8bd97da3538c92614242e"], ["lxml", "6.1.3", "20549404ef7c101f46fc29916a89d2b3a08bb9d0b37527ae103e21920ef9f57e"], ["markdown-it-py", "4.2.0", "f1d078518a760556f92eca7b2b52bc904ea8ac5cd61bbac19d932ab84e1d6e6a"], ["MarkupSafe", "3.0.3", "e4b9ef2a396d23539ec5695a589216366d63053a5f3971325a8fa6881f49c91f"], ["matplotlib", "3.10.9", "c2bebd3b8fcf7f7f1e641ef8009dca19dc0179ac9c57642f0ba5fd03e4def1fc"], ["matplotlib-inline", "0.2.2", "30dea88f28cd3aa083b1975b7517e319e54d283e6cbc8c4c12408f1e1ab6c746"], ["mdurl", "0.1.2", "ac75482cb541d9fb7b1aeb97099113d3bf4a81618a25f5361b7434921ea7b484"], ["mediapy", "1.2.7", "b9d92cb16a65f57ad30d5590b80de078242f568dfab630371fcca7bf2480a2e9"], ["metadrive-simulator", "0.4.3", "8ffd7a39774aa0f73aaa8a2788eccfaae32e69e003b2a73fa4c5b80065825032"], ["mpmath", "1.3.0", "205c72eaa5058bc221713222d6533b28218df8104321e6fb945137b639a06527"], ["multidict", "7.1.0", "69af9a61bc60da9d0f3fe778eb039822b64cacdfb6404dadcb120e303d542194"], ["networkx", "3.4.2", "441c9c9d2aeac36e6e07f100f389b7b266d885482602bdda189ea2463353299f"], ["nox", "2026.8.17", "8852c851ab99d8ca7ae6b00f9fbdfc266383d2e1e9816367b97ecdbbc713c629"], ["numba", "0.68.0", "948e017f3b9041fba3f22038b223eb67fb9a189142553174c3bb3b285ecc3fc1"], ["numpy", "2.2.6", "f442b742aa1b061f8cc276ceaf277dd0088ca1fad8204378df66c584534dba79"], ["nvidia-cublas-cu12", "12.8.4.1", "4ec4f3c03688c2b9798c8283891889924c912d9f10249ea738d49a8b059b4992"], ["nvidia-cuda-cupti-cu12", "12.8.90", "eee5867e3555171204aea4c25670dec828740846bed8417005f634eba1613ec4"], ["nvidia-cuda-nvrtc-cu12", "12.8.93", "77c610ac1e6e27a1d070abb956a608cd09fe929973932a715152254e25896bd4"], ["nvidia-cuda-runtime-cu12", "12.8.90", "ba1368540d79d023f71652b7379b842f43cbfa320d75ce338b7b1e0fc741e8fa"], ["nvidia-cudnn-cu12", "9.19.0.56", "9daa20b61a743c551003c62b7528bf3f3038cafd555b1cdd241ceac24c6d8ce5"], ["nvidia-cufft-cu12", "11.3.3.83", "03af0be1f3d62e90bd7d544eaa2cf815cd0738aaeb55af896b5731c9fc0ba375"], ["nvidia-cufile-cu12", "1.13.1.3", "e6c35c5f837625a9262dae1e75ecf5b1a1d497143e05d7f3db467c8825a76368"], ["nvidia-curand-cu12", "10.3.9.90", "f6fe4f221e481bc11d8cb35de6dd681b37ac561b6ddb811941cd6b9aebe2ed74"], ["nvidia-cusolver-cu12", "11.7.3.90", "e5340dcd8c243d629c4419406bde2c4352ed7d6505f1245b9d260991a28941b0"], ["nvidia-cusparse-cu12", "12.5.8.93", "ce6105d4b51ac515ac3689216b4173d78b5a2c8ccc671de1ac2d9fca4042282c"], ["nvidia-cusparselt-cu12", "0.7.1", "2646b45c57b97659cd6ab998cde6728cbb6b196f899408e28e983ccaf6ad6e4e"], ["nvidia-nccl-cu12", "2.28.9", "2e3a6fe2eafb8cfde1ce4552bb88e33349a90fd63957f7cca113a181a5f7e14b"], ["nvidia-nvjitlink-cu12", "12.8.93", "4ae53e483ec1748b81718c79ba2ed9289dcafe6d4c3db3e029084096f7e504dd"], ["nvidia-nvshmem-cu12", "3.4.5", "12176171d4cfd65f00c475be8738756709082f5ba9dcc5819f762aebc8bbd7c4"], ["nvidia-nvtx-cu12", "12.8.90", "6f7d114109df1fdcd24855c60a1c57abf5b39a0e7bfbb4dae04a9a709d3011b4"], ["omegaconf", "2.3.1", "19b8f36bd68b88d4c7831de090b0db2f411ae439049d442d229861d0e821fedc"], ["opencv-python", "5.0.0.93", "9d962921dda3bcd35262bfe8bf5a561ed166ead54ae3e5a034cbea700bc42133"], ["opentelemetry-api", "1.45.1", "58c35fde8b3a4381a847f22f79b912499143d2048f84601e3184cadc1a113c7c"], ["opentelemetry-exporter-http-transport", "0.66b1", "42010f122cb846288a708a2f569ad4582c6696f36fdcd896cfb9852aa82a1f16"], ["opentelemetry-exporter-otlp-common", "0.66b1", "7ca7f36aaa878479bd2fd924bb3e22f99d05846649560d3b438cc6f1edbff189"], ["opentelemetry-exporter-otlp-proto-common", "1.45.1", "3a94362a2278c795d39240187ad534f8342c6accea547d9fa14febe4e73be993"], ["opentelemetry-exporter-otlp-proto-http", "1.45.1", "96ab6ae485a1dabf922f0467d8825ab6189730eaab9c61cb183ef02db61a8b4b"], ["opentelemetry-proto", "1.45.1", "81b25264ad57afe93a4d878da79eb95dfae65461f017078de568660812697951"], ["opentelemetry-sdk", "1.45.1", "cb070ebac0056f783d4242e24a52721b24bd853c9560911fded74c83495e4d77"], ["opentelemetry-semantic-conventions", "0.66b1", "81b4820d5b2beaa38e73a62a7ae1036e48ca3cde631658486949b9d750100a51"], ["packaging", "26.3", "39ed13b31ccdb768c1f1a205e5fbb4e75f76f49ffafebc9e768a207c07060dc7"], ["Panda3D", "1.10.16", "e17d3c791d571422a603b6c5d7171b445a9dcb930fcf719a8e4ea75b7dfb6b98"], ["panda3d-gltf", "0.15.0", "5c90d93995cc266c8f0f1430c9afb3980c4cbdff28fab28fe7d4d79aeb66b213"], ["panda3d-simplepbr", "0.10", "e961f08d142b4965b951faa042f3cf3d52b5a5a576a21a73f92b09a0787944a7"], ["pandas", "2.3.3", "5c3d57ba0ed652ed33bc3ffd407f46b87eb661a1fd697872e275247b4a7032dc"], ["parso", "0.8.7", "a9fc9efbc52dbb6fda9472ed8f72b59aaf4b51279c7b311772d246811f2df7c4"], ["pathlib_abc", "0.5.2", "9365af642dbea7ad808c391f483b104a7d21fee0be484bff4f3eb82e92cc23cd"], ["pexpect", "4.9.0", "2092ca7580cc6f18a8d049cf01472c7f65a3080d161a335c965a0e11178e92c6"], ["pillow", "12.3.0", "d178cdf25e90513ac168a18762712b6737d467e49909b8145e9a7fa194fbbb72"], ["pip", "26.2.1", "1967e7a61aee10a86cbbb8234e02975a2527f81c5f6ffe19f612ba7ba0fe6440"], ["platformdirs", "4.12.4", "a3ffc624fb118366ba1693a96c34775f72aed1a3e96ca4b960f93743f72b6a99"], ["polars", "2.0.0", "72ef8f9edbfd9d7718bba226bf33d9aed5708aa6166d7a4f0231824981fec03d"], ["polars-runtime-32", "2.0.0", "53327b6f683ed71e768fab09a315edef48b372149dabdb2bc7088fa3e3bb61bb"], ["progressbar", "2.5", "335674e9dcc4a054db14758a946f8e7fdf336ff4544951c98951ed5c1d3735ab"], ["progressbar2", "4.6.0", "40bf6267c00f39ca7868774ca1ba0856cb745fe59aa3c4bb13f36e8fe421aec2"], ["prompt_toolkit", "3.0.53", "1dd9abeaa697aa5cea54318ea63e3ad6ee65bc2b3e4e4c5874b31a0cd065e475"], ["propcache", "0.5.4", "c02ad6606ba21aa21f201feec3c5713c584223e007a6fece064a55a497c79e54"], ["protobuf", "7.36.2", "0cfc94a1f7667a968ed080dc9470fb023d31d5478589c2c323c5e9057d4ca416"], ["psutil", "7.2.2", "d67f605c727f4a4e46d7618a4bfc86cac945a5495e37c4c4a61ee86fed22df68"], ["ptyprocess", "0.7.0", "e7863a967aa86fd4a9c9f59882bd562f67918f7fc3b48e5cf8a52901e38d9fc3"], ["pure_eval", "0.2.4", "dd2bef24ecd65b720113eb809e93b582d74905b9500dd6fb094b233c8e5586dd"], ["pyarrow", "25.0.1", "c2dcf2fa7b2b8dc34341d235932b7329941deac039cd754385cf68de2ef04583"], ["pydantic", "2.14.1", "30bca09ef8da65f37c4fa9c3690f0b90a04e2d57662588c418c0818a6f11ab64"], ["pydantic_core", "2.50.1", "042bb83f35118973c0f85955fb1d48626ce34267e4a684a27e63648f0f45678f"], ["pygame", "2.6.1", "9a3c3a6225e0860b8a4205dd8675f81b871b986ea3cc2d918bdf5bec956b17d2"], ["Pygments", "2.21.0", "c7ad4b8e47e9a46d6bf375441eceaf1cfe001b96b3a409dd72398bb9d16b3fc7"], ["pyogrio", "0.13.0", "a3ceff18fac19ca3b3b6e8c051bc5b9c9b44e90c565beca29a47fadbf43e6444"], ["pyparsing", "3.3.3", "b7f0ed8782592b2c3e714c0a508aa39e99ca2b88fc18206e404e2af237d26b50"], ["pyproj", "3.7.1", "a2b8ea27e3e29be4c003850e655391009a34bf93a2b9aaf8de6d6e3a103741bd"], ["python-dateutil", "2.9.0.post0", "1876f5982b4e1f1137988181f354b10fe2f28886dbe4ee638a96f5ed0e02a70e"], ["python-discovery", "1.6.3", "00ae7f0ef0458b02ef047339e4fe4f578d102ca0cfbf5656e5b153fcd846a7ea"], ["python-utils", "4.1.2", "4c93a37d2862bec309f0340e2dd823b7a66e8a1a880fd23e73e88853031189e2"], ["pytorch-lightning", "2.6.6", "024410e21b2d64489e89836f62603ad1ad0d5af97af5d3779d4f0af253cd687c"], ["pytz", "2026.5", "90e394a2191424d1bdcd43a24580e67d1201df31de9aef2bec1fdc11fd9ca2f3"], ["PyYAML", "6.0.3", "cb890276e02f3e482232f5c91a958e43830ffe7d7f9c26109ce7d6249607c735"], ["requests", "2.34.2", "a47be584947e4de680d12f7ffb7f18dbeaa11616c63df937130b2a854ff47e63"], ["rich", "15.0.0", "89f352b7d5635a572c4d7541189ef9f82c1ae4b5e7f468a03ae35cd680fb4ee8"], ["safetensors", "0.8.0", "0bd272a413cbb8dcfb68ba3a42ef97f73e98dcc9a70785dcbb366036ead31c4c"], ["scenarionet", "0.0.1", "fa36cf0263d0d3a9a9b45a4731495f0a5a88ccf46110da9066ff235d25e7fd5b"], ["scikit-learn", "1.7.2", "58fa16f3e8b676f61862bd3b44046ddad7b85de0fc455b14038c54e055f155d2"], ["scipy", "1.15.3", "e5372c6fe03595e9d3dd6960d3fa23f0db13dfd6c26713f99e1c03ccb7fa1e68"], ["setuptools", "78.1.0", "041646535c96187f8702f727708f8fc44d85ffeb5c1ca190b8e18bdb71733030"], ["shapely", "2.1.2", "aabfbc3318856ab4e9121c5f0f7235b0783a56a99772a344f1339b69bed41163"], ["six", "1.17.0", "5fa0bbc20b0426d59bd09f011e1c92cdc63216baa92ca252550d3518a6ce4f2d"], ["stack-data", "0.6.3", "6d92455fc3d319f15c1f7923b6143b7a97820881a64b7e47b3aaa57a4cb0595a"], ["sympy", "1.14.0", "182823834510fd6a2ba388909a6ddd9b381d2aaf2671345e52b30837f0897ff0"], ["threadpoolctl", "3.7.0", "4c16b467882e5df4e73d66e3168fe80cb217d33c9fd872abafa6544f2c1cb3c3"], ["timm", "1.0.30", "235deb7526b71a43d78722cbc982cf663c73994208fefe04fe11f85e3a9239ba"], ["tomli", "2.5.0", "f7aa6ac753c285d76eed71ba65e7a47fd18636c311e073df8dfd8f73b3d9ce2b"], ["torch", "2.11.0+cu128", "3a19d922651aba2b8ef1ed70963f2668a73ee09a3b81dd347cbe5fe760c58240"], ["torch-geometric", "2.8.1", "51a600bbb951f4564b4ad512be6876abaf7fc2693f67255b657470c261a6cf25"], ["torchmetrics", "1.9.0", "8661b43df89bf19358858c2a9d170141cf25610091d3304d00e03abf40cba185"], ["torchvision", "0.26.0+cu128", "c245ac36feaef17c9d49dcc8cec5a9732d3f5586a550fec4609e438569daca5f"], ["tqdm", "4.70.1", "8074421818a7cbf729aa1d5663f29ba54592c4989f6db85706c1ace3f8e1e39c"], ["traitlets", "5.16.1", "aa4c02c1e9b8c9e326ce103138a886e432593a711c3aea313af56a5abb6c9f68"], ["triton", "3.6.0", "ba8ce6ebde073c751bf19ec5815f563b72e7e8d3de1484b01e21271d6922c787"], ["truststore", "0.10.5", "00eb4ea0f99fa0d83f65e9747d6eaa2d15529d6fb3600ba8d7328e9222a0a41b"], ["typing_extensions", "4.16.0", "64951562feccc6ed53bc5bab5a8a471e7bff2fa704eb84308e1bcb5255f4121d"], ["typing-inspection", "0.4.4", "0522c53935908afea08df2c7dc8c0965d859b0d72d0641ccb56271a1fccdda47"], ["tzdata", "2026.5", "424b4f6007cc7d8c96214c6db655cbe643334a99607a5e8d9f77bb8c23a28bee"], ["universal_pathlib", "0.3.10", "560a33e6d6a3f115ca7d57c6d421dad366b483c90f2ea41d2839a8efb337d385"], ["urllib3", "2.8.0", "4744cd4239c0c46c5881c2f4fe6a3dcc3ebf4a9520db9a74d9a215bd6511edf0"], ["virtualenv", "21.14.8", "85f7a0863362430a3df7aead13f5d32d5d918dbf40e1dee6641ba0c3651f0fe4"], ["wandb", "0.30.0", "585f59db85960a9f21b64db6b4cf75e7e297926f345e4826cf5c8e64ba3772ce"], ["wcwidth", "0.9.2", "17d7a5e46356765444eb0434cfc5df75b01c359fb17222796c779c29d23c71be"], ["wheel", "0.48.0", "ec113dc809e0b7c7cb0a5a86b665b17dd7ba5d624b92af3f0cc663754e8d6619"], ["xxhash", "4.0.1", "d094957b3215e0cba8db69470a113ba7f645d95bf445ea1d8b3f42ce393cac95"], ["yapf", "0.43.0", "0583c1f58ca91f4ad7ae24e3ccad754db851cd52be102f63e9a3d3f1d3214902"], ["yarl", "1.25.1", "6e77d981e949b14d07d0612c1a48044da4f4625778300379bf70b09c8f4495b1"]], "python": ["/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python", "3.10.22 | packaged by conda-forge | (main, Oct  6 2026, 23:02:24) [GCC 14.4.0]", "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"], "runtime": {"cublas_workspace_config": ":4096:8", "cuda": "12.8", "cuda_visible_devices": "", "device": "cpu", "device_name": "cpu", "numpy": "2.2.6", "threads": 4, "torch": "2.11.0+cu128"}, "branch_manifest": "37a9b45638766a86ea4c92fabe28f9f32695a749ba6c229771fa4264277191eb"}
def need(ok):
 if not ok:raise ValueError("precondition")
def sha(b):return hashlib.sha256(b).hexdigest()
def private():
 need(z.resolve()==z and z.stat().st_uid==os.getuid() and stat.S_IMODE(z.stat().st_mode)==0o700)
def checked(p,h):
 need(p.resolve()==p and z in p.parents and p.is_file())
 data=p.read_bytes()
 need(sha(data)==h)
 return data
def table():
 items=json.loads(checked(z/"files.json",ft))
 need(len(items)==56)
 return dict(items,**{"files.json":ft})
def verify():
 for n,h in table().items():
  raw=checked(z/n,h)
  need(stat.S_IMODE((z/n).stat().st_mode)==0o600)
  print("CHECK",n,sha(raw),"0600")
def runtime():
 need(platform["python"][:2]==[sys.executable,sys.version])
 env=P(sys.executable).parent.parent
 pk=[]
 for d in sorted(md.distributions(path=[str(env/"lib/python3.10/site-packages")]),key=lambda d:str(d._path)):
  r=d._path/"RECORD"
  need(r.resolve()==r and env in r.parents)
  pk.append([d.metadata["Name"],d.version,sha(r.read_bytes())])
  print("PACKAGE",str(r),pk[-1][2])
 need(pk==platform["packages"])
 print("EXE",sys.executable,sha(P(sys.executable).read_bytes()))
 print("RUNTIME",len(pk),sha(json.dumps(pk).encode()))
 for x in ("tmux","bash","nice","ionice","env"):
  path=shutil.which(x,path="/usr/bin:/bin")
  need(path is not None)
  print("UTILITY",path,"PRESENT")
need(socket.gethostname()=="newslab-server-241" and os.getuid()!=0 and z.resolve()==z)
if mode=="collect":
 private()
 result=z/"summary.json"
 if result.exists():
  need(result.resolve()==result)
  val=json.loads(result.read_bytes())
  print("RESULT",sha(result.read_bytes()),json.dumps(val,sort_keys=True))
 else:print("PENDING")
 out=z/"audit.txt"
 if out.exists() and out.resolve()==out:
  print("AUDIT",sha(out.read_bytes()))
  print(out.read_text()[-4096:])
 sys.exit(0)
runtime()
if mode=="place":
 need(not os.path.lexists(z))
 pack=json.loads(zlib.decompress(base64.b64decode(sys.stdin.buffer.read())))
 data={k:base64.b64decode(v) for k,v in pack.items()}
 need(sha(data["files.json"])==ft)
 items=json.loads(data["files.json"])
 need(set(items)|{"files.json"}==set(data) and len(items)==56)
 for n,h in items.items():need(sha(data[n])==h and (z/n).resolve()==z/n and z in (z/n).parents)
 z.mkdir(mode=0o700)
 private()
 print("PRIVATE",z,"0700",z.stat().st_uid)
 statfs=os.statvfs(z)
 print("CAPACITY",statfs.f_bavail*statfs.f_frsize,statfs.f_favail)
 need(statfs.f_bavail*statfs.f_frsize>1073741824 and statfs.f_favail>1000)
 fd=os.open(z,os.O_TMPFILE|os.O_RDWR,0o600)
 fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
 os.write(fd,b"synthetic")
 os.fsync(fd)
 need(os.pread(fd,9,0)==b"synthetic")
 os.fchmod(fd,0)
 dd=os.open(z,os.O_PATH|os.O_DIRECTORY)
 os.link("/proc/self/fd/%d"%fd,"anonymous.proof",dst_dir_fd=dd,follow_symlinks=True)
 os.close(dd)
 need(stat.S_IMODE((z/"anonymous.proof").stat().st_mode)==0)
 os.close(fd)
 print("CAPABILITY","anonymous link, fsync, lock and mode passed")
 for name,b in data.items():
  dest=z/name
  need(not os.path.lexists(dest) and dest.resolve()==dest and z in dest.parents)
  print("PRE",name,"MISSING")
  dest.parent.mkdir(parents=True,exist_ok=True)
  with dest.open("xb") as f:
   f.write(b);f.flush();os.fsync(f.fileno())
 verify()
 print("PLACED")
elif mode=="run":
 private()
 verify()
 os.chdir(z)
 for name in ("cases","summary.json","ONCE.json","result.json","mux","audit.txt","invented","runs","mock","dispatch.once"):
  need(not os.path.lexists(z/name))
 with (z/"dispatch.once").open("xb") as f:
  f.write(ft.encode());f.flush();os.fsync(f.fileno())
 env=dict(PATH="/usr/bin:/bin",SHELL="/bin/bash",LANG="C.UTF-8",CUDA_VISIBLE_DEVICES="",HOME=str(z),TMPDIR=str(z),TMUX_TMPDIR=str(z),OMP_NUM_THREADS="4",OPENBLAS_NUM_THREADS="4",MKL_NUM_THREADS="4")
 cmd="set -C; umask 077; exec nice -n 19 ionice -c2 -n7 "+sys.executable+" -IBu "+str(z/"sequence.py")+" > "+str(z/"audit.txt")+" 2>&1"
 subprocess.run(["tmux","-S",str(z/"mux"),"-f","/dev/null","new-session","-d","-s","cl1229c_evidence","-c",str(z),"/bin/bash","--noprofile","--norc","-c",cmd],env=env,check=True)
 print("DISPATCHED")
else:raise ValueError("mode")

'
