set -euo pipefail
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
export CUDA_VISIBLE_DEVICES=''
date -Is
/usr/bin/nice -n 15 /usr/bin/python3 -ISB - <<'PY'
import os,stat,hashlib,json,re,sys
from pathlib import Path
table="""ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/__init__.py
edfc48d63acdefafe5cff202374a6cf8ed06ffb327f01b55052352b0ddb74b50	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/base_object.py
045cf9f8d3324c6ddd17acbff1b2632c06d4ab094ccb1ebabe9752a86adab77b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/base_runnable.py
a06a11d2b08a4b0688db6655a6e32202ed631196dc4766ef763efe939d5e9c80	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/configurable.py
b32c13f9a5d3d7b2ae51d6e1ac1869e5516ba5ed591f6645b5dc478d131ab206	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/nameable.py
bdbf86117caea90490199c9fb6e269faa475f6e67c1b2031fafa39de5cdbd83b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/randomizable.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/__init__.py
3a2934e069478376b2645c9b4f28c04fc74e6a0c42f32b8e1f8441f1d04a5286	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/algorithm/BIG.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/algorithm/__init__.py
aab0118706f821a75f17c21c744ba5b07b2e3d3a134d29cdf5026d134a2204fa	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/algorithm/blocks_prob_dist.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/block/__init__.py
d8a5b19b45f7d97686cb73f4a7ca25e02f6801e5b2528cb3d07a1929e486ae74	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/block/base_block.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/buildings/__init__.py
cc49848cf6b9275316428510289686ff7d0143ae8f71f462beacf9fa4064b7ba	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/buildings/base_building.py
c548a2f9ef0b627874b0481f8bb40502b0d5e6a4c4f0d1a31d2452fbca4dbc51	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/buildings/tollgate_building.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/__init__.py
7dd0622bc976d463da2cefe087c201eddedb910cc76ae2536e50ee08c50eead9	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/abs_lane.py
45ddd24b4746313e4e5fd6d49548f041a2c891df8761624c8c185a5955c5be51	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/circular_lane.py
b7fd253fadbf38727c5c6c818d50fcf87e7d002330f1d297a89efa7899dd6514	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/extension_lane.py
1004f9a666a4a7e1b36fc5352a8cf246b02b71d579a76b9ece71476210ff8179	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/pg_lane.py
07fe683c0afe0de505a653d04456a3ab8ef80c7f2a1458e23d194356a351d1a6	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/point_lane.py
8f8f3a95d2af3dbdcfe7348cab516417a18b2dab9bcbade56fe5f31fa5bf31bc	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/scenario_lane.py
b27f2def9aee09fd2fa8465e7b51c9c549e2d40ff34e6892f898fa70d7b7552f	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/lane/straight_lane.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/map/__init__.py
2f1b60cd529aa495e871de8a79490abbc26e7e032b9c7683a773bbb98682ec91	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/map/base_map.py
fccc165ea6c606ca8e06f41efd30f259ed37a6fd8cc1c471a315f65514971eb1	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/map/pg_map.py
1cbf1dc959c9418a9c720da9b46812f93cafe344d7ef296183b65efd8f2c79fe	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/map/scenario_map.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/navigation_module/__init__.py
d35a4ef42eed6ee67659aa36d3e23a87e60fd41b6a8ee6ee5ca4024e6a84e293	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/navigation_module/base_navigation.py
a423fdc5238d95aa4d1e01c6d614eff231d9e40fc24d40e7828c6874da05388f	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/navigation_module/node_network_navigation.py
189384b2a35168c50baa3adc7eba72ed28ab131372101115b731d653cf3c9014	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/navigation_module/trajectory_navigation.py
b87325023e7612913a24c447e8d4612f438595e7b8a357455db962fa4085134d	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pg_space.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/__init__.py
861858636b46562d6037a094108fe4579aabb9a51f7ada3af46d804e9d556f58	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/bottleneck.py
7443da1a058823eeb7a7194c158d44559d919a2f3c3f4ef93ad0992c6f9414b8	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/create_pg_block_utils.py
f5b5b1a0080afe0a17a6fceb6d2f78533b1b71fad227f21399ef6adb18c62e7c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/first_block.py
a7bbea7eb9d2d8d03d0ca2119d00e842e28b7ef7243bedccb43c47b688b8b220	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/intersection.py
2245cdd893d01fe8bdf3012bdfa5a39669dfdd110d5aa8aa3e1e83b93b646c5c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/parking_lot.py
11364fd0efd0fab40fd2b57edd93c07cfad629fa5388bb75aba88059b0c6ba9f	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/pg_block.py
9133056b328be063f80c9b37484a2654f988eba5bb8079aa2ef24f9c4bd57101	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/roundabout.py
76893e40157df3de89020d0d62964d6137a93df044db07a2edc6721d352ce900	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/t_intersection.py
36c470c4653c17db77dc41bd7b58982a0931e05af2b7e4fbfef9a921909abaf7	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/pgblock/tollgate.py
140cf090282f1066c536b482fb35afca2f45830d0c784a27d180a1918553fd72	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/road_network/__init__.py
66b3fd5dcfdedeb782ba4c9ce5f6e276db996e4f2ea7ca35c710b7caf475a4fc	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/road_network/base_road_network.py
148115bd18fd2f011df2b6766b8eadbec7d0705ff06e985974f3df5c3ce4f3d2	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/road_network/edge_road_network.py
73f8f6790883122fba745c8659ca5e86a52746d5a0b8e4274ebc63c4bb3ab043	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/road_network/node_road_network.py
4269c68188f845812b57d9bb7ad57483627b1ea2d1632f33d6162df24db4a346	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/road_network/road.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/scenario_block/__init__.py
5c0a15f697f9d4fc3ac8a270d32dddef630a79a1c004e3c71a4b0cdd5d538b33	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/scenario_block/scenario_block.py
ab2e21073c8d52951a7efe6b9194442b988e75cfec4e1b8497624eba41444362	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/__init__.py
d4da7c0880ab905c2e3b0917ec4290917b67f75448a0ac4cba48e463ea8bca46	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/base_camera.py
dd06b7614dc0a9aa0112690ea9117c6ff7658296f97f9ae7e0c0b1bdd1fe0249	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/base_sensor.py
a43dbe77583c254774ce3304938a47b301c274ab61a2b50ca7626def0b7cc3bf	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/dashboard.py
7e814958c7127160d5d0f54cb643f4497187493e316b453f0e9c82551f47d8ce	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/depth_camera.py
ab12f0b9fd9ed9e5262d42c99294e007e20b361499767eee6dc527fb4eacfdf0	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/distance_detector.py
a48e02d5ab49053b005fa4829db343af42e6e637f6c87e7ea84ce1cc7ef9683c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/lidar.py
0c61ab24d8cd9b364cc55488d7b2d9530c5ff1fff083a9fbdbaf5a0a39548f40	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/sensors/point_cloud_lidar.py
1e2db859ad6d5b0db195cc7f970ea0155cd95b88c4c6944d71c7ac8b3453c440	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/static_object/__init__.py
e1a702a292a872f1b3fb16267e87036989948985430965f679b8996de581b4e7	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/static_object/base_static_object.py
079227c2283e862d1ed5b0db895196ab023303e41eaf93de8dddf1f2e8b6afcb	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/static_object/traffic_object.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_light/__init__.py
83ae8a488a2155693b0a0ed13fd9e9b4ce053d79fe00c891a19c8e21833b079a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_light/base_traffic_light.py
2e0aeef9e9d3edb7016836080167a89a5eb6cf9f6416d788107723482704c621	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_light/scenario_traffic_light.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_participants/__init__.py
02f87d72c00aa5ec1ec30044a4eb4c9258fa9068f55df62002f73c1f19cfc08f	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_participants/base_traffic_participant.py
a0fa4349d7ec86791d103b79d4d15cff6eea724218fce605933b2f4d1b66c2d4	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_participants/cyclist.py
6f854e9f3165aef3d8bd78a726669e16515098238c65ea9d5e81a08a7bcc508a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/traffic_participants/pedestrian.py
3ccbed25d6ba9114633ecd260447e50d20cec3c9c2e407c7128d454353177300	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/vehicle/PID_controller.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/vehicle/__init__.py
1660147eddb47faa8c2496bbef37ce369f6f82406a563cd34db7d9d9e4256f5a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/vehicle/base_vehicle.py
3f1491b5198865cfd1d58368586670164919823322412dc0dee4e2d052ffba5d	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/component/vehicle/vehicle_type.py
e3fe2e57791ec62257e08da9fab7ac5a878349a148454647da86fd394243bed6	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/constants.py
b8d03753650c21e8346f86539bae0bf9b9c0112e5e3d3f5823de685111e3adb9	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/__init__.py
e3897fd1da2d6d50bf6eb1b1dc7cc590a27d289bec70c590ba9b136978484d7a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/asset_loader.py
7b0a4840bfacfedb1084717627d3aa9666aaa3d022e8c0f0ca29320e293ea727	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/base_engine.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/__init__.py
34427cdebcaaff7563c1bdb69a1681f9a7144bdf2fe9a919ad3cba152295ac4f	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/collision_callback.py
82caab2cf046a73b197de2cdb8d80f973a9d2beec0c38fb359055632cfb92347	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/draw.py
b01fadf2de0a381d2fb9bb2775162012f587c5be07f5cef1696ba4d593c149cf	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/engine_core.py
a0cfa5887eadcbf7e012bc18dd67ea80ae4a7afc91a86bf8471a05178ddc83f1	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/force_fps.py
acf092a3ac60cf3ad3e462cc96847ff363ccba1bbeb1f4b3b4986b4c1657e04c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/image_buffer.py
f3262e51bd58adbe11d5cbfb4aa089b14c3ec4d15fa2d0ca9da3826973eb8360	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/light.py
33e536e0cae86902aa5792d5dbbcfd340d995170b2b8e3d55d10436d094b7546	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/manual_controller.py
b0926be2933f8776c45f86163fd489775ec3a58a0872d90dbf0312ab7c06bd24	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/onscreen_message.py
1993107affbe4a5bb1c36c6afa9988182b5c3fb72588a05a33291784e283abde	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/physics_world.py
2ef41669565d43eb83d3f2b3d5876b9303a321b74179a760f537a87936421f32	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/pssm.py
f7a071eefc814c9584594398c8a1e4c645e12ccbb1b58ebc4a747f3e09abc969	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/sky_box.py
4a46210b6a436ba34c8b421a9af21b0be3ae374583d7c5bbdf9a6ebfba0d877e	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/core/terrain.py
8cd26557b67bc58d7589cbc3f84f8af7682e8730b0d8423ad0bf17f3280ef8c7	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/engine_utils.py
a158cc43c0872d4980b1bf4d12ebf3511966c45e45cecfc9772f33aba0e96fa0	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/interface.py
8f400703706c36de267a3616c7f933bd33c66aa70f449b92d3e2dc9024ac7918	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/logger.py
2123960d38445d86673cd0da69deae928a4dd9d3fa39911f4323840bd71537ab	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/engine/physics_node.py
91f69d40cbcbc4055822759a2452ec4a439fa769e3ee53fa645abb42615370f5	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/__init__.py
0042109064d2a5b547d78b0a3f1a7a7f231e4e9fb615712f6fe599124304e3f3	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/base_env.py
f82bd8536e946431ef7aed5f025a79ccf4b296c82c81bd1d52d0b4d11c80ccd2	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/__init__.py
a59293b3e7983cdabd7f855226162689bd86d2e511a56a0aaf89e3a64b71038c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/marl_bottleneck.py
3af4fa99051f6ab68e09a14b7a4fde63189f39225eb6dd289465d9fef8396f37	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/marl_inout_roundabout.py
a3acadb7703463babfe14ba74caf4105618d6ddf6a3edc51092f82ba239c7ddc	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/marl_intersection.py
32ec60d0e845d192d4214791eea79fb98ae3c324e32677102c2211b7b2e4b3b2	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/marl_parking_lot.py
4dba2f1e7f08028b220a4efd358ed2cdadf95238c20f5d3c4e9f20f3d2ee2a10	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/marl_tollgate.py
11e60b34e9f82146d2f3324f29a91dc34c59cb23f0830b6a8443c6435a052006	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/multi_agent_metadrive.py
9b18b079aa539f4d992032772369aa04fabf6dea834819898ab280d3cbb6e7bf	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/marl_envs/tinyinter.py
1b2903c5172ff7a432b10b437bd74092be388805d64e5846e807cf60eb6c0f9a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/metadrive_env.py
529dd270847d2fec7e27b4a20ae9d4603c985ec132a1ad17a93503b5071367b7	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/safe_metadrive_env.py
b00b97d2b5df63b1037adc4cff93f04bb7ccd44427d694581a50f5128080f713	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/scenario_env.py
c3dc4dda410ac9352d87d0a5a830b2fbab20d545596a892341dd42b88643d265	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/envs/varying_dynamics_env.py
53889dbc95f9f4c93ac4eb9f27c2e2dc0078324b7cbf7852d6595815af3b5437	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/examples/__init__.py
c0026655f36f33e0fa9cfc03447a3fb8560c0ed5504371196b60146747d5351c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/examples/ppo_expert/__init__.py
c1d14f58e871c8d4363ac7d4fe4104fd5bc5486e7dde3e4450f1871e5371de77	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/examples/ppo_expert/torch_expert.py
9088c0c6221dfdfeb3496a2dec2057ad66475f2b8ba853b00f9451d7780be92c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/__init__.py
4ab10b8ac3f53da72299132360e004550f4f6796d838b70295655946b2c42052	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/agent_manager.py
438f23ab549063eaf2ece3b6f829a7486a665f90d96bee231d5a13ef7afd4cba	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/base_manager.py
dbd93ca1d05c67528fba2920b294522cdd575f573d4189be1ff50d8aaf7bc9b4	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/pg_map_manager.py
f9205e6e80f7f3e9a8d9ca50fa0c7609c67b4203adcfd6abd95a7e8b5e5b03ec	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/record_manager.py
f223eac5f4038811c8a345f76e50269b84d02dd6176cd732a77157bf17dc635b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/replay_manager.py
fa0bd88f758fc5f66fafa9e6249d5d121b25ed4ad8599eee601a758f15d18441	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/scenario_agent_manager.py
4dcaec9ef1927f79a8589b5cd7e822e0538a862bb22c674814790e46e292078a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/scenario_curriculum_manager.py
158ad7fbc5dfa17e24b89f9958bbfcfd2fd9c8f36a7665236eff71325d58c37a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/scenario_data_manager.py
76efc0549b4ae2695e5d25896c4036b4a5f2f62905af9139b56f7edc2f2e0e7c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/scenario_light_manager.py
742f567b8741cf0f0493665713426b25570e948b69fa2c30a2ed31fc99be1aa2	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/scenario_map_manager.py
66bdb19998ed29c7cfe90960b6aa5c5f0d523a0913fd49084c487cfa602ea484	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/scenario_traffic_manager.py
4f9a3542034900296bbb954dc87ba8660bb02917d4801ecde824ad5861d16d6e	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/spawn_manager.py
188b83f0ab5ab2694cf3c6730f6946d7e82c15a4536c3c5c61e2935447ece032	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/manager/traffic_manager.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/obs/__init__.py
d66c8c1acdead2f00a96167ac813c1b8ea1bcbcc4e49e76342b1993541994993	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/obs/image_obs.py
4b205522e3a1520a4683240cf716c10701a1bf5ec321acd6a6b19fe9af85e146	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/obs/observation_base.py
2bf137e9f19388faa12069b93537b4d4f69cd1eca3d123c014637c8954c05c82	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/obs/state_obs.py
3ef155454fe7f8941c36afe89b769ee5d6ae28babadab925b8e220af944f54bf	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/AI_protect_policy.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/__init__.py
c2300e32176be248a7e07e4ed1a5fb467ab37cb85b44d345c806a4f6a315fa1a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/base_policy.py
1bf54b96e14d75d67fc180344541b2e221746ab120cc308f63dda74735e74e6a	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/env_input_policy.py
da2b8b4b55db2dd30b10e3c7ae3951c60c4cfd646f58d3039a5b6fbdf1431cbd	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/idm_policy.py
592af17881e93f90fc21f86c6d865877a3fb2fd1235011022003ced5690d477c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/manual_control_policy.py
b93fde38a5530da81533d415be45779d5ad3b9dc4eada3389839a43013f45238	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/replay_policy.py
68aaec153edc9bb6f17b5199531fdd23a1aba824fdcc6c6f2e99a2f036b42a41	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/policy/waypoint_policy.py
ca30eee59223a8f677a4b8ea823bae1f84f356fc003c2817216fe4c84a1da95d	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/pull_asset.py
fbc6d866b212ac7dd21893c9a9c44e4a0f2cf98bcc3ff3c00a3c7e3e1600747c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/scenario/__init__.py
b478fea69c85762ba8f5bafe902965664f3f6e776c2ca22eaf0ee505e68d952d	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/scenario/parse_object_state.py
f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/scenario/scenario_description.py
e959fe703397ae9889a4d37605d1cec1bdcb381acdaee2229748cdcf1caeab81	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/scenario/utils.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/third_party/__init__.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/third_party/diamond_square/__init__.py
e7c2a51132cc9281cffa516cd6fd0ffe5f3ae417fc9f49faa2f1a4724126d05b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/third_party/diamond_square/diamond_square.py
5054dbb281cd3189d9bf4a20f8843b11a4ab1bc98f386ca2c7d901708c57998e	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/third_party/simplepbr/__init__.py
229608ddf8ff6f8e21165c5df374ec529b1435512e33cf119bf0071389c0e962	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/third_party/simplepbr/version.py
fe56f9c36c44c81eae386ed007eb7a9c1812777cd56c73d39109e4b728648a97	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/type.py
78d04bdbe1429e42e391a42a611150b8623155648866371f1e0877f23ccbfe35	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/__init__.py
ac73cf06af013ddf12c14566692028783b0fd2617b3dde963a5227280b3d9d9b	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/config.py
a2bf8ba276852e6f086f5113cbae5465d99c5bcd68f503f70b71d71f960e940d	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/coordinates_shift.py
b4175303b657f4ff7d235ad2da597f6804e655360e8cd453f0f2afc3e0ff4f70	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/cuda.py
c6db89445d16c5459f3d1293625f984a7c00410a730c3388876f60d761650dea	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/interpolating_line.py
0f96c6f59e9141cde0e6c3e4acfee8656a6062c9821056eceaf2d79a182679ef	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/math.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/pg/__init__.py
de480d4409eec435110791b5f9419cec3d00b89f2bf8eb267083fba7fa1eb0f6	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/pg/utils.py
7914e075cd8a512cc678931ff5faa2950ab829b892922250b8dc5f1bc40a87cf	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/random_utils.py
48fd71c251f2861e5b0320ffcf5772c3b816698ed41d9f49a338146348993b11	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/registry.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/shapely_utils/__init__.py
1cbff58cdb0790854b8c3aa422fedb043b5ca4e59b2c49fc3ff50d1949605b52	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/shapely_utils/geom.py
4990c51634fdee0d06842673f74f8b9aa7bd75b3a5ad5481855f7846394cf7e3	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/utils.py
2e45e22493352097ab63605645c30c84a43a3a84217f02f94ad169545731825c	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/vertex.py
2dca16ab465d3e5d18808f45b4beb83d251dc2f4a065262874848e8be7ad5245	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/utils/waypoint_utils.py
9e066363d96855b041e09effb8731de19d02406ca4367c8824ae94b633ac91a7	/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/version.py
9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228	/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py
e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5	/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/common_utils.py
"""
phase='inventory'
def require(x):
    if not x:raise ValueError()
