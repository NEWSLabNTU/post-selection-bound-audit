"""Reuse the previously audited immutable offline data and original code."""
import os,sys
from pathlib import Path
HERE=Path(__file__).absolute().parent
WORKSPACE=HERE.parents[1]
sys.path.insert(0,str(WORKSPACE/'outputs/objective_ablation'))
from local_support import config,panel,feature,feature_path,verified_gain,require_alignment,SNAPSHOT
from cross_backbone.common import read,write,sha,digest,save_npz,commit,verify_commit,load_npz,write_csv
from cross_backbone.train import ranker,scene_loss
from cross_backbone.features import select
