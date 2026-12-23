#!/usr/bin/env python3

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

SIMULATORS = {
    "CARLA": {"scope": "driving", "url": "https://carla.org/", "pattern": r"\bCARLA\b"},
    "Apollo": {"scope": "driving", "url": "https://apollo.auto/", "pattern": r"\bApollo\b"},
    "SUMO": {"scope": "driving", "url": "https://www.eclipse.org/sumo/", "pattern": r"\bSUMO\b"},
    "MetaDrive": {"scope": "driving", "url": "https://metadriverse.github.io/metadrive/", "pattern": r"\bMetaDrive\b"},
    "BeamNG.tech": {"scope": "driving", "url": "https://beamng.tech/", "pattern": r"\bBeamNG\b"},
    "LGSVL": {"scope": "driving", "url": "https://www.lgsvlsimulator.com/", "pattern": r"\bLGSVL\b"},
    "highway-env": {"scope": "driving", "url": "https://github.com/eleurent/highway-env", "pattern": r"\bhighway-env\b"},
    "Scenic": {"scope": "driving", "url": "https://scenic-lang.org/", "pattern": r"\bScenic\b"},
    "SMARTS": {"scope": "driving", "url": "https://smarts.readthedocs.io/", "pattern": r"\bSMARTS\b"},
    "esmini": {"scope": "driving", "url": "https://github.com/esmini/esmini", "pattern": r"\besmini\b"},
    "AWSIM": {"scope": "driving", "url": "https://autowarefoundation.github.io/AWSIM-Labs/", "pattern": r"\bAWSIM\b"},
    "Waymax": {"scope": "driving", "url": "https://github.com/waymo-research/waymax", "pattern": r"\bWaymax\b"},
    "nuPlan": {"scope": "driving", "url": "https://www.nuplan.org/", "pattern": r"\bnuPlan\b"},
    "VISTA": {"scope": "driving", "url": "https://vista.csail.mit.edu/", "pattern": r"\bVISTA\b"},
    "AirSim": {"scope": "uav", "url": "https://microsoft.github.io/AirSim/", "pattern": r"\bAirSim\b"},
    "Gazebo": {"scope": "robotics", "url": "https://gazebosim.org/", "pattern": r"\bGazebo\b"},
    "Isaac Sim": {"scope": "robotics", "url": "https://developer.nvidia.com/isaac/sim", "pattern": r"\bIsaac Sim\b"},
    "Webots": {"scope": "robotics", "url": "https://cyberbotics.com/", "pattern": r"\bWebots\b"},
    "PyBullet": {"scope": "robotics", "url": "https://pybullet.org/", "pattern": r"\bPyBullet\b"},
    "MuJoCo": {"scope": "robotics", "url": "https://mujoco.org/", "pattern": r"\bMuJoCo\b"},
    "Habitat": {"scope": "robotics", "url": "https://aihabitat.org/", "pattern": r"\bHabitat\b"},
}

DATASETS = {
    "nuScenes": {"scope": "driving", "url": "https://www.nuscenes.org/", "pattern": r"\bnuScenes\b"},
    "Waymo Open": {"scope": "driving", "url": "https://waymo.com/open/", "pattern": r"\bWaymo\b"},
    "KITTI": {"scope": "driving", "url": "https://www.cvlibs.net/datasets/kitti/", "pattern": r"\bKITTI\b"},
    "BDD100K": {"scope": "driving", "url": "https://bdd-data.berkeley.edu/", "pattern": r"\bBDD100K\b"},
    "Cityscapes": {"scope": "driving", "url": "https://www.cityscapes-dataset.com/", "pattern": r"\bCityscapes\b"},
    "Argoverse": {"scope": "driving", "url": "https://www.argoverse.org/", "pattern": r"\bArgoverse\b"},
    "highD": {"scope": "driving", "url": "https://levelxdata.com/highd-dataset/", "pattern": r"\bhighD\b"},
    "INTERACTION": {"scope": "driving", "url": "https://interaction-dataset.com/", "pattern": r"\bINTERACTION\b"},
    "ApolloScape": {"scope": "driving", "url": "http://apolloscape.auto/", "pattern": r"\bApolloScape\b"},
    "A2D2": {"scope": "driving", "url": "https://www.a2d2.audi/", "pattern": r"\bA2D2\b"},
    "comma2k19": {"scope": "driving", "url": "https://github.com/commaai/comma2k19", "pattern": r"\bcomma2k19\b"},
    "PandaSet": {"scope": "driving", "url": "https://scale.com/open-datasets/pandaset", "pattern": r"\bPandaSet\b"},
    "ONCE": {"scope": "driving", "url": "https://once-for-auto-driving.com/", "pattern": r"\bONCE\b"},
    "ZOD": {"scope": "driving", "url": "https://zod.zenseact.com/", "pattern": r"\bZOD\b"},
    "RLBench": {"scope": "robotics", "url": "https://github.com/stepjam/RLBench", "pattern": r"\bRLBench\b"},
    "CALVIN": {"scope": "robotics", "url": "https://github.com/mees/calvin", "pattern": r"\bCALVIN\b"},
    "MetaWorld": {"scope": "robotics", "url": "https://github.com/Farama-Foundation/Metaworld", "pattern": r"\bMetaWorld\b"},
}


def scan(papers, catalog):
    rows = []
    for name, meta in catalog.items():
        examples = []
        for paper in papers:
            text = paper.get("title", "") + " " + (paper.get("abstract") or "")
            if re.search(meta["pattern"], text):
                examples.append(paper["id"])
        rows.append({
            "name": name,
            "scope": meta["scope"],
            "url": meta["url"],
            "usage": len(examples),
            "examples": examples,
        })
    rows.sort(key=lambda row: (-row["usage"], row["name"]))
    return rows


def main():
    papers = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))["papers"]
    families = Counter()
    for paper in papers:
        for family in paper.get("model_families", []):
            families[family] += 1
    resources = {
        "method": "Case-sensitive proper-noun matching over paper titles and abstracts; counts are lower bounds because full texts are not parsed.",
        "simulators": scan(papers, SIMULATORS),
        "datasets": scan(papers, DATASETS),
        "model_families": [{"name": name, "usage": count} for name, count in families.most_common()],
    }
    (DATA / "resources.json").write_text(json.dumps(resources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Simulators with usage:", sum(row["usage"] > 0 for row in resources["simulators"]))
    print("Datasets with usage:", sum(row["usage"] > 0 for row in resources["datasets"]))
    print("Model families:", {row["name"]: row["usage"] for row in resources["model_families"]})


if __name__ == "__main__":
    main()
