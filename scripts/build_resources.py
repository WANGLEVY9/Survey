#!/usr/bin/env python3

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DOMAIN_KEYS = ("ADS", "UAV", "Robotics", "Cross-domain")
FAMILY_KEYS = ("LLM", "VLM", "MLLM", "Diffusion Model", "World Model")

SIMULATORS = {
    "CARLA": {"scope": "driving", "url": "https://carla.org/", "pattern": r"\bCARLA\b"},
    "Apollo": {"scope": "driving", "url": "https://apollo.auto/", "pattern": r"\bApollo\b"},
    "Autoware": {"scope": "driving", "url": "https://autoware.org/", "pattern": r"\bAutoware\b"},
    "SUMO": {"scope": "driving", "url": "https://www.eclipse.org/sumo/", "pattern": r"\bSUMO\b"},
    "MetaDrive": {"scope": "driving", "url": "https://metadriverse.github.io/metadrive/", "pattern": r"\bMetaDrive\b"},
    "BeamNG.tech": {"scope": "driving", "url": "https://beamng.tech/", "pattern": r"\bBeamNG\b"},
    "LGSVL": {"scope": "driving", "url": "https://www.lgsvlsimulator.com/", "pattern": r"\bLGSVL\b"},
    "highway-env": {"scope": "driving", "url": "https://github.com/eleurent/highway-env", "pattern": r"\bhighway-env\b"},
    "Scenic": {"scope": "driving", "url": "https://scenic-lang.org/", "pattern": r"\bScenic\b"},
    "OpenSCENARIO": {"scope": "driving", "url": "https://www.asam.net/standards/detail/openscenario/", "pattern": r"\bOpenSCENARIO\b"},
    "CarMaker": {"scope": "driving", "url": "https://www.ipg-automotive.com/en/products-solutions/software/carmaker/", "pattern": r"\bCarMaker\b"},
    "SMARTS": {"scope": "driving", "url": "https://smarts.readthedocs.io/", "pattern": r"\bSMARTS\b"},
    "esmini": {"scope": "driving", "url": "https://github.com/esmini/esmini", "pattern": r"\besmini\b"},
    "AWSIM": {"scope": "driving", "url": "https://autowarefoundation.github.io/AWSIM-Labs/", "pattern": r"\bAWSIM\b"},
    "Waymax": {"scope": "driving", "url": "https://github.com/waymo-research/waymax", "pattern": r"\bWaymax\b"},
    "nuPlan": {"scope": "driving", "url": "https://www.nuplan.org/", "pattern": r"\bnuPlan\b"},
    "VISTA": {"scope": "driving", "url": "https://vista.csail.mit.edu/", "pattern": r"\bVISTA\b"},
    "ArduPilot": {"scope": "uav", "url": "https://ardupilot.org/", "pattern": r"\bArduPilot\b"},
    "PX4": {"scope": "uav", "url": "https://px4.io/", "pattern": r"\bPX4\b"},
    "MAVLink": {"scope": "uav", "url": "https://mavlink.io/", "pattern": r"\bMAVLink\b"},
    "AirSim": {"scope": "uav", "url": "https://microsoft.github.io/AirSim/", "pattern": r"\bAirSim\b"},
    "Gazebo": {"scope": "robotics", "url": "https://gazebosim.org/", "pattern": r"\bGazebo\b"},
    "Isaac Sim": {"scope": "robotics", "url": "https://developer.nvidia.com/isaac/sim", "pattern": r"\bIsaac Sim\b"},
    "AI2-THOR": {"scope": "robotics", "url": "https://ai2thor.allenai.org/", "pattern": r"\bAI2-THOR\b"},
    "RoboTwin": {"scope": "robotics", "url": "https://robotwin-platform.github.io/", "pattern": r"\bRoboTwin\b"},
    "RoboLab": {"scope": "robotics", "url": "https://research.nvidia.com/labs/srl/projects/robolab/", "pattern": r"\bRoboLab\b"},
    "RoboPlayground": {"scope": "robotics", "url": "https://roboplayground.github.io/", "pattern": r"\bRoboPlayground\b"},
    "RCareWorld": {"scope": "robotics", "url": "https://emprise.cs.cornell.edu/rcareworld/", "pattern": r"\bRCareWorld\b"},
    "GenSim": {"scope": "robotics", "url": "https://liruiw.github.io/gensim/", "pattern": r"\bGenSim\b"},
    "WorldGym": {"scope": "robotics", "url": "https://arxiv.org/abs/2506.00613", "pattern": r"\bWorldGym\b"},
    "Webots": {"scope": "robotics", "url": "https://cyberbotics.com/", "pattern": r"\bWebots\b"},
    "PyBullet": {"scope": "robotics", "url": "https://pybullet.org/", "pattern": r"\bPyBullet\b"},
    "MuJoCo": {"scope": "robotics", "url": "https://mujoco.org/", "pattern": r"\bMuJoCo\b"},
    "Habitat": {"scope": "robotics", "url": "https://aihabitat.org/", "pattern": r"\bHabitat\b"},
}

