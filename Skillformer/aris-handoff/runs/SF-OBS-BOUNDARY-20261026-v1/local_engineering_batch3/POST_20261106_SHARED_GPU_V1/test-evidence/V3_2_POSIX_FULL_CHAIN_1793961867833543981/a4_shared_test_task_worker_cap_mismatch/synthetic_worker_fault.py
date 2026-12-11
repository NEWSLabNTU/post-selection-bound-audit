import sys
sys.path.insert(0, '/mnt/d/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_SHARED_GPU_V1/test-evidence/V3_2_POSIX_FULL_CHAIN_1793961867833543981/a4_shared_test_bundle_worker_cap_mismatch')
import a4_remote_stage_v6 as stage
import formal_training_run_v5 as worker
if __name__ == '__main__':
    observe = worker.observe_gpu
    def wrong(cap, phase, directory):
        observation = observe(cap, phase, directory)
        assert cap == 2048 and phase == 'startup' and observation['decision'] == 'PASS'
        return dict(observation, cap_mib=2049)
    worker.observe_gpu = wrong
    raise SystemExit(stage.main())