def sha(b):return hashlib.sha256(b).hexdigest()
def snap(st):return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns
def regular(p,h=None):
    s=p.lstat()
    require(stat.S_ISREG(s.st_mode) and p.resolve(strict=True)==p and s.st_size<=100000000)
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
    with os.fdopen(fd,'rb') as f:
        require(snap(os.fstat(fd))==snap(s))
        data=f.read()
        require(len(data)==s.st_size and snap(os.fstat(fd))==snap(s)==snap(p.lstat()))
    if h:require(sha(data)==h)
    return data
def show(**kw):print(json.dumps(kw,sort_keys=True),flush=True)
try:
    require(sha(table.encode())=='ef9d27aabcbd682ccb7a6f4a5defe36f88fbf61b406501a091ef029422d494b7')
    root=Path('/mnt/evo/thsxw/unitraj_av2_v1')
    env=root/'env/miniforge3/envs/unitraj_cu128'
    base=Path('/home/thsxw/cl870_mtr_5090_short')
    v=base/'venv'
    pred=v/'bin/python'
    real=env/'bin/python3.10'
    phase='configuration'
    cfg=regular(v/'pyvenv.cfg')
    lines=cfg.decode().splitlines()
    require([t.lower().strip() for t in lines if t.lower().startswith('include-system-site-packages')]==['include-system-site-packages = false'])
    require([t.partition('=')[2].strip() for t in lines if t.partition('=')[0].strip()=='home']==[str(env/'bin')])
    show(pyvenv_sha256=sha(cfg),bytes=len(cfg),base_bin_match=True,system_site=False)
    phase='interpreter'
    require(pred.resolve(strict=True)==real and os.access(pred,os.X_OK))
    binary=regular(real,'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    show(predict_target=True,binary_sha256=sha(binary))
    phase='paths'
    pth=regular(v/'lib/python3.10/site-packages/runtime_read_only.pth','ff723a49038b765d0788202752e0e8824a7fc567b9c93e2f241b86a51d73d829')
    extra=[env/'lib/python3.10/site-packages',root/'repos/MetaDrive',root/'repos/ScenarioNet']
    require(pth==''.join(str(x)+'\n' for x in extra).encode())
    require(all(x.resolve(strict=True)==x and x.is_dir() and os.access(x,os.X_OK) for x in extra))
    show(pth_sha256=sha(pth),paths=len(extra))
    phase='sources'
    rows=table.splitlines()
    require(len(rows)==165)
    for i,row in enumerate(rows):
        phase='source_'+str(i+1)
        h,f=row.split('\t')
        require(re.fullmatch(r'/mnt/evo/thsxw/unitraj_av2_v1/repos/(?:MetaDrive/metadrive|ScenarioNet/scenarionet)/[A-Za-z0-9_/]+[.]py',f))
        regular(Path(f),h)
    show(source_count=len(rows),source_table=sha(table.encode()))
    for key,rel,h in [
        ('MTR_dataset','datasets/MTR_dataset.py','4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c'),
        ('base_dataset','datasets/base_dataset.py','c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'),
        ('attention','models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so','7d8a32b7a3327007c8fc3a89b41cd62e70b5cbc0e8896fc4c3c6c8e08d86fe59'),
        ('knn','models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so','e6ed8edadf30861198ca9cfa6e45c8e402d2aca5dad4bf36f587910652d64789')]:
        phase=key
        regular(base/'src/unitraj'/rel,h)
        show(module=key,sha256=h)
    phase='parent_link_only'
    legacy=Path('/mnt/evo/thsxw/womd_train')
    require(legacy.parent.resolve(strict=True)==legacy.parent and stat.S_ISLNK(legacy.lstat().st_mode))
    require(os.readlink(legacy)=='/home/thsxw/cl829_evo_relocated_20261202/womd_train')
    show(parent_link_exact=True,member_lookups=0)
except BaseException as e:
    show(hold=phase,category=type(e).__name__)
    sys.exit(1)
PY
date -Is

export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
/usr/bin/nice -n 15 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'PY'
from pathlib import Path
import sys,hashlib,os,fcntl,json
r=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
d=r/'code'
def checked(p,h):
 assert p.resolve(strict=True)==p
 b=p.read_bytes()
 assert hashlib.sha256(b).hexdigest()==h
 return b
try:
 fd=os.open(r,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
 fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
 manifest=checked(d/'PACKAGE.tsv','28a68fd2cfcbf6855a1fee674bbb5073cf59235edc0b2c0fd13d1ad5e892ce86')
 for ln in manifest.decode().splitlines()[1:]:
  h,n=ln.split('\t');checked(d/n,h)
 st=json.loads(checked(r/'START.json','c8cb28e252711c7d0fbda3fe01f34c220f32df001b68e07fe6a3d54d76c5239c'))
 sys.path.insert(0,str(d))
 from cpu_origin import spec
 from origin241 import tables
 from metadata_only import inspect,fingerprint
 _,inputs=spec(*tables(*[(d/n).read_bytes() for n in ('BINDINGS.tsv','ROOTS.tsv','IDENTITY241.tsv')]))
 state,count=inspect(inputs,mounted=False)
 print('metadata',count,flush=True)
 assert count=={'ok':407} and fingerprint(state)==st['metadata']
 print('original START metadata match')
 for ck in ["/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0016/checkpoints/epoch=040-bc48603ed12b14ec1.ckpt","/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261007-a0008/checkpoints/epoch=040-bc707b8aed7014791.ckpt","/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261008-a0004/checkpoints/epoch=040-bc75ecbce4eb34e50.ckpt"]:
  for s in ('','.tensor_digests.json'):
   p=Path(ck+s)
   print('ckpt side' if s else 'ckpt',p.resolve()==p and p.is_file() and os.access(p,os.R_OK))
except Exception as e:
 print('STOP',type(e).__name__,sys.exc_info()[2].tb_lineno)
 sys.exit(1)
PY
date -Is
