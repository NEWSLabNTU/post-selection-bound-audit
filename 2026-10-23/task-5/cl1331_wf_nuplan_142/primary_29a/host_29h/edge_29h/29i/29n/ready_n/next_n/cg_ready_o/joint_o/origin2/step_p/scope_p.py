"""29P, bound local stationery and source files only. No import of application code."""
import hashlib
import importlib.util
import importlib.metadata
from pathlib import Path
import sys

BINDINGS = [[7100,"cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md","dda09333b57c1af86d934317f0d4e930d5737d432f5acce12ef778d0e31c4cd7"],
            [7101,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt","1820c8d0fe00e5294b06ea175ffa328175cd789737fb441bf3e768315898789a"],
            [7012,"cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
            [7013,"cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
            [7014,"cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
            [7060,"cl_mainline_coord_resume_20261226/takeover/records/owner_CG_real_29o.json","39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760"],
            [7022,"cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md","b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"],
            [7040,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt","ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"],
            [7002,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/HANDOFF_ORIGIN2.md","10058159ec3e6d35c0b8f2537734b23073d0e0df31600bd29d7fe0a46f05bb4c"],
            [7027,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/CLAIMS_HANDOFF_ORIGIN2.txt","91f592d9f355c0314575db5bc31ea2791dd7d430b47716b69532d1d73965b247"],
            [7003,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/HANDOFF_CG_JUNCTION_O.md","8d074f7e534090369da13bd4ad30952e3a3538b447c51cc1f48255b100dfe2ec"],
            [7028,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/CLAIMS_HANDOFF_CG_JUNCTION_O.txt","4da5eed5719d8e52dadfb495688acf4a35e00418b90c815584d31578de42cee0"],
            [7025,"cl_mainline_coord_resume_20261226/takeover/PRIMARY_HANDOFF_BOUNDARIES_29O.md","5bef7d1a67c87373914260620fb59132351e6210bf59893e08918cf9666f1d23"],
            [7043,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_HANDOFF_BOUNDARIES_29O.txt","8877e07076a1b2d4009fcf7bc14c0d3e196d7bb5b2266caca12269437f260054"],
            [6181,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/cl449/worker.py","15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30"],
            [6554,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/joint_o.py","05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5"],
            [6654,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py","a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"],
            [6825,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/child_o.py","3e716f2f3196689fe3bbf69330f983092a1f7746d1dfa6e2a940ecf756c5cd29"],
            [6512,"wayformer_posttraining_ports/policy31/cl1206_7b/fit241/code/frozen/cl131/cl131/common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],
            [6405,"cl958_reviewer_tools_v6/r3/gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
            [6425,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py","fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"],
            [6426,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py","504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"],
            [6830,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/CONTRACT_ORIGIN.md","d2c2c9a79c56cdc0e6ae835e60f09870c6067912909d2d20a8f82f532efa0e7d"],
            [2034,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/junction_o.py","4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b"]]

def check(name, actual, expected):
    print(name, 'observed', actual, 'expected', expected)
    if actual != expected:
        raise SystemExit(1)

if __name__ == '__main__':
    check('scope_p.py',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),sys.argv[1])
    by_num = {n:(Path(p), sha) for n,p,sha in BINDINGS}
    for n, (p, sha) in by_num.items():
        check(n,hashlib.sha256(p.read_bytes()).hexdigest(),sha)
    for doc, receipt in ((7100,7101),(7022,7040),(7002,7027),(7003,7028),(7025,7043)):
        lines=by_num[receipt][0].read_text(encoding='utf-8-sig').splitlines()
        check(receipt,lines[-1],'RESULT: PASS')
        check(doc,lines[1],'draft sha256 after fill: '+by_num[doc][1])
    print('PC runtime',sys.version)
    for name in ('numpy','h5py'):
        spec=importlib.util.find_spec(name)
        print('PC local capability (informational)',name,'absent' if spec is None else importlib.metadata.version(name))
    print('PASS',len(BINDINGS),'pins and 5 document/claim pairs')