DATASETS = {
    "NHTSA Crash DB": {"scope": "driving", "url": "https://www.nhtsa.gov/research-data", "pattern": r"\bNHTSA\b"},
    "Waymo Open": {"scope": "driving", "url": "https://waymo.com/open/", "pattern": r"\bWaymo\b"},
    "nuScenes": {"scope": "driving", "url": "https://www.nuscenes.org/", "pattern": r"\bnuScenes\b"},
    "highD": {"scope": "driving", "url": "https://levelxdata.com/highd-dataset/", "pattern": r"\bhighD\b"},
    "CIREN": {"scope": "driving", "url": "https://www.nhtsa.gov/crash-data-systems/crash-injury-research-and-engineering-network", "pattern": r"\bCIREN\b"},
    "AgentDrive": {"scope": "driving", "url": "https://github.com/maferrag/AgentDrive", "pattern": r"\bAgentDrive\b"},
    "KITTI": {"scope": "driving", "url": "https://www.cvlibs.net/datasets/kitti/", "pattern": r"\bKITTI\b"},
    "BDD100K": {"scope": "driving", "url": "https://bdd-data.berkeley.edu/", "pattern": r"\bBDD100K\b"},
    "Cityscapes": {"scope": "driving", "url": "https://www.cityscapes-dataset.com/", "pattern": r"\bCityscapes\b"},
    "Argoverse": {"scope": "driving", "url": "https://www.argoverse.org/", "pattern": r"\bArgoverse\b"},
    "INTERACTION": {"scope": "driving", "url": "https://interaction-dataset.com/", "pattern": r"\bINTERACTION\b"},
    "ApolloScape": {"scope": "driving", "url": "http://apolloscape.auto/", "pattern": r"\bApolloScape\b"},
    "A2D2": {"scope": "driving", "url": "https://www.a2d2.audi/", "pattern": r"\bA2D2\b"},
    "comma2k19": {"scope": "driving", "url": "https://github.com/commaai/comma2k19", "pattern": r"\bcomma2k19\b"},
    "PandaSet": {"scope": "driving", "url": "https://scale.com/open-datasets/pandaset", "pattern": r"\bPandaSet\b"},
    "ONCE": {"scope": "driving", "url": "https://once-for-auto-driving.com/", "pattern": r"\bONCE\b"},
    "ZOD": {"scope": "driving", "url": "https://zod.zenseact.com/", "pattern": r"\bZOD\b"},
    "AHA Failure Benchmark": {"scope": "robotics", "url": "https://openreview.net/forum?id=JVkdSi7Ekg", "pattern": r"\bAHA\b"},
    "RoboFail": {"scope": "robotics", "url": "https://aclanthology.org/2026.acl-long.602/", "pattern": r"\bRoboFail(?:Ring)?\b"},
    "RLBench": {"scope": "robotics", "url": "https://github.com/stepjam/RLBench", "pattern": r"\bRLBench\b"},
    "CALVIN": {"scope": "robotics", "url": "https://github.com/mees/calvin", "pattern": r"\bCALVIN\b"},
    "MetaWorld": {"scope": "robotics", "url": "https://github.com/Farama-Foundation/Metaworld", "pattern": r"\bMetaWorld\b"},
}


def scan(papers, catalog):
    rows = []
    for name, meta in catalog.items():
        examples = []
        by_domain = Counter()
        by_family = Counter()
        for paper in papers:
            text = paper.get("title", "") + " " + (paper.get("abstract") or "")
            if re.search(meta["pattern"], text):
                examples.append(paper["id"])
                by_domain[paper["domain"]] += 1
                pfams = paper.get("model_families") or ["Unspecified"]
                for fam in pfams:
                    by_family[fam] += 1
        rows.append({
            "name": name,
            "scope": meta["scope"],
            "url": meta["url"],
            "usage": len(examples),
            "by_domain": {k: by_domain[k] for k in DOMAIN_KEYS if by_domain[k]},
            "by_model_family": {k: by_family[k] for k in (*FAMILY_KEYS, "Unspecified") if by_family[k]},
            "examples": examples,
        })
    rows.sort(key=lambda row: (-row["usage"], row["name"]))
    return rows


def main():
    papers = json.loads((DATA / "papers.json").read_text(encoding="utf-8"))["papers"]
    families = Counter()
    family_domains = {k: Counter() for k in FAMILY_KEYS}
    for paper in papers:
        for family in paper.get("model_families", []):
            families[family] += 1
            if family in family_domains:
                family_domains[family][paper["domain"]] += 1
    order = [k for k in FAMILY_KEYS if families[k]] + [k for k, _ in families.most_common() if k not in FAMILY_KEYS]
    order.sort(key=lambda k: (-families[k], k))
    resources = {
        "method": "Case-sensitive proper-noun matching over paper titles and abstracts; counts are lower bounds because full texts are not parsed.",
        "simulators": scan(papers, SIMULATORS),
        "datasets": scan(papers, DATASETS),
        "model_families": [
            {
                "name": name,
                "usage": families[name],
                "by_domain": {d: family_domains.get(name, {}).get(d, 0) for d in DOMAIN_KEYS if family_domains.get(name, {}).get(d, 0)},
            }
            for name in order
        ],
    }
    (DATA / "resources.json").write_text(json.dumps(resources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Simulators with usage:", sum(row["usage"] > 0 for row in resources["simulators"]))
    print("Datasets with usage:", sum(row["usage"] > 0 for row in resources["datasets"]))
    print("Model families:", {row["name"]: row["usage"] for row in resources["model_families"]})


if __name__ == "__main__":
    main()
