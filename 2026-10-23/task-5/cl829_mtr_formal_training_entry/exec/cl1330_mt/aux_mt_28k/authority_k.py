"""Administrative evidence only. No dereference of links, no tickets and no live data."""
import json,sys
from pathlib import Path
from intake_k import checked,eq,receipt,here,t5
source={
16: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md","d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md","264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"],
24: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt","a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35"],
25: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\RELAY_AND_PATH_28.md","3397e9f51d306ee42c98b30b1b5b9d532fad74633e8879cb1e5c55607dfe880f"],
26: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_RELAY_AND_PATH_28.txt","6709752846b30a5cd100870ef085b13528f5ca4b2ee5e49b05c150a7605f7aab"],
101: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\HANDOFF_MTR_WOMD_28J.md","5b389baf7aac62f156ac1bc5d0dbfcb969aa9bde6e07ca65ae2c094e5f3e0a46"],
102: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\CLAIMS_HANDOFF_MTR_WOMD_28J.txt","c5df0f1484b50d2a0e99bf7896eb390a15a13d66c1576284a142c452fd2898ca"],
103: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_TO_EXECUTION_28K.md","68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"],
104: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt","ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"],
105: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\intake_k.py","28c93607739311a92b154224f56f7ed11effe6d4ce1dc3d3af5e1995f73a2d72"],
112: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28J_r2.md","e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b"],
113: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_and_status_28k.json","4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb"],
114: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md","45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d"],
115: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt","2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0"],
116: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md","1f1f215757416fd93fe4fd218ad98f032422c539a7b30c359fd311af0ba702b3"],
117: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.txt","41db74348612c11857a41fa1321281c76a0a0213e231360b01ddc71b8d5cf2eb"],
118: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md","0dcedb9d21d2bb6a8d97fdc9d06a8d9f288d56f26e560a5322a1dedd4d52f369"],
119: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SPEED_FRONT_PC_20261228.txt","e8fd198bea3d74a1bff3d70110dab0860d339d86a691437af0cf85661c89b361"],
120: ["cl_mainline_coord_resume_20261226\\takeover\\CONTINUE_MTR_BOTH_LOCAL_20261228.md","e6bc702e26c3f797d7ecff58916fed1ecba29810349162e263db6e22ab0a7b77"],
121: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CONTINUE_MTR_BOTH_LOCAL_20261228.txt","bf28683da41876ac9f51f65236b66215156da1549892706774e6090ce8e2af07"],
122: ["cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82"],
123: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.txt","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"],
124: ["cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b"],
125: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CUSTODY_AND_ROOT_CONTINUE_20261228.txt","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"],
126: ["cl_mainline_coord_resume_20261226\\takeover\\MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.md","029141929ed4619c60b17e59a42274c6a8c8a79ddd25872e3d2ec50a9c28ed7b"],
127: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_ISSUANCE_AND_CHECKPOINT_PC_20261228.txt","d7de77cfd9a31ef12b6f6c04e20b250982cb9887c81fe6648c4dcd9998230945"],
128: ["cl_mainline_coord_resume_20261226\\takeover\\ACTIVE_GAPS_HANDOVER_R2_20261228.md","4df92e7cf400804ed2c3fb2c9e020fbc3743dcc9bfdc1ae243805b945fb93dc3"],
139: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_SPEED_JOIN_ROUTE_20261227.md","dfc387dca90a3fcf554f97955ffe7adbd0f0f0bdcfc07be33b0b3eea9182bae4"],
140: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SPEED_20261227.json","4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080"],
141: ["cl1347_coordinator_20261226\\HANDOVER_TO_CODEX_COORDINATOR_20261226.md","07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1"],
}
note=["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"]
def line(n,r):
    return data[n].decode("utf-8-sig").splitlines()[r-1]
if __name__=="__main__":
    checked(Path(__file__),sys.argv[1])
    data={i:checked(t5/p,h) for i,(p,h) in source.items()}
    for i in (23,25,101,103,114,116,118,120,122,124,126):
        receipt(data[i+1],source[i][1])
    current=json.loads(data[113].decode('utf-8-sig'))
    eq('28K user',current['user']['id'],'01a2bd39-4dcf-72e0-8644-7e1f2dcd3d0c')
    eq('28J recorded state',current['status']['mtj']['state'],'completed')
    prior=json.loads(data[140].decode('utf-8-sig'))['original']
    eq('scope source',prior['id'],'01a2b350-4264-7c02-8ac2-2d4207c8145d')
    msg=json.loads(prior['content'][0]['text'].splitlines()[1])[0]
    eq('scope',msg['answer'],'同意仅按上述范围取同源速度')
    for i in ('在脚本核准后','先用于 06 前造数核验','不传出逐窗值'):
        eq('scope limit '+i,i in msg['question'],True)
    for n,r,k in ((141,170,'C41'),(114,47,'C332'),(126,15,'C3017')):
        eq('same description, not additional dispatch: %s/%s'%(n,r),
           line(n,r).split(' | '),[k,'sha','T5\\'+note[0],note[1]])
    anchors=[
        (141,57,'还没有转到统筹，我没读'),
        (101,18,'只有 b02_45301.part 四处相符'),
        (101,21,'文件后缀不能充当实发号'),
        (114,5,'12746 号正常退出，已核收，原单已耗'),
        (114,9,'均过才可进入正式'),
        (116,8,'12749 号已经收两种支持的借菜单行'),
        (118,8,'检查件和交接件各限一次'),
        (118,8,'不能先取投影后又取一次'),
        (120,11,'不把自填状态、检查件摘要或检查程序当交接凭据'),
        (122,9,'读同一份副本一次'),
        (25,15,'仅读原植入行政独立副本一遍'),
        (25,17,'空白实件未开'),
        (124,11,'原诊断次数不续'),
        (126,7,'不得用同名替代全长与实际身份'),
        (126,8,'不能把本进程的待验物变成独立凭证'),
        (112,22,'正式批次仍同取'),
        (112,22,'原批联合带明确留空'),
        (112,14,'NDPNet 与 DenseTNT 共用的 CL250')]
    for n,r,phrase in anchors:
        eq('C%d L%d'%(n,r),phrase if phrase in line(n,r) else '<absent>',phrase)
    print('ADMIN files',len(data),'pairs',11,'references',3,'clauses',len(anchors))
    checked(Path(__file__),sys.argv[1])
    print('ADMIN K PASS')
