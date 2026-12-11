import pickle
import zlib
import json


data = pickle.load(
    open(
        "temp_config/ex_list_nuplan_val.pkl",
        "rb"
    )
)


target_scenario = "48205abaf8545c93"


for i,item in enumerate(data):

    sample = pickle.loads(
        zlib.decompress(item)
    )


    # 打印所有信息看看
    if i < 5:
        print(
            i,
            sample["token"],
            sample["iteration"],
            sample["timestamp_us"]
        )
