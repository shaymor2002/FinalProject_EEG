"""Validate the Part 1 handoff without downloading data or computing the index."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def validate():
    ids = np.array([f"Subject{i:02d}" for i in range(36)])
    channels = np.array("Fp1 Fp2 F3 F4 F7 F8 T3 T4 C3 C4 T5 T6 P3 P4 O1 O2 Fz Cz Pz".split())
    primary = np.array(["Cz", "Pz", "P3", "P4"])
    plan = json.loads((DATA / "analysis_plan.json").read_text())
    require(plan["primary_channels"] == primary.tolist(), "Primary channel plan changed")
    require(plan["fs_hz"] == 500 and plan["condition_segment_seconds"] == 60, "Sampling plan mismatch")
    require(plan["index_window_seconds"] == 40 and plan["index_step_seconds"] == 2 and plan["window_starts_seconds"] == list(range(0,21,2)), "Window plan mismatch")
    require(plan["band_ranges_hz"] == {"theta":[4,8],"alpha":[8,13],"beta":[13,22]}, "Band plan mismatch")
    print("PASS: analysis plan")
    metadata = pd.read_csv(DATA / "participants.csv")
    require(np.array_equal(metadata.Subject.to_numpy(), ids), "Participant order mismatch")
    require(metadata["Count quality"].value_counts().to_dict() == {1:26,0:10}, "Group counts mismatch")
    require(np.array_equal(metadata.performance_group.to_numpy(), np.where(metadata["Count quality"] == 1,"High","Low")), "Group labels mismatch")
    print("PASS: participant metadata")
    for name, expected in [("eeg_rest",channels),("eeg_task",channels),("eeg_rest_middle_primary",primary)]:
        with np.load(DATA / (name+".npz"), allow_pickle=False) as f:
            x = f["eeg_uV"]
            require(x.shape == (36,len(expected),30000) and x.dtype == np.float32, name+": shape/dtype")
            require(np.array_equal(f["subject_ids"],ids) and np.array_equal(f["channel_names"],expected), name+": ordering")
            require(int(f["fs_hz"]) == 500 and int(f["window_seconds"]) == 60, name+": timing")
            require(np.isfinite(x).all() and (np.ptp(x,axis=-1)>0).all(), name+": nonfinite or flat channel")
            if name != "eeg_rest_middle_primary":
                require(str(f["condition"]) == name[4:] and int(f["window_start_sample"]) == 0, name+": condition/start")
            else:
                require(f["window_start_samples"].shape == (36,) and (f["window_start_samples"]>=0).all(), name+": alternate starts")
            print("PASS:",name)
    print("PASS: Part 1 handoff is ready for Part 2 (not a fresh EDF verification).")

if __name__ == "__main__":
    validate()
