from pathlib import Path
f=Path(__file__).resolve().parents[1]/'drafts/B55_draft.md'; t=f.read_bytes().decode('utf-8')
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
a="The plan's digest was recorded before the first run [C50]."
r(a,"**One write outside this dispatch's folders.** Since 01:07 a read-only recorder of GPU1 runs in tmux on 241 and writes to `wf_p7_cl1020/observer_gpu1_a01` [C51]. The ground is the owner's word of 00:47 to move waiting tasks into the server's tmux, and the write line for `wf_p7_cl1020` in release CL1058 [N01]. It ends by itself after 72 hours. Nothing else of mine on 241 hung on an SSH connection.\n\n"+a)
r("C50 | sha | @REC\\PRE_RUN_SHA_CL1055_PC.txt | @SHA\n","C50 | sha | @REC\\PRE_RUN_SHA_CL1055_PC.txt | @SHA\nC51 | line | @REC\\START_RECORDER_241.txt | @LINE:RECORDER | contains \"parent tmux: server\"\n")
r("WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_*\n","WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/rehearsal_cl1055_*\nWRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/observer_gpu1_a01\n")
f.write_bytes(t.encode('utf-8'))
