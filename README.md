<p align="center">
  <img src="assets/figures/repo-hero.png" alt="Large Models for Unmanned Autonomous Systems Testing — Living Survey Atlas (135 curated studies, 444 RQ assignments, ADS, UAV, Robotics)" width="100%">
</p>

# Large Models for Unmanned Autonomous Systems Testing: A Living Survey

<div align="center">

[![Interactive Explorer](https://img.shields.io/badge/Interactive_Atlas-wanglevy9.github.io-0F766E?style=flat-square&logo=googlechrome&logoColor=white)](https://wanglevy9.github.io/Survey/)
[![Curated Studies](https://img.shields.io/badge/Curated_Studies-135_Papers-0B6E99?style=flat-square)](#📚-paper-catalog)
[![Domains](https://img.shields.io/badge/Domains-ADS_·_UAV_·_Robotics-D97706?style=flat-square)](#-tri-domain-scope--closed-loop-paradigm)
[![Figures](https://img.shields.io/badge/Figures-14_SVG_·_PNG_·_PDF-6347A6?style=flat-square)](#-figure-gallery)
[![Validate](https://img.shields.io/github/actions/workflow/status/WANGLEVY9/Survey/validate.yml?branch=main&label=Validate&style=flat-square)](https://github.com/WANGLEVY9/Survey/actions/workflows/validate.yml)
[![Stars](https://img.shields.io/github/stars/WANGLEVY9/Survey?style=flat-square&color=EAB308)](https://github.com/WANGLEVY9/Survey/stargazers)
[![Forks](https://img.shields.io/github/forks/WANGLEVY9/Survey?style=flat-square&color=0284C7)](https://github.com/WANGLEVY9/Survey/network/members)
[![License: MIT + NO CLAUDE](https://img.shields.io/badge/License-MIT_%2B_NO_CLAUDE-526663?style=flat-square)](LICENSE)

**[🖥️ Interactive Web Atlas](https://wanglevy9.github.io/Survey/)** · **[🧭 Taxonomy](#-three-lens-taxonomy-rq1--rq2--rq3)** · **[🏗️ Model Architecture](#️-foundation-model-architecture--ecosystem)** · **[🕒 FM Timeline](#-co-evolution-of-foundation-models--uas-testing)** · **[📊 RQ3 Synthesis](#-rq3-capabilities-granularity--model-families)** · **[🎮 Simulators & Datasets](#-simulators-datasets--benchmarks)** · **[🗺️ Research Agenda](#️-open-challenges--research-agenda)** · **[📚 Paper Catalog](#-paper-catalog)** · **[🤝 Citation](#-citation)**

</div>

---

This repository curates research, open-source implementations, evaluation platforms, and reproducible visual analytics on **large-model-driven testing of unmanned autonomous systems (UAS)** — spanning **test scenario generation**, **test execution**, **fault localization & diagnosis**, and **test & system repair** across **🚗 autonomous driving (ADS)**, **🛸 uncrewed aerial vehicles (UAV)**, and **🤖 robotic systems**. Maintained by [WANGLEVY9](https://github.com/WANGLEVY9) and the UAS Testing Survey Contributors as the living companion to _Unmanned Autonomous Systems Testing in the Era of Large Models: State of the Art, Challenges, and Opportunities_.

## 🌐 Tri-Domain Scope & Closed-Loop Paradigm

Unlike surveys that examine foundation models as internal perception or planning modules _inside_ an autonomous stack, this atlas focuses strictly on **large models acting as external testing and assurance instruments** — translating multimodal requirements, logs, and sensor streams into executable critical scenarios, semantic test oracles, root-cause diagnostics, and verified repairs.

<p align="center">
  <img src="assets/figures/concept-panorama.png" alt="Closed-Loop Large-Model Testing Panorama: Multimodal testing inputs feed 5 foundation-model families and 4 closed-loop testing stages across Autonomous Driving, UAV, and Robotics." width="100%">
  <br>
  <sub><strong>Figure 1 · Tri-Domain Closed-Loop Testing Panorama.</strong> High-resolution downloads: <a href="assets/figures/concept-panorama.svg">Vector SVG</a> · <a href="assets/figures/concept-panorama.png">Retina PNG</a> · <a href="assets/figures/concept-panorama.pdf">Print PDF</a></sub>
</p>

| Unmanned Domain | Curated Studies | Dominant Testing Focus | Representative Platforms & Testbeds | Flagship Studies |
|:---|---:|:---|:---|:---|
| **🚗 Autonomous Driving (ADS)** | **90** (+2 cross) | Safety-critical scenario DSLs, crash reconstruction, adversarial traffic & trajectory rollouts | CARLA, Apollo, Autoware, Scenic, MetaDrive, BeamNG.tech, SUMO, Waymo, nuScenes, NHTSA | _ChatScene, DriveDreamer-2, ChatSim, CTG, LCTGen, TARGET, LeGEND, SoVAR, DiaVio, LD-Scene_ |
| **🛸 Uncrewed Aerial (UAV)** | **14** (+1 cross) | Autopilot SITL fuzzing, MAVLink protocol verification, telemetry anomaly diagnosis & config repair | ArduPilot, PX4, MAVLink, AirSim, Gazebo, ROS / SITL | _AESOP, RisConFix, PAVE-MAVLink, DroneTest-Copilot, SAFLITE, sUAS-Agents_ |
| **🤖 Robotic Systems** | **29** (+1 cross) | Embodied task & 3D scene synthesis, VLM manipulation failure oracles, online replanning & recovery | RoboTwin, RoboLab, GenSim, AI2-THOR, RCareWorld, RoboPlayground, WorldGym | _RoboTwin 2.0, AHA, GenSim, GenSim2, DoReMi, RoboLab, Recover, REFLECT, VISOR_ |

---

## 📌 Table of contents

- [🔥 Updates](#-updates)
- [🤝 Citation](#-citation)
- [🏗️ Foundation-Model Architecture & Ecosystem](#️-foundation-model-architecture--ecosystem)
- [🧭 Three-Lens Taxonomy (RQ1 · RQ2 · RQ3)](#-three-lens-taxonomy-rq1--rq2--rq3)
- [📈 Publication Velocity & Modality Shift](#-publication-velocity--modality-shift)
- [🕒 Co-Evolution of Foundation Models & UAS Testing](#-co-evolution-of-foundation-models--uas-testing)
- [🔬 Empirical Coverage & Domain Matrices](#-empirical-coverage--domain-matrices)
- [📊 RQ3 Capabilities, Granularity & Model Families](#-rq3-capabilities-granularity--model-families)
- [🗺️ Open Challenges & Research Agenda](#️-open-challenges--research-agenda)
- [🎮 Simulators, Datasets & Benchmarks](#-simulators-datasets--benchmarks)
- [🧭 The Collection at a Glance](#-the-collection-at-a-glance)
- [🔍 Search Methodology](#-search-methodology)
- [📊 Master Figure Gallery (SVG · PNG · PDF)](#-figure-gallery)
- [🖥️ Interactive Web Explorer](#️-interactive-explorer)
- [🗄️ Data & Provenance](#️-data--provenance)
- [🤝 Contributing](#-contributing) · [📄 License](#-license)
- [📚 Full Paper Catalog (135 Studies)](#-paper-catalog)

---

## 🔥 Updates

- **2026-12-25** — **Major Visual & Editorial Upgrade**: Crafted a unified publication-grade visual identity across 14 figures (SVG + Retina PNG + print-ready PDF), adding the _Tri-Domain Closed-Loop Concept Panorama_, bespoke _Diffusion Denoising_ and _World Model Rollout_ technical illustrations, a 6-lane segmented _FM & UAS Testing Co-Evolution Timeline (2017–2026)_, empirical subcategory bars in the _Three-Lens Taxonomy_, and the manuscript's _RQ3 Capabilities & Testing Granularity_ synthesis figure; normalized all 135 catalog venues/URLs and expanded tri-domain simulator/dataset coverage (21 simulators, 8 datasets).
- **2026-12-23** — Rebuilt the overview as a nested model-family architecture; added foundation-model timeline, dataset attribute comparison, hardware/citation/model columns, and Semantic Scholar enrichment.
- **2026-12-22** — Initial living atlas release: canonical JSON catalog, interactive GitHub Pages explorer, reproducible figures, CI validation, and candidate-only OpenAlex discovery.

Full changelog in [NEWS.md](NEWS.md). · [⬆ back to top](#-table-of-contents)

## 🤝 Citation

The survey manuscript is under preparation; its archival DOI will be added upon publication. If this living atlas, dataset, or figure suite supports your research, please consider citing:

```bibtex
@misc{UASTestingAtlas2026,
  title        = {Large Models for Unmanned Autonomous Systems Testing: A Living Survey Atlas},
  author       = {{UAS Testing Survey Contributors}},
  year         = {2026},
  howpublished = {\url{https://github.com/WANGLEVY9/Survey}},
  note         = {Curated 135-study catalog, interactive explorer, and reproducible vector figures. Accessed 2026-12-25}
}
```

Complete 135-entry bibliography: [`data/papers.bib`](data/papers.bib). If you find this project useful, please ⭐ **Star** the repository to track updates. · [⬆ back to top](#-table-of-contents)

---

## 🏗️ Foundation-Model Architecture & Ecosystem

How do diverse foundation-model backbones connect multimodal testing artifacts to actionable assurance evidence? The architecture below illustrates the modality nesting from **Transformer-based LLMs** (`108` studies) to **Vision-Language Models** (`14`) and **Multimodal LLMs** (`9`), alongside **Diffusion Models** (`6`) for iterative noise-to-scene synthesis and **World Models** (`2+`) for action-conditioned counterfactual rollouts — operating over shared ADS, UAV, and Robotics simulators and datasets under RQ3 reliability guardrails.

<p align="center">
  <img src="assets/figures/survey-overview.png" alt="Nested Foundation-Model Architecture: Multimodal inputs feed nested MLLM/VLM/LLM, Diffusion, and World Model pillars coupled with simulators, datasets, and RQ3 reliability assurance." width="100%">
  <br>
  <sub><strong>Figure 2 · Nested Foundation-Model Architecture &amp; Testing Ecosystem.</strong> Downloads: <a href="assets/figures/survey-overview.svg">Vector SVG</a> · <a href="assets/figures/survey-overview.png">Retina PNG</a> · <a href="assets/figures/survey-overview.pdf">Print PDF</a></sub>
</p>

[⬆ back to top](#-table-of-contents)

---

## 🧭 Three-Lens Taxonomy (RQ1 · RQ2 · RQ3)

Every curated study is indexed with multi-label category paths across three orthogonal research questions: **RQ1** where models enter the testing lifecycle, **RQ2** how models are adapted and grounded, and **RQ3** which capabilities, SUT granularities, and hallucination guardrails underpin trustworthy testing evidence.

<p align="center">
  <img src="assets/figures/taxonomy.png" alt="Three-lens taxonomy mapping 135 studies and 444 assignments across RQ1 testing workflow, RQ2 model techniques, and RQ3 capabilities, granularity, and hallucination guardrails." width="100%">
  <br>
  <sub><strong>Figure 3 · Three-Lens Multi-Label Taxonomy with Empirical Subcategory Counts.</strong> Downloads: <a href="assets/figures/taxonomy.svg">Vector SVG</a> · <a href="assets/figures/taxonomy.png">Retina PNG</a> · <a href="assets/figures/taxonomy.pdf">Print PDF</a></sub>
</p>

[⬆ back to top](#-table-of-contents)

---

## 📈 Publication Velocity & Modality Shift

Research on large-model-driven UAS testing surged from a single early study in 2022 (`ADEPT`) to **36** studies in 2024 and **59** in 2025 (with **32** already indexed in the partial 2026 snapshot). Simultaneously, non-LLM paradigms — **VLMs, MLLMs, Diffusion Models, and World Models** — expanded to nearly a quarter of annual model-family tags by 2025–2026.

<p align="center">
  <img src="assets/figures/publication-timeline.png" alt="Two-panel publication timeline showing annual output by system domain with cumulative growth, alongside the expansion beyond text-only LLMs." width="100%">
  <br>
  <sub><strong>Figure 4 · Annual Publication Velocity &amp; Modality Expansion (2022–2026).</strong> Downloads: <a href="assets/figures/publication-timeline.svg">Vector SVG</a> · <a href="assets/figures/publication-timeline.png">300-DPI PNG</a> · <a href="assets/figures/publication-timeline.pdf">Print PDF</a></sub>
</p>

[⬆ back to top](#-table-of-contents)

---

## 🕒 Co-Evolution of Foundation Models & UAS Testing

The segmented swimlane diagram below traces how foundational model breakthroughs (`2017–2022`) catalyzed domain-specific testing frameworks (`2023–2026`) across all five model families and our bottom **UAS Testing Corpus Capstone** lane:

<p align="center">
  <img src="assets/figures/fm-timeline.png" alt="Six-lane segmented timeline from 2017 to 2026 tracing World Models, Diffusion Models, Multimodal LLMs, Vision-Language Models, Large Language Models, and UAS Testing milestones." width="100%">
  <br>
  <sub><strong>Figure 5 · Co-Evolution Timeline of Foundation Models &amp; UAS Testing Milestones (2017–2026).</strong> Downloads: <a href="assets/figures/fm-timeline.svg">Vector SVG</a> · <a href="assets/figures/fm-timeline.png">Retina PNG</a> · <a href="assets/figures/fm-timeline.pdf">Print PDF</a></sub>
</p>

[⬆ back to top](#-table-of-contents)

---

## 🔬 Empirical Coverage & Domain Matrices

Comparing distinct study counts against multi-label category assignments reveals sharp structural concentrations — **Scenario Generation (`87` studies, `134` labels)** and **Prompt Engineering (`99` studies, `164` labels)** dominate current practice, while **Fault Diagnosis (`10`)**, **Test Repair (`13`)**, and **UAV Fine-Tuning (`0`)** represent high-leverage open territory:

<table>
  <tr>
    <td width="50%" valign="top" align="center">
      <img src="assets/figures/research-landscape.png" alt="RQ1 and RQ2 distinct studies vs total multi-label category assignments" width="100%">
      <br>
      <sub><strong>Figure 6 · RQ1 &amp; RQ2 Landscape</strong> (<a href="assets/figures/research-landscape.svg">SVG</a> · <a href="assets/figures/research-landscape.png">PNG</a> · <a href="assets/figures/research-landscape.pdf">PDF</a>)</sub>
    </td>
    <td width="50%" valign="top" align="center">
      <img src="assets/figures/domain-rq-matrices.png" alt="Cross-tabulated coverage heatmaps across ADS, UAV, and Robotics" width="100%">
      <br>
      <sub><strong>Figure 7 · Domain × RQ Coverage Matrices</strong> (<a href="assets/figures/domain-rq-matrices.svg">SVG</a> · <a href="assets/figures/domain-rq-matrices.png">PNG</a> · <a href="assets/figures/domain-rq-matrices.pdf">PDF</a>)</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="assets/figures/citation-landscape.png" alt="Top 15 most-cited studies in the curated UAS testing catalog" width="100%">
  <br>
  <sub><strong>Figure 8 · Top-Cited Studies in the Curated Catalog (Semantic Scholar Snapshot).</strong> Downloads: <a href="assets/figures/citation-landscape.svg">Vector SVG</a> · <a href="assets/figures/citation-landscape.png">300-DPI PNG</a> · <a href="assets/figures/citation-landscape.pdf">Print PDF</a></sub>
</p>

[⬆ back to top](#-table-of-contents)

---

## 📊 RQ3 Capabilities, Granularity & Model Families

Synthesizing Manuscript §6, **Reasoning (`52` usages)**, **Memorization (`36`)**, and **Tool & Environment Interaction (`36`)** account for over three-quarters of capability exercise, while **Generalization (`21`)** and **Diversification (`16`)** remain thin. Across SUT depth, **System-Level testing (`64%`)** dominates over **Module-Level (`27%`)** and **Function-Level (`9%`)** testing:

<table>
  <tr>
    <td width="54%" valign="top" align="center">
      <img src="assets/figures/rq3-reliability.png" alt="Manuscript RQ3 capability usage and testing granularity distribution across ADS, UAV, and Robotics" width="100%">
      <br>
      <sub><strong>Figure 9 · RQ3 Capabilities &amp; SUT Granularity</strong> (<a href="assets/figures/rq3-reliability.svg">SVG</a> · <a href="assets/figures/rq3-reliability.png">PNG</a> · <a href="assets/figures/rq3-reliability.pdf">PDF</a>)</sub>
    </td>
    <td width="46%" valign="top" align="center">
      <img src="assets/figures/model-families.png" alt="Foundation model families across the curated catalog stacked by system domain" width="100%">
      <br>
      <sub><strong>Figure 10 · Foundation Model Family Share</strong> (<a href="assets/figures/model-families.svg">SVG</a> · <a href="assets/figures/model-families.png">PNG</a> · <a href="assets/figures/model-families.pdf">PDF</a>)</sub>
    </td>
  </tr>
</table>

[⬆ back to top](#-table-of-contents)

---

## 🗺️ Open Challenges & Research Agenda

Four recurring evidence gaps in the surveyed literature pair directly with concrete methodological pipelines and falsifiable verification metrics:

<p align="center">
  <img src="assets/figures/research-agenda.png" alt="Four open testing challenges paired with methodological directions and falsifiable verification metrics." width="100%">
  <br>
  <sub><strong>Figure 11 · Open Challenges → Methodological Directions → Falsifiable Metrics.</strong> Downloads: <a href="assets/figures/research-agenda.svg">Vector SVG</a> · <a href="assets/figures/research-agenda.png">Retina PNG</a> · <a href="assets/figures/research-agenda.pdf">Print PDF</a></sub>
</p>

[⬆ back to top](#-table-of-contents)

---

## 🎮 Simulators, Datasets & Benchmarks

Corpus-grounded usage across **21 simulation & autopilot platforms** and **8 datasets & crash/failure benchmarks** (exact case-sensitive title/abstract proper-noun matches, lower bounds):

<table>
  <tr>
    <td width="52%" valign="top" align="center">
      <img src="assets/figures/simulator-usage.png" alt="Simulation platforms and autopilot testing stacks mentioned across ADS, UAV, and Robotics" width="100%">
      <br>
      <sub><strong>Figure 12 · Simulation &amp; Autopilot Stacks</strong> (<a href="assets/figures/simulator-usage.svg">SVG</a> · <a href="assets/figures/simulator-usage.png">PNG</a> · <a href="assets/figures/simulator-usage.pdf">PDF</a>)</sub>
    </td>
    <td width="48%" valign="top" align="center">
      <img src="assets/figures/dataset-usage.png" alt="Datasets and crash or failure benchmarks mentioned across curated studies" width="100%">
      <br>
      <sub><strong>Figure 13 · Datasets &amp; Failure Benchmarks</strong> (<a href="assets/figures/dataset-usage.svg">SVG</a> · <a href="assets/figures/dataset-usage.png">PNG</a> · <a href="assets/figures/dataset-usage.pdf">PDF</a>)</sub>
    </td>
  </tr>
</table>

<details>
<summary><strong>📊 Dataset modalities &amp; attributes (community reference matrix)</strong></summary>

<br>

| Dataset | Year | Domain | Img | View | Real | LiDAR | Radar | Traj | 3D | 2D | Lane | Weather | Region |
|:---|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| [KITTI](https://www.cvlibs.net/datasets/kitti/) | 2013 | 🚗 | RGB/S | FPV | ✔ | ✔ | ✖️ | ✔ | ✔ | ✔ | ✔ | ✔ | U/R/H |
| [Cityscapes](https://www.cityscapes-dataset.com/) | 2016 | 🚗 | RGB/S | FPV | ✔ | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✖️ | U |
| [BDD100K](https://bdd-data.berkeley.edu/) | 2018 | 🚗 | RGB | FPV | ✔ | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✔ | U/H |
| [highD](https://levelxdata.com/highd-dataset/) | 2018 | 🚗 | RGB | BEV | ✔ | ✖️ | ✖️ | ✔ | ✖️ | ✔ | ✔ | ✖️ | H |
| [Argoverse](https://www.argoverse.org/) | 2019 | 🚗 | RGB/S | FPV | ✔ | ✔ | ✖️ | ✔ | ✔ | ✔ | ✔ | ✔ | U |
| [ApolloScape](http://apolloscape.auto/) | 2019 | 🚗 | RGB/S | FPV | ✔ | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✔ | U |
| [INTERACTION](https://interaction-dataset.com/) | 2019 | 🚗 | RGB | BEV | ✔ | ✖️ | ✖️ | ✔ | ✖️ | ✔ | ✔ | ✖️ | I/RA |
| [comma2k19](https://github.com/commaai/comma2k19) | 2019 | 🚗 | RGB | FPV | ✔ | ✖️ | ✖️ | ✔ | ✔ | ✖️ | ✖️ | ✖️ | U/S/R/H |
| [nuScenes](https://www.nuscenes.org/) | 2020 | 🚗 | RGB | FPV | ✔ | ✔ | ✔ | ✖️ | ✔ | ✔ | ✔ | ✔ | U |
| [Waymo Open](https://waymo.com/open/) | 2020 | 🚗 | RGB | FPV | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | U |
| [A2D2](https://www.a2d2.audi/) | 2020 | 🚗 | RGB | FPV | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✖️ | ✔ | U/H/S/R |
| [RLBench](https://github.com/stepjam/RLBench) | 2020 | 🤖 | RGB-D | FPV | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✖️ | ✖️ | sim |
| [MetaWorld](https://github.com/Farama-Foundation/Metaworld) | 2020 | 🤖 | RGB | FPV | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✖️ | ✖️ | sim |
| [Argoverse 2](https://www.argoverse.org/av2.html) | 2021 | 🚗 | RGB/S | FPV | ✔ | ✔ | ✖️ | ✔ | ✔ | ✔ | ✔ | ✔ | U |
| [PandaSet](https://scale.com/open-datasets/pandaset) | 2021 | 🚗 | RGB | FPV | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | U |
| [ONCE](https://once-for-auto-driving.com/) | 2021 | 🚗 | RGB | FPV | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | U |
| [CALVIN](https://github.com/mees/calvin) | 2022 | 🤖 | RGB-D | FPV | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✖️ | ✖️ | sim |
| [ZOD](https://zod.zenseact.com/) | 2022 | 🚗 | RGB | FPV | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | U/R/S/H |
| [AHA Failure Suite](https://openreview.net/forum?id=JVkdSi7Ekg) | 2024 | 🤖 | RGB-D | FPV | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✖️ | ✖️ | sim |
| [RoboTwin 2.0](https://robotwin-platform.github.io/) | 2025 | 🤖 | RGB-D | FPV | ✖️ | ✖️ | ✖️ | ✔ | ✔ | ✔ | ✖️ | ✖️ | sim |

*Notes: View FPV=first-person, BEV=bird's-eye; Region U=urban, R=rural, H=highway, S=suburban, I=intersection, RA=road area, sim=simulation; Img RGB/S=RGB+stereo, RGB-D=RGB+depth.*

</details>

<details>
<summary><strong>🧰 Complete corpus-grounded platform, dataset &amp; model-family counts</strong></summary>

<br>

<!-- BEGIN GENERATED RESOURCES -->

Usage counts are case-sensitive title/abstract mentions across the curated catalog and are lower bounds; platforms with zero mentions are listed as community resources.

### Simulation platforms

| Platform | Scope | Studies mentioning |
|:---|:---|---:|
| [CARLA](https://carla.org/) | driving | 12 |
| [Apollo](https://apollo.auto/) | driving | 5 |
| [ArduPilot](https://ardupilot.org/) | uav | 4 |
| [Autoware](https://autoware.org/) | driving | 3 |
| [PX4](https://px4.io/) | uav | 3 |
| [Scenic](https://scenic-lang.org/) | driving | 3 |
| [BeamNG.tech](https://beamng.tech/) | driving | 2 |
| [MAVLink](https://mavlink.io/) | uav | 2 |
| [MetaDrive](https://metadriverse.github.io/metadrive/) | driving | 2 |
| [AI2-THOR](https://ai2thor.allenai.org/) | robotics | 1 |
| [CarMaker](https://www.ipg-automotive.com/en/products-solutions/software/carmaker/) | driving | 1 |
| [GenSim](https://liruiw.github.io/gensim/) | robotics | 1 |
| [LGSVL](https://www.lgsvlsimulator.com/) | driving | 1 |
| [OpenSCENARIO](https://www.asam.net/standards/detail/openscenario/) | driving | 1 |
| [RCareWorld](https://emprise.cs.cornell.edu/rcareworld/) | robotics | 1 |
| [RoboLab](https://research.nvidia.com/labs/srl/projects/robolab/) | robotics | 1 |
| [RoboPlayground](https://roboplayground.github.io/) | robotics | 1 |
| [RoboTwin](https://robotwin-platform.github.io/) | robotics | 1 |
| [SMARTS](https://smarts.readthedocs.io/) | driving | 1 |
| [SUMO](https://www.eclipse.org/sumo/) | driving | 1 |
| [WorldGym](https://arxiv.org/abs/2506.00613) | robotics | 1 |
| [AWSIM](https://autowarefoundation.github.io/AWSIM-Labs/) | driving | 0 |
| [AirSim](https://microsoft.github.io/AirSim/) | uav | 0 |
| [Gazebo](https://gazebosim.org/) | robotics | 0 |
| [Habitat](https://aihabitat.org/) | robotics | 0 |
| [Isaac Sim](https://developer.nvidia.com/isaac/sim) | robotics | 0 |
| [MuJoCo](https://mujoco.org/) | robotics | 0 |
| [PyBullet](https://pybullet.org/) | robotics | 0 |
| [VISTA](https://vista.csail.mit.edu/) | driving | 0 |
| [Waymax](https://github.com/waymo-research/waymax) | driving | 0 |
| [Webots](https://cyberbotics.com/) | robotics | 0 |
| [esmini](https://github.com/esmini/esmini) | driving | 0 |
| [highway-env](https://github.com/eleurent/highway-env) | driving | 0 |
| [nuPlan](https://www.nuplan.org/) | driving | 0 |

### Datasets

| Dataset | Scope | Studies mentioning |
|:---|:---|---:|
| [NHTSA Crash DB](https://www.nhtsa.gov/research-data) | driving | 5 |
| [Waymo Open](https://waymo.com/open/) | driving | 3 |
| [nuScenes](https://www.nuscenes.org/) | driving | 2 |
| [AHA Failure Benchmark](https://openreview.net/forum?id=JVkdSi7Ekg) | robotics | 1 |
| [AgentDrive](https://github.com/maferrag/AgentDrive) | driving | 1 |
| [CIREN](https://www.nhtsa.gov/crash-data-systems/crash-injury-research-and-engineering-network) | driving | 1 |
| [RoboFail](https://aclanthology.org/2026.acl-long.602/) | robotics | 1 |
| [highD](https://levelxdata.com/highd-dataset/) | driving | 1 |
| [A2D2](https://www.a2d2.audi/) | driving | 0 |
| [ApolloScape](http://apolloscape.auto/) | driving | 0 |
| [Argoverse](https://www.argoverse.org/) | driving | 0 |
| [BDD100K](https://bdd-data.berkeley.edu/) | driving | 0 |
| [CALVIN](https://github.com/mees/calvin) | robotics | 0 |
| [Cityscapes](https://www.cityscapes-dataset.com/) | driving | 0 |
| [INTERACTION](https://interaction-dataset.com/) | driving | 0 |
| [KITTI](https://www.cvlibs.net/datasets/kitti/) | driving | 0 |
| [MetaWorld](https://github.com/Farama-Foundation/Metaworld) | robotics | 0 |
| [ONCE](https://once-for-auto-driving.com/) | driving | 0 |
| [PandaSet](https://scale.com/open-datasets/pandaset) | driving | 0 |
| [RLBench](https://github.com/stepjam/RLBench) | robotics | 0 |
| [ZOD](https://zod.zenseact.com/) | driving | 0 |
| [comma2k19](https://github.com/commaai/comma2k19) | driving | 0 |

### Model families

| Family | Studies |
|:---|---:|
| LLM | 108 |
| VLM | 14 |
| MLLM | 9 |
| Diffusion Model | 6 |
| World Model | 2 |

<!-- END GENERATED RESOURCES -->

</details>

<details>
<summary><strong>🏆 Community benchmark challenges (2022–2026)</strong></summary>

<br>

| Benchmark / Challenge | Domain | Focus | Link |
|:---|:---:|:---|:---|
| 🏁 CARLA Autonomous Driving Challenge | 🚗 | Closed-loop urban driving leaderboard | [leaderboard.carla.org](https://leaderboard.carla.org/) |
| 🏁 Waymo Open Dataset Challenges | 🚗 | Sim Agents, motion prediction & perception | [waymo.com/open/challenges](https://waymo.com/open/challenges/) |
| 🏁 Argoverse 2 Scenario Mining | 🚗 | Safety-critical scenario mining | [eval.ai](https://eval.ai/web/challenges/challenge-page/1857/overview) |
| 🏁 nuPlan Planning Challenge | 🚗 | Closed-loop ML planning benchmark | [nuplan.org](https://www.nuplan.org/) |
| 🛸 ICUAS UAV Competition | 🛸 | Aerial autonomy, inspection & fault tolerance | [uasconferences.com](https://uasconferences.com/) |
| 🤖 RoboTwin Dual-Arm Benchmark | 🤖 | Domain-randomized bimanual manipulation | [robotwin-platform.github.io](https://robotwin-platform.github.io/) |
| 🤖 Habitat Embodied Navigation | 🤖 | Embodied navigation & rearrangement | [aihabitat.org/challenge](https://aihabitat.org/challenge/) |
| 🤖 RLBench & CALVIN Suites | 🤖 | Language-conditioned long-horizon manipulation | [RLBench](https://github.com/stepjam/RLBench) · [CALVIN](https://github.com/mees/calvin) |
| 🧠 MMMU & HELM | 🧠 | Multimodal reasoning & holistic LLM evaluation | [MMMU](https://mmmu-benchmark.github.io/) · [HELM](https://crfm.stanford.edu/helm/latest/) |

</details>

[⬆ back to top](#-table-of-contents)

---

## 🧭 The Collection at a Glance

<!-- BEGIN GENERATED SUMMARY -->
| Measure | Value |
|:---|---:|
| Curated studies | **135** |
| Classification assignments | **444** |
| Autonomous driving / UAV / robotics / cross-domain | **90 / 14 / 29 / 2** |
| Publication span | **2022–2026** |
| Records with DOI / arXiv identifier | **127 / 106** |
| Records with citation count / abstract | **101 / 94** |
| Records with model info / code or project link | **120 / 50** |
| Manuscript snapshot | **2026-12-11** |
| Metadata checked | **2026-12-23** |
<!-- END GENERATED SUMMARY -->

The canonical catalog indexes every unique study in the survey's ten RQ classification tables and stores multi-label category assignments separately so totals are never conflated. Manuscript §3.2 reports **131** narrative studies while the table-level inventory contains **135** unique papers; this four-study editorial reconciliation is documented transparently in [DATA.md](DATA.md). · [⬆ back to top](#-table-of-contents)

## 🔍 Search Methodology

Five-stage systematic review pipeline (**database search → abstract screening → full-text assessment → backward/forward snowballing → structured data extraction**), combining three Boolean query blocks:

- **System domains:** `autonomous driving` / `automated vehicle` / `self-driving` / `ADAS`; `unmanned aerial vehicle` / `UAV` / `drone`; `robot` / `robotics` / `manipulator` / `mobile robot`.
- **Testing & assurance:** `test` / `testing` / `validation` / `verification` / `simulation` / `scenario generation` / `scenario-based testing` / `fault detection` / `fault diagnosis` / `fault localization` / `test repair` / `fuzzing` / `coverage` / `safety analysis`.
- **Large-model technologies:** `large language model` / `foundation model` / `pre-trained model` / `generative model` / `multimodal model` / `vision-language model` / `LLM` / `VLM` / `MLLM` / `diffusion model` / `world model`.

✅ **Inclusion:** A large model actively operates inside the testing or assurance pipeline. · ❌ **Exclusion:** A large model serves solely as an internal perception, planning, or control component of the system under test. · [⬆ back to top](#-table-of-contents)

---

## 📊 Figure Gallery

All 14 visual artifacts are generated reproducibly in **accessible Vector SVG**, **high-resolution Retina / 300-DPI PNG**, and **print-ready Vector PDF**:

| # | Figure | Visual Role & Scope | Downloads |
|---:|:---|:---|:---:|
| 0 | **Repository Hero Banner** | Dark-editorial summary banner with closed-loop testing core | [SVG](assets/figures/repo-hero.svg) · [PNG](assets/figures/repo-hero.png) · [PDF](assets/figures/repo-hero.pdf) |
| 1 | **Tri-Domain Concept Panorama** | Inputs → 5 FM families & closed-loop workflow → ADS/UAV/Robotics outputs | [SVG](assets/figures/concept-panorama.svg) · [PNG](assets/figures/concept-panorama.png) · [PDF](assets/figures/concept-panorama.pdf) |
| 2 | **Nested FM & Testing Architecture** | Modality nesting (`MLLM ⊃ VLM ⊃ LLM`), Diffusion denoising, World rollout & brand tiles | [SVG](assets/figures/survey-overview.svg) · [PNG](assets/figures/survey-overview.png) · [PDF](assets/figures/survey-overview.pdf) |
| 3 | **Three-Lens Research Taxonomy** | RQ1 workflow, RQ2 techniques & RQ3 reliability with empirical subcategory bars | [SVG](assets/figures/taxonomy.svg) · [PNG](assets/figures/taxonomy.png) · [PDF](assets/figures/taxonomy.pdf) |
| 4 | **Publication Velocity & Modality Shift** | Dual-panel annual domain stack + cumulative growth + beyond-LLM shift | [SVG](assets/figures/publication-timeline.svg) · [PNG](assets/figures/publication-timeline.png) · [PDF](assets/figures/publication-timeline.pdf) |
| 5 | **FM & UAS Testing Timeline** | Segmented 2017–2026 swimlanes across 5 model families + corpus capstone | [SVG](assets/figures/fm-timeline.svg) · [PNG](assets/figures/fm-timeline.png) · [PDF](assets/figures/fm-timeline.pdf) |
| 6 | **RQ1 & RQ2 Research Landscape** | Domain-stacked distinct study bars vs. total category assignment tracks | [SVG](assets/figures/research-landscape.svg) · [PNG](assets/figures/research-landscape.png) · [PDF](assets/figures/research-landscape.pdf) |
| 7 | **Domain × RQ Coverage Matrices** | Annotated heatmaps with within-domain penetration shares | [SVG](assets/figures/domain-rq-matrices.svg) · [PNG](assets/figures/domain-rq-matrices.png) · [PDF](assets/figures/domain-rq-matrices.pdf) |
| 8 | **Bibliometric Citation Landscape** | Top-15 cited studies annotated with normalized venues and domains | [SVG](assets/figures/citation-landscape.svg) · [PNG](assets/figures/citation-landscape.png) · [PDF](assets/figures/citation-landscape.pdf) |
| 9 | **RQ3 Capabilities & SUT Granularity** | Manuscript §6.1–6.2 synthesis across 5 capabilities (`n=161`) & 3 test levels (`n=75`) | [SVG](assets/figures/rq3-reliability.svg) · [PNG](assets/figures/rq3-reliability.png) · [PDF](assets/figures/rq3-reliability.pdf) |
| 10 | **Foundation Model Families** | Corpus distribution of LLM, VLM, MLLM, Diffusion, and World Models by domain | [SVG](assets/figures/model-families.svg) · [PNG](assets/figures/model-families.png) · [PDF](assets/figures/model-families.pdf) |
| 11 | **Open Challenges & Research Agenda** | 3-column matrix: observed failure mode → technical pipeline → falsifiable metric | [SVG](assets/figures/research-agenda.svg) · [PNG](assets/figures/research-agenda.png) · [PDF](assets/figures/research-agenda.pdf) |
| 12 | **Simulation & Autopilot Stacks** | 21 tri-domain platforms stacked by unmanned domain with model-family tags | [SVG](assets/figures/simulator-usage.svg) · [PNG](assets/figures/simulator-usage.png) · [PDF](assets/figures/simulator-usage.pdf) |
| 13 | **Datasets & Failure Benchmarks** | 8 crash archives, driving datasets, and robotic failure suites stacked by domain | [SVG](assets/figures/dataset-usage.svg) · [PNG](assets/figures/dataset-usage.png) · [PDF](assets/figures/dataset-usage.pdf) |

Regenerate locally via [`scripts/compose_figures.py`](scripts/compose_figures.py), [`scripts/render_composed.py`](scripts/render_composed.py), and [`scripts/make_figures.py`](scripts/make_figures.py). · [⬆ back to top](#-table-of-contents)

---

## 🖥️ Interactive Explorer

**[wanglevy9.github.io/Survey](https://wanglevy9.github.io/Survey/)** — a zero-dependency, accessible research workbench powered by the same canonical dataset:

- 🔎 **Instant full-text search** (`⌘K` / `Ctrl+K`) over titles, authors, normalized venues, DOIs, arXiv IDs, models, and abstracts.
- 🎛️ **Multi-facet filtering & saved views**: intersect system domain, RQ lens, workflow/technique family, foundation-model family, and year; save reusable filter views locally.
- 📄 **Evidence drawer & lightbox**: inspect per-paper multi-label category paths, citation snapshots, hardware, code/project links, and full-scale vector figures with one-click SVG/PNG/PDF export.
- 📤 **Batch selection & export**: select individual papers or filtered slices and export clean UTF-8 CSV, JSON, or BibTeX.

## 🗄️ Data & Provenance

- 📦 **Canonical sources:** [`data/papers.json`](data/papers.json) · [`data/assignments.json`](data/assignments.json) · [`data/resources.json`](data/resources.json)
- 📊 **Generated exports:** [`papers.csv`](data/papers.csv) · [`assignments.csv`](data/assignments.csv) · [`papers.bib`](data/papers.bib) · [`summary.json`](data/summary.json) · [`enrichment_report.json`](data/enrichment_report.json)
- 🧾 **Schema & reconciliation contract:** [DATA.md](DATA.md)
- 🔁 **Continuous maintenance:** Candidate-only OpenAlex discovery (`discover.yml`) + scheduled Semantic Scholar enrichment (`metadata.yml`) + strict CI schema, figure, and Playwright browser checks (`validate.yml`).

## 🤝 Contributing

Community contributions — newly published papers, code/hardware links, platform entries, and metadata corrections — are warmly welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for inclusion criteria and local verification commands, or open a [New Paper Issue](https://github.com/WANGLEVY9/Survey/issues/new?template=new-paper.yml).

## 📄 License

**[MIT + NO CLAUDE (MITNC-1.0)](LICENSE)** — permissive MIT-style grant for all users and tools **except** Anthropic, PBC and its affiliates/systems (which are expressly excluded, including a text-and-data-mining opt-out). Third-party paper metadata and linked artifacts remain subject to their respective terms.

<div align="center">

[![Star History Chart](https://api.star-history.com/svg?repos=WANGLEVY9/Survey&type=Date)](https://star-history.com/#WANGLEVY9/Survey&Date)

[⬆ back to top](#-table-of-contents)

</div>

---

## 📚 Paper Catalog

Complete per-paper inventory across all four domain groups (`135` unique studies, `444` classification assignments). Expand any domain below to browse records inline, or open the [Interactive Web Atlas](https://wanglevy9.github.io/Survey/) and standalone [CATALOG.md](CATALOG.md) for faceted filtering. Legend: `🔗 Code` · `🌐 Project` · `💻 Hardware` · `—` unrecorded.

<!-- BEGIN GENERATED CATALOG -->

Citation counts are Semantic Scholar snapshots checked on 2026-12-23. Model names are title/abstract mentions unless explicitly reviewed; model families may be inferred. Code/project links are included only when recorded or verified.

<details>
<summary><strong>🚗 Autonomous driving (90)</strong></summary>

| Paper | Date | Venue | RQ families | Models / family | Code / Hardware | Citations |
|:---|:---:|:---|:---|:---|:---|---:|
| [AgentDrive: An Open Benchmark Dataset for Agentic AI Reasoning with LLM-Generated Scenarios in Autonomous Systems](https://arxiv.org/abs/2601.16964) | 2026-01-23 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/maferrag/AgentDrive) | 5 |
| [An LLM-driven Scenario Generation Pipeline Using an Extended Scenic DSL for Autonomous Driving Safety Validation](https://arxiv.org/abs/2602.20644) | 2026-02-24 | arXiv | RQ1: Test Execution; Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | GPT-4o-mini, GPT-4o | — | 3 |
| [AnchorDrive: LLM Scenario Rollout with Anchor-Guided Diffusion Regeneration for Safety-Critical Scenario Generation](https://arxiv.org/abs/2603.02542) | 2026-03-03 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Prompt Engineering<br>RQ3: Hallucination Handling | Diffusion Model, LLM | — | 2 |
| [BlindSpotFuzz: Testing Autonomous Driving Systems through Blind-Spot-Guided Fuzzing](https://link.springer.com/article/10.1007/s10515-026-00597-x) | 2026-02-07 | Autom. Softw. Eng. | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | — | — | 3 |
| [CRASH: Cognitive Reasoning Agent for Safety Hazards in Autonomous Driving](https://arxiv.org/abs/2603.15364) | 2026-03-16 | arXiv | RQ1: Fault Localization and Diagnosis | LLM | — | 2 |
| [Diverse human driving vehicle simulation in background traffic for autonomous driving tests](https://ojs.aaai.org/index.php/AAAI/article/view/40950) | 2026-03-14 | AAAI | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://ojs.aaai.org/index.php/AAAI/article/download/40950/44911) | 2 |
| [EvoDrive: Pareto Evolution for Safety-Critical Autonomous Driving via Self-Improving LLM Agents](https://arxiv.org/abs/2606.03678) | 2026-06-02 | arXiv | RQ2: Prompt Engineering | LLM | — | 1 |
| [Grammar-Constrained Refinement of Safety Operational Rules Using Language in the Loop: What Could Go Wrong](https://arxiv.org/abs/2604.23523) | 2026 | ICSE 2026 | RQ1: Test Repair<br>RQ2: Other Techniques; Prompt Engineering<br>RQ3: Hallucination Handling | — | — | — |
| [Learning From Failures: LLM-Guided Safety-Critical Scenario Recommendation for Self-Evolving Autonomous Driving](https://ieeexplore.ieee.org/document/11359300) | 2026-03-01 | IEEE VTM | RQ2: Prompt Engineering | LLM | — | 1 |
| [LLM/VLM-Driven Integrated Testing Framework for Autonomous Driving Assistance Systems: From Requirements to Failure Attribution](https://ieeexplore.ieee.org/document/11525613) | 2026 | ICMTIM 2026 | RQ1: Test Scenario Generation | LLM, VLM | — | — |
| [LLM4AV: Large Language Model-Driven Autonomous Vehicle Scenario Generation](https://link.springer.com/chapter/10.1007/978-981-95-6426-2_9) | 2026 | WISA | RQ1: Test Scenario Generation | LLM | — | 0 |
| [PCASim: Promptable Closed-loop Adversarial Simulation for Urban Traffic Environment](https://arxiv.org/abs/2605.15654) | 2026 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Other Techniques; Prompt Engineering; Retrieval-Augmented Generation<br>RQ3: Hallucination Handling | LLM | [🌐 Project](https://zhenhaooo.github.io/PCASim.github.io/) | — |
| [PlannerForge: LLM Agents for Scenario-Based Testing of Motion Planners in Autonomous Driving](https://arxiv.org/abs/2609.08965) | 2026 | arXiv | RQ1: Test Execution | LLM | [🔗 Code](https://github.com/TUM-AVS/PlannerForge) · 💻 RTX5090 & API | — |
| [ROMAN: Reward-Orchestrated Multi-Head Attention Network for Autonomous Driving System Testing](https://arxiv.org/abs/2602.05629) | 2026-02-05 | arXiv | RQ1: Test Scenario Generation<br>RQ3: Hallucination Handling | LLM | — | 0 |
| [Scenario Generation for Testing of Autonomous Driving Systems Using Real-World Failure Records](https://arxiv.org/abs/2606.31131) | 2026-06-30 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/anjaliParashar/crash2scenario) · 💻 API | 0 |
| [SG-CADVLM: A Context-Aware Decoding Powered Vision-Language Model for Safety-Critical Scenario Generation in Autonomous Driving](https://doi.org/10.1080/23249935.2026.2666104) | 2026 | Transportmetrica A | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation<br>RQ3: Hallucination Handling | VLM | — | — |
| [Towards Lawful Autonomous Driving: Deriving Scenario-Aware Driving Requirements from Traffic Laws and Regulations](https://arxiv.org/abs/2604.24562) | 2026-04-27 | Commun. Transp. Res. | RQ1: Test Execution; Test Scenario Generation<br>RQ2: Fine-Tuning; Prompt Engineering<br>RQ3: Hallucination Handling | LLM | — | 0 |
| [TRACE: Topology-aware Reconstruction of Accidents in CARLA for AV Evaluation](https://doi.org/10.1145/3803437.3806426) | 2026-04-23 | FSE | RQ1: Test Scenario Generation<br>RQ2: Other Techniques; Prompt Engineering<br>RQ3: Hallucination Handling | LLM | [🔗 Code](https://github.com/NahianSalsabil/carla-benchmark) · 💻 API | 2 |
| [TrafficAlign: Aligning Large Language Models for Traffic Scenario Generation](https://arxiv.org/abs/2606.29097) | 2026-06-01 | CVPR | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/TrafficComposer/TrafficAlign) · [🌐 Project](https://openaccess.thecvf.com/content/CVPR2026/papers/Tu_TrafficAlign_Aligning_Large_Language_Models_for_Traffic_Scenario_Generation_CVPR_2026_paper.pdf) | 2 |
| [A Comprehensive LLM-powered Framework for Driving Intelligence Evaluation](https://doi.org/10.48550/arXiv.2503.05164) | 2025 | arXiv | RQ1: Test Execution<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | LLM | [🔗 Code](https://github.com/AIR-DISCOVER/Driving-Intellenge-Evaluation-Framework) · 💻 API | — |
| [A Tool for Benchmarking Large Language Models' Robustness in Assessing the Realism of Driving Scenarios](https://doi.org/10.48550/arXiv.2511.04267) | 2025 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM, VLM | 💻 API | — |
| [AccidentSim: Generating Vehicle Collision Videos with Physically Realistic Collision Trajectories from Real-World Accident Reports](https://doi.org/10.48550/arXiv.2503.20654) | 2025 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | — | — | 4 |
| [AGENTS-LLM: Augmentative GENeration of Challenging Traffic Scenarios with an Agentic LLM Framework](https://arxiv.org/abs/2507.13729) | 2025-07-18 | IROS | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Other Techniques; Prompt Engineering | LLM | 💻 API | 12 |
| [An LLM-Empowered Adaptive Evolutionary Algorithm for Multi-Component Deep Learning Systems](https://doi.org/10.1609/aaai.v39i19.34303) | 2025 | AAAI 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | — | — |
| [Are Requirements Really All You Need? A Case Study of LLM-Driven Configuration Code Generation for Automotive Simulations](https://arxiv.org/abs/2505.13263) | 2025-05-19 | arXiv | RQ1: Test Execution | LLM | — | 2 |
| [Automated generation of test scenarios for autonomous driving using LLMs](https://www.mdpi.com/2079-9292/14/16/3177) | 2025 | Electronics | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://www.mdpi.com/2079-9292/14/16/3177) | — |
| [Automatically Generating Content for Testing Autonomous Vehicles from User Descriptions](https://ieeexplore.ieee.org/document/11023959) | 2025-04-27 | ICSE | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | ChatGPT | — | 4 |
| [AutoMT: A Multi-Agent LLM Framework for Automated Metamorphic Testing of Autonomous Driving Systems](https://arxiv.org/abs/2510.19438) | 2025-10-22 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Other Techniques; Prompt Engineering | LLM | — | 3 |
| [BEV-TSR: Text-Scene Retrieval in BEV Space for Autonomous Driving](https://doi.org/10.1609/aaai.v39i7.32782) | 2024-01-02 | AAAI 2025 | RQ2: Fine-Tuning | LLM | [🌐 Project](https://ojs.aaai.org/index.php/AAAI/article/download/32782/34937) | 27 |
| [ChatBEV: Empowering Traffic Scene Understanding and Simulation via Vision-Language Model](https://doi.org/10.48550/arXiv.2503.13938) | 2025 | arXiv | RQ2: Fine-Tuning | VLM | — | — |
| [Conversational Code Generation: a Case Study of Designing a Dialogue System for Generating Driving Scenarios for Testing Autonomous Vehicles](https://arxiv.org/abs/2410.09829) | 2024-10-13 | GeCoIn@ECAI | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | LLM | 💻 A6000 | 5 |
| [CrashAgent: Crash Scenario Generation via Multi-modal Reasoning](https://doi.org/10.48550/arXiv.2505.18341) | 2025-05-23 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Prompt Engineering | LLM, VLM | 💻 API | 11 |
| [David vs. Goliath: A comparative study of different-sized LLMs for code generation in the domain of automotive scenario generation](https://doi.org/10.48550/arXiv.2510.14115) | 2025-10-15 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | GPT-4o, GPT-5, Gemini 2.5, Gemini, CodeLlama | — | 4 |
| [DriveGen: Towards Infinite Diverse Traffic Scenarios with Large Models](https://doi.org/10.48550/arXiv.2503.05808) | 2025 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | Diffusion Model | — | — |
| [DriveSOTIF: Advancing Perception SOTIF Through Multimodal Large Language Models](https://doi.org/10.48550/arXiv.2505.07084) | 2025 | arXiv | RQ2: Fine-Tuning | LLM, MLLM | [🔗 Code](https://github.com/s95huang/DriveSOTIF) | 3 |
| [Driving Through Uncertainty: Risk-Averse Control with LLM Commonsense for Autonomous Driving under Perception Deficits](https://doi.org/10.48550/arXiv.2503.07020) | 2025 | arXiv | RQ1: Test Repair | LLM | — | — |
| [Driving-RAG: Driving Scenarios Embedding, Search, and RAG Applications](https://doi.org/10.48550/arXiv.2504.04419) | 2025 | arXiv | RQ3: Hallucination Handling | — | — | — |
| [Fine-grained Testing for Autonomous Driving Software: a Study on Autoware with LLM-driven Unit Testing](https://doi.org/10.48550/arXiv.2501.09866) | 2025-01-16 | arXiv | RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | LLM | — | 6 |
| [FixDrive: Automatically Repairing Autonomous Vehicle Driving Behaviour for $0.08 per Violation](https://doi.org/10.48550/arXiv.2502.08260) | 2025 | arXiv | RQ1: Test Repair<br>RQ2: Prompt Engineering | — | — | — |
| [From Failures to Fixes: LLM-Driven Scenario Repair for Self-Evolving Autonomous Driving](https://doi.org/10.48550/arXiv.2505.22067) | 2025 | arXiv | RQ1: Test Execution; Test Repair | LLM | 💻 RTX4090 | — |
| [From Words to Collisions: LLM-Guided Evaluation and Adversarial Generation of Safety-Critical Driving Scenarios](https://arxiv.org/abs/2502.02145) | 2025-02-04 | IEEE ITSC 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/TUM-AVS/From-Words-to-Collisions) · 💻 API | 14 |
| [LD-Scene: LLM-Guided Diffusion for Controllable Generation of Adversarial Safety-Critical Driving Scenarios](https://doi.org/10.48550/arXiv.2505.11247) | 2025-05-16 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | Diffusion Model, LLM | 💻 RTX4090 | 29 |
| [Learning from Risk: LLM-Guided Generation of Safety-Critical Scenarios with Prior Knowledge](https://arxiv.org/abs/2511.20726) | 2025-11-25 | Transp. Res. Part E | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/echoleaeperw/LRF) | 3 |
| [LinguaSim: Interactive Multi-Vehicle Testing Scenario Generation via Natural Language Instruction Based on Large Language Models](https://arxiv.org/abs/2510.08046) | 2025-10-09 | IEEE ITSC 2025 | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Other Techniques; Retrieval-Augmented Generation | LLM | — | 4 |
| [LLM-Assisted Tool for Joint Generation of Formulas and Functions in Rule-Based Verification of Map Transformations](https://arxiv.org/abs/2511.01423) | 2025-11-03 | ASE 2025 | RQ2: Prompt Engineering | LLM | — | 2 |
| [LLM-attacker: Enhancing Closed-loop Adversarial Scenario Generation for Autonomous Driving with Large Language Models](https://doi.org/10.48550/arXiv.2501.15850) | 2025 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Prompt Engineering | LLM | 💻 RTX 4000 | — |
| [Llm-based autonomous automotive testing simulation with claude 3.5 sonnet](https://ieeexplore.ieee.org/document/11088758) | 2025 | ICCSP 2025 | RQ1: Test Scenario Generation | Claude 3.5, Claude 3 | — | — |
| [LLM-Based Semantic Modeling and Cooperative Evolutionary Fuzzing for Traffic Violation Scenario Generation](https://doi.org/10.1109/APSEC66846.2025.00060) | 2025-12-02 | APSEC 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | LLM | — | 1 |
| [LLM-Enhanced Traffic Editor for Accelerated Testing of Autonomous Vehicles under Various Pedestrian Behaviors](https://doi.org/10.1117/12.3062033) | 2025-04-28 | STCE 2024 | RQ2: Prompt Engineering | LLM | [🌐 Project](https://aizierjiang.github.io/LLM4TrafficEditor) | 2 |
| [LMM-enhanced Safety-Critical Scenario Generation for Autonomous Driving System Testing From Non-Accident Traffic Videos](https://arxiv.org/abs/2406.10857) | 2024-06-16 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | MLLM | [🌐 Project](https://anonymous.4open.science/r/CRISER/README.md) · 💻 RTX2080 | 12 |
| [LOFT: An LLM-Enhanced Multi-Objective Search Framework for Fault Injection Testing of Autonomous Driving Systems](https://ieeexplore.ieee.org/document/11229755) | 2025-10-21 | IEEE ISSRE 2025 | RQ2: Prompt Engineering | LLM | — | 3 |
| [Multi-modal Traffic Scenario Generation for Autonomous Driving System Testing](https://doi.org/10.48550/arXiv.2505.14881) | 2025 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | MLLM | 💻 API | — |
| [On Simulation-Guided LLM-based Code Generation for Safe Autonomous Driving Software](https://doi.org/10.48550/arXiv.2504.02141) | 2025 | arXiv | RQ1: Test Repair<br>RQ2: Other Techniques; Prompt Engineering<br>RQ3: Hallucination Handling | LLM | — | — |
| [SAFE: Harnessing LLM for Scenario-Driven ADS Testing from Multimodal Crash Data](https://arxiv.org/abs/2502.02025) | 2025-02-04 | ICSE | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | LLM, VLM | 💻 API | 5 |
| [Seeking to Collide: Online Safety-Critical Scenario Generation for Autonomous Driving with Retrieval Augmented Large Language Models](https://doi.org/10.48550/arXiv.2505.00972) | 2025 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | LLM | 💻 API | — |
| [Talk2Traffic: Interactive and Editable Traffic Scenario Generation for Autonomous Driving with Multimodal Large Language Model](https://openaccess.thecvf.com/content/CVPR2025W/WDFM-AD/html/Sheng_Talk2Traffic_Interactive_and_Editable_Traffic_Scenario_Generation_for_Autonomous_Driving_CVPRW_2025_paper.html) | 2025 | CVPR 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | LLM, MLLM | [🌐 Project](https://zihaosheng.github.io/Talk2Traffic/) | — |
| [TARGET: Traffic Rule-Based Test Generation for Autonomous Driving via Validated LLM-Guided Knowledge Extraction](https://doi.org/10.1109/TSE.2025.3569086) | 2023-05-10 | IEEE TSE | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering<br>RQ3: Hallucination Handling | LLM | 💻 API&RTX4090 | 31 |
| [Text2Scenario: Text-Driven Scenario Generation for Autonomous Driving Test](https://doi.org/10.48550/arXiv.2503.02911) | 2025-03-04 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://caixxuan.github.io/Text2Scenario.GitHub.io) | 44 |
| [Txt2Sce: Scenario Generation for Autonomous Driving System Testing Based on Textual Reports](https://arxiv.org/abs/2509.02150) | 2025-09-02 | arXiv | RQ1: Test Scenario Generation | LLM | 💻 RTX3070Ti | 7 |
| [Chat2Scenario: Scenario Extraction From Dataset Through Utilization of Large Language Model](https://doi.org/10.1109/IV55156.2024.10588843) | 2024-04-24 | IEEE IV 2024 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/ftgTUGraz/Chat2Scenario) | 31 |
| [ChatDyn: Language-Driven Multi-Actor Dynamics Generation in Street Scenes](https://doi.org/10.48550/arXiv.2412.08685) | 2024-12-11 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Prompt Engineering | LLM | [🌐 Project](https://vfishc.github.io/chatdyn) | 7 |
| [ChatScene: Knowledge-Enabled Safety-Critical Scenario Generation for Autonomous Vehicles](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_ChatScene_Knowledge-Enabled_Safety-Critical_Scenario_Generation_for_Autonomous_Vehicles_CVPR_2024_paper.html) | 2024-05-22 | CVPR 2024 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation<br>RQ3: Hallucination Handling | LLM | [🔗 Code](https://github.com/javyduck/ChatScene) · [🌐 Project](https://openaccess.thecvf.com/content/CVPR2024/html/Zhang_ChatScene_Knowledge-Enabled_Safety-Critical_Scenario_Generation_for_Autonomous_Vehicles_CVPR_2024_paper.html) · 💻 API | 223 |
| [Controllable Traffic Simulation through LLM-Guided Hierarchical Reasoning and Refinement](https://doi.org/10.48550/arXiv.2409.15135) | 2024 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | Diffusion Model, LLM | — | 9 |
| [DiaVio: LLM-Empowered Diagnosis of Safety Violations in ADS Simulation Testing](https://dl.acm.org/doi/10.1145/3650212.3652135) | 2024-09-11 | ISSTA 2024 | RQ1: Fault Localization and Diagnosis<br>RQ2: Fine-Tuning | LLM | — | 27 |
| [DriveDreamer-2: LLM-Enhanced World Models for Diverse Driving Video Generation](https://doi.org/10.48550/arXiv.2403.06845) | 2024-03-11 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Fine-Tuning | DriveDreamer | [🔗 Code](https://github.com/f1yfisher/DriveDreamer2) · 💻 A800 | 282 |
| [Editable Scene Simulation for Autonomous Driving via Collaborative LLM-Agents](https://arxiv.org/abs/2402.05766) | 2024-02-08 | CVPR 2024 | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration | LLM | [🔗 Code](https://github.com/yifanlu0227/ChatSim) · [🌐 Project](https://openaccess.thecvf.com/content/CVPR2024/papers/Wei_Editable_Scene_Simulation_for_Autonomous_Driving_via_Collaborative_LLM-Agents_CVPR_2024_paper.pdf) · 💻 API | 175 |
| [Enhancing Autonomous Vehicle Training with Language Model Integration and Critical Scenario Generation](https://arxiv.org/abs/2404.08570) | 2024-04-12 | arXiv | RQ1: Test Scenario Generation<br>RQ3: Hallucination Handling | LLM | [🔗 Code](https://github.com/zachtian/CRITICAL) · 💻 A6000 | 35 |
| [Language-Driven Interactive Traffic Trajectory Generation](https://doi.org/10.48550/arXiv.2405.15388) | 2024-05-24 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | — | [🔗 Code](https://github.com/X1a-jk/InteractTraj.git) | 31 |
| [LASER: Script Execution by Autonomous Agents for On-demand Traffic Simulation](https://doi.org/10.48550/arXiv.2410.16197) | 2024 | arXiv | RQ2: Multi-Agent Collaboration; Prompt Engineering | — | — | — |
| [LeGEND: A Top-Down Approach to Scenario Generation of Autonomous Driving Systems Assisted by Large Language Models](https://doi.org/10.1145/3691620.3695520) | 2024-09-16 | ASE 2024 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/MayDGT/LeGEND) · [🌐 Project](https://zenodo.org/records/13374264/files/ASE2024_AE.pdf) · 💻 RTX3090 | 64 |
| [LLMScenario: Large Language Model Driven Scenario Generation](https://ieeexplore.ieee.org/document/10529537) | 2024-11-01 | IEEE T-SMC | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | 💻 API | 112 |
| [Multimodal Large Language Model Driven Scenario Testing for Autonomous Vehicles](https://doi.org/10.48550/arXiv.2409.06450) | 2024-09-10 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | LLM, MLLM | — | 36 |
| [ODD-diLLMma: Driving Automation System ODD Compliance Checking using LLMs](https://par.nsf.gov/biblio/10596349) | 2024-10-14 | IROS 2024 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://par.nsf.gov/biblio/10596349) | 8 |
| [Promptable Closed-loop Traffic Simulation](https://proceedings.mlr.press/v270/tan25a.html) | 2024-09-09 | CoRL 2024 | RQ1: Test Scenario Generation | LLM | [🌐 Project](https://ariostgx.github.io/ProSim) · 💻 A100 | 44 |
| [Realistic Corner Case Generation for Autonomous Vehicles with Multimodal Large Language Model](https://doi.org/10.48550/arXiv.2412.00243) | 2024-11-29 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM, MLLM | 💻 API&RTX3090 | 21 |
| [Reality Bites: Assessing the Realism of Driving Scenarios with Large Language Models](https://doi.org/10.1145/3650105.3652296) | 2024-03-14 | FORGE 2024 | RQ2: Prompt Engineering | GPT-3.5, Llama 2, Mistral | [🔗 Code](https://github.com/Simula-COMPLEX/RealityBites) · 💻 API | 23 |
| [SceneDiffuser: Efficient and Controllable Driving Simulation Initialization and Rollout](https://doi.org/10.48550/arXiv.2412.12129) | 2024-12-05 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | Diffusion Model, LLM | — | 92 |
| [ScenicNL: Generating Probabilistic Scenario Programs from Natural Language](https://doi.org/10.48550/arXiv.2405.03709) | 2024-05-03 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Other Techniques; Prompt Engineering; Retrieval-Augmented Generation<br>RQ3: Hallucination Handling | LLM | — | 37 |
| [SoVAR: Build Generalizable Scenarios from Accident Reports for Autonomous Driving Testing](https://doi.org/10.1145/3691620.3695037) | 2024-09-12 | ASE 2024 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | 💻 RTX4070 | 54 |
| [Testing Learning-Enabled Cyber-Physical Systems with Large-Language Models: A Formal Approach](https://doi.org/10.1145/3663529.3663779) | 2023-11-13 | FSE 2024 | RQ2: Prompt Engineering | LLM | — | 14 |
| [Text-to-Drive: Diverse Driving Behavior Synthesis via Large Language Models](https://doi.org/10.1109/IROS58592.2024.10801754) | 2024-06-06 | IROS 2024 | RQ1: Test Scenario Generation<br>RQ2: Retrieval-Augmented Generation | LLM | — | 16 |
| [Traffic Scene Generation from Natural Language Description for Autonomous Vehicles with Large Language Model](https://doi.org/10.48550/arXiv.2409.09575) | 2024-09-15 | arXiv | RQ1: Test Scenario Generation | LLM | [🔗 Code](https://github.com/basiclab/TTSG) · 💻 API | 28 |
| [Traj-LLM: A New Exploration for Empowering Trajectory Prediction with Pre-trained Large Language Models](https://doi.org/10.48550/arXiv.2405.04909) | 2024-05-08 | arXiv | RQ2: Fine-Tuning | LLM | — | 0 |
| [Dialogue-based generation of self-driving simulation scenarios using Large Language Models](https://doi.org/10.48550/arXiv.2310.17372) | 2023-10-26 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | — | 12 |
| [Domain Knowledge Distillation from Large Language Model: An Empirical Study in the Autonomous Driving Domain](https://arxiv.org/abs/2307.11769) | 2023-07-17 | IEEE ITSC 2023 | RQ2: Other Techniques | ChatGPT | [🌐 Project](https://wrap.warwick.ac.uk/id/eprint/177623/1/WRAP-Domain-knowledge-distillation-large-language-model-driving-23.pdf) | 30 |
| [Language Conditioned Traffic Generation](https://arxiv.org/abs/2307.07947) | 2023-07-16 | CoRL | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🔗 Code](https://github.com/Ariostgx/lctgen/) · [🌐 Project](https://ariostgx.github.io/lctgen) · 💻 API | 133 |
| [Language-Guided Traffic Simulation via Scene-Level Diffusion](https://doi.org/10.48550/arXiv.2306.06344) | 2023-06-10 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | Diffusion Model, LLM | 💻 RTX 3090 | 193 |
| [Natural-language-driven Simulation Benchmark and Copilot for Efficient Production of Object Interactions in Virtual Road Scenes](https://doi.org/10.48550/arXiv.2312.04008) | 2023-12-07 | arXiv | RQ1: Test Scenario Generation | — | — | 4 |
| [Semantic Anomaly Detection with Large Language Models](https://doi.org/10.48550/arXiv.2305.11307) | 2023 | arXiv | RQ2: Prompt Engineering | LLM | — | — |
| [ADEPT: A Testing Platform for Simulated Autonomous Driving](https://doi.org/10.1145/3551349.3559528) | 2022-10-10 | ASE 2022 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | — | — | 18 |

</details>

<details>
<summary><strong>🛸 Uncrewed aerial vehicles (14)</strong></summary>

| Paper | Date | Venue | RQ families | Models / family | Code / Hardware | Citations |
|:---|:---:|:---|:---|:---|:---|---:|
| [Agentic LLM-Driven Simulation Testing and Automated Analysis for Small Uncrewed Aerial Systems](https://ssrn.com/abstract=6537456) | 2026 | SSRN | RQ1: Fault Localization and Diagnosis; Test Execution; Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Other Techniques | LLM | [🌐 Project](https://ssrn.com/abstract=6537456) | — |
| [Context-Aware Remote ID Anomaly Detection for UAS Activity Monitoring Using Multi-Agent LLM Reasoning](https://ieeexplore.ieee.org/document/11570603) | 2026-04-14 | IEEE ICNS 2026 | RQ2: Multi-Agent Collaboration | LLM | — | 0 |
| [Detection of vulnerabilities in software for unmanned aerial vehicles by using large language models](https://journals.uran.ua/eejet/article/view/352029) | 2026-02-27 | EEJET | RQ1: Fault Localization and Diagnosis<br>RQ2: Other Techniques; Prompt Engineering | LLM | [🌐 Project](https://journals.uran.ua/eejet/article/view/352029) | 3 |
| [DroneTest-Copilot: AGI-Powered Automated Detection and Repair of Flaws in Drone Autotest Suites](https://ieeexplore.ieee.org/document/11348971) | 2026 | IEEE TNSE | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | LLM | — | 3 |
| [MAVAudit-Graph: A Multi-Agent System for Autonomous UAV Security Testing](https://ieeexplore.ieee.org/document/11508891) | 2026-03-20 | ICAACE 2026 | RQ1: Test Execution | — | — | 1 |
| [TrustPKBG: Trustworthy Protocol Knowledge Blueprints Generation via LLM for Low-Altitude AAV Networks](https://ieeexplore.ieee.org/document/11366924) | 2026 | IEEE TCCN | RQ2: Multi-Agent Collaboration; Prompt Engineering | LLM | — | 2 |
| [Boosting resilience design of cargo UAVs: a fault diagnosis method utilizing MRKG and LLM-FCT reasoning](https://doi.org/10.1080/09544828.2025.2508124) | 2025-05-26 | J. Eng. Des. | RQ2: Retrieval-Augmented Generation | LLM | — | 12 |
| [Extracting Formal Specifications from Documents Using LLMs for Automated Testing](https://arxiv.org/abs/2504.01294) | 2025-04-02 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Other Techniques; Prompt Engineering<br>RQ3: Hallucination Handling | GPT-4o, Llama | — | 11 |
| [Large Language Model-Driven Closed-Loop UAV Operation with Semantic Observations](https://doi.org/10.48550/arXiv.2507.01930) | 2025 | arXiv | RQ1: Test Execution; Test Repair<br>RQ2: Prompt Engineering | LLM | — | — |
| [LLM-Agents Driven Automated Simulation Testing and Analysis of small Uncrewed Aerial Systems](https://arxiv.org/abs/2501.11864) | 2025-01-21 | ICSE | RQ1: Fault Localization and Diagnosis; Test Execution; Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Other Techniques; Prompt Engineering; Retrieval-Augmented Generation<br>RQ3: Hallucination Handling | LLM | — | 17 |
| [PAVE-MAVLink: Formal Verification of MAVLink 2 for Secure UAV Communications](https://ieeexplore.ieee.org/document/11310743) | 2025-10-06 | IEEE MILCOM 2025 | RQ1: Test Scenario Generation<br>RQ2: Other Techniques | LLM | — | 7 |
| [RisConFix: LLM-based Automated Repair of Risk-Prone Drone Configurations](https://arxiv.org/abs/2512.07122) | 2025-12-08 | IEEE International Conference on So… | RQ1: Test Repair<br>RQ2: Prompt Engineering | LLM | — | 0 |
| [Real-Time Anomaly Detection and Reactive Planning with Large Language Models](https://arxiv.org/abs/2407.08735) | 2024-07-11 | RSS | RQ1: Test Repair<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://sites.google.com/view/aesop-llm) | 141 |
| [SAFLITE: Fuzzing Autonomous Systems via Large Language Models](https://doi.org/10.48550/arXiv.2412.18727) | 2024-12-25 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | GPT-3.5, Llama 2, Mistral | — | 4 |

</details>

<details>
<summary><strong>🤖 Robotics (29)</strong></summary>

| Paper | Date | Venue | RQ families | Models / family | Code / Hardware | Citations |
|:---|:---:|:---|:---|:---|:---|---:|
| [Guardian: Detecting Robotic Manipulation Failures with Vision-Language Models](https://arxiv.org/abs/2512.01946) | 2026 | arXiv | RQ1: Fault Localization and Diagnosis<br>RQ2: Fine-Tuning; Prompt Engineering | VLM | — | 22 |
| [Pre-Execution Safety Gate & Task Safety Contracts for LLM-Controlled Robot Systems](https://arxiv.org/abs/2604.05427) | 2026-04-07 | arXiv | RQ2: Other Techniques; Prompt Engineering | LLM | — | 7 |
| [RoboFailRing: Retrieval-Augmented and Language Grounding Failure Detection for VLM-enabled Robotic Manipulation](https://aclanthology.org/2026.acl-long.602/) | 2026 | ACL | RQ1: Fault Localization and Diagnosis<br>RQ2: Other Techniques; Retrieval-Augmented Generation | VLM | [🔗 Code](https://github.com/DynamicPoet/) · [🌐 Project](https://aclanthology.org/2026.acl-long.602/) | 4 |
| [RoboLab: A High-Fidelity Simulation Benchmark for Analysis of Task Generalist Policies](https://arxiv.org/abs/2604.09860) | 2026-04-10 | Robotics | RQ1: Test Scenario Generation<br>RQ2: Other Techniques; Prompt Engineering | LLM | [🌐 Project](https://research.nvidia.com/labs/srl/projects/robolab/) | 125 |
| [RoboPlayground: Democratizing Robotic Evaluation through Structured Physical Domains](https://arxiv.org/abs/2604.05226) | 2026-04-06 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | — | [🌐 Project](https://roboplayground.github.io) | 4 |
| [Vision Language Model-based Testing of Industrial Autonomous Mobile Robots](https://arxiv.org/abs/2508.02338) | 2026 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | VLM | — | — |
| [VISOR: A Vision-Language Model-based Test Oracle for Testing Robots](https://arxiv.org/abs/2605.10408) | 2026 | arXiv | RQ1: Test Execution<br>RQ2: Prompt Engineering | VLM | — | — |
| [AHA: A Vision-Language-Model for Detecting and Reasoning Over Failures in Robotic Manipulation](https://openreview.net/forum?id=JVkdSi7Ekg) | 2024-10-01 | ICLR 2025 | RQ1: Fault Localization and Diagnosis<br>RQ2: Fine-Tuning; Prompt Engineering | GPT-4o, GPT-4 | [🌐 Project](https://openreview.net/forum?id=JVkdSi7Ekg) | 300 |
| [Code-as-Monitor: Constraint-aware Visual Programming for Reactive and Proactive Robotic Failure Detection](https://arxiv.org/abs/2412.04455) | 2025 | arXiv | RQ1: Fault Localization and Diagnosis<br>RQ2: Other Techniques | — | — | — |
| [FailSafe: Reasoning and Recovery from Failures in Vision-Language-Action Models](https://arxiv.org/abs/2510.01642) | 2025 | arXiv | RQ1: Test Execution; Test Repair<br>RQ2: Fine-Tuning | VLM | — | — |
| [GENMANIP: LLM-driven Simulation for Generalizable Instruction-Following Manipulation](https://openaccess.thecvf.com/content/CVPR2025/html/Gao_GENMANIP_LLM-driven_Simulation_for_Generalizable_Instruction-Following_Manipulation_CVPR_2025_paper.html) | 2025-06-10 | CVPR 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://openaccess.thecvf.com/content/CVPR2025/papers/Gao_GENMANIP_LLM-driven_Simulation_for_Generalizable_Instruction-Following_Manipulation_CVPR_2025_paper.pdf) | 39 |
| [GRS: Generating Robotic Simulation Tasks from Real-World Images](https://openaccess.thecvf.com/content/CVPR2025W/CV2/html/Zook_GRS_Generating_Robotic_Simulation_Tasks_from_Real-World_Images_CVPRW_2025_paper.html) | 2025 | CVPR 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | — | [🌐 Project](https://openaccess.thecvf.com/content/CVPR2025W/CV2/html/Zook_GRS_Generating_Robotic_Simulation_Tasks_from_Real-World_Images_CVPRW_2025_paper.html) | — |
| [INPROVF: Leveraging Large Language Models to Repair High-level Robot Controllers from Assumption Violations](https://doi.org/10.48550/arXiv.2503.13660) | 2025 | arXiv | RQ1: Test Repair<br>RQ2: Other Techniques; Prompt Engineering | LLM | — | — |
| [Interactive Robot Action Replanning using Multimodal LLM Trained from Human Demonstration Videos](https://www.merl.com/publications/TR2025-034) | 2025-04-06 | ICASSP 2025 | RQ1: Test Scenario Generation<br>RQ2: Fine-Tuning | LLM | [🌐 Project](https://www.merl.com/publications/TR2025-034) | 12 |
| [RAIDER: Tool-Equipped Large Language Model Agent for Robotic Action Issue Detection, Explanation and Recovery](https://doi.org/10.48550/arXiv.2503.17703) | 2025-03-22 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Other Techniques; Prompt Engineering<br>RQ3: Hallucination Handling | LLM | [🌐 Project](https://eurecat.github.io/raider-llmagent/) | 2 |
| [RCareGen: An Interface for Scene and Task Generation in RCareWorld](https://par.nsf.gov/biblio/10632502) | 2025-03-04 | HRI 2025 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://par.nsf.gov/biblio/10632502) | 5 |
| [ReGen: Generative Robot Simulation via Inverse Design](https://arxiv.org/abs/2511.04769) | 2025-11-06 | ICLR | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | [🌐 Project](https://regen-sim.github.io/) | 9 |
| [RoboTwin 2.0: A Scalable Data Generator and Benchmark with Strong Domain Randomization for Robust Bimanual Robotic Manipulation](https://doi.org/10.48550/arXiv.2506.18088) | 2025-06-22 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Multi-Agent Collaboration; Prompt Engineering | MLLM, VLM | [🔗 Code](https://github.com/robotwin-Platform/robotwin/) · [🌐 Project](https://robotwin-platform.github.io/) | 1144 |
| [Video Perception Models for 3D Scene Synthesis](https://doi.org/10.48550/arXiv.2506.20601) | 2025-06-25 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM, MLLM | — | 14 |
| [WorldGym: World Model as An Environment for Policy Evaluation](https://doi.org/10.48550/arXiv.2506.00613) | 2025 | arXiv | RQ1: Test Execution<br>RQ2: Prompt Engineering | World Model | — | — |
| ["Don't Forget to Put the Milk Back!" Dataset for Enabling Embodied Agents to Detect Anomalous Situations](https://doi.org/10.1109/LRA.2024.3430129) | 2024-04-12 | IEEE RA-L | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | GPT-4 | — | 15 |
| [Creating and Repairing Robot Programs in Open-World Domains](https://doi.org/10.48550/arXiv.2410.18893) | 2024-10-24 | arXiv | RQ1: Test Repair<br>RQ2: Prompt Engineering | LLM | — | 6 |
| [DoReMi: Grounding Language Model by Detecting and Recovering from Plan-Execution Misalignment](https://doi.org/10.1109/IROS58592.2024.10802284) | 2023-07-01 | IROS 2024 | RQ2: Fine-Tuning; Prompt Engineering | LLM, VLM | — | 157 |
| [GenSim2: Scaling Robot Data Generation with Multi-modal and Reasoning LLMs](https://proceedings.mlr.press/v270/hua25a.html) | 2024-10-04 | CoRL 2024 | RQ1: Test Scenario Generation<br>RQ2: Other Techniques; Prompt Engineering | LLM, MLLM | [🌐 Project](https://proceedings.mlr.press/v270/hua25a.html) | 109 |
| [GenSim: Generating Robotic Simulation Tasks via Large Language Models](https://openreview.net/forum?id=OI3RoHoWAN) | 2023-10-02 | ICLR 2024 | RQ1: Test Scenario Generation<br>RQ2: Fine-Tuning; Other Techniques; Prompt Engineering; Retrieval-Augmented Generation<br>RQ3: Hallucination Handling | GPT-4, Llama | [🌐 Project](https://liruiw.github.io/gensim) | 246 |
| [Indoor and Outdoor 3D Scene Graph Generation Via Language-Enabled Spatial Ontologies](https://doi.org/10.1109/LRA.2024.3384084) | 2023-12-18 | IEEE RA-L | RQ2: Other Techniques | LLM | — | 65 |
| [Recover: A Neuro-Symbolic Framework for Failure Detection and Recovery](https://doi.org/10.1109/IROS58592.2024.10801853) | 2024-03-31 | IROS 2024 | RQ1: Test Repair<br>RQ2: Other Techniques<br>RQ3: Hallucination Handling | LLM | [🌐 Project](https://recover-ontothor.github.io) | 29 |
| [SocRATES: Towards Automated Scenario-based Testing of Social Navigation Algorithms](https://doi.org/10.48550/arXiv.2412.19595) | 2024-12-27 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | — | 1 |
| [REFLECT: Summarizing Robot Experiences for Failure Explanation and Correction](https://proceedings.mlr.press/v229/liu23g.html) | 2023 | CoRL 2023 | RQ1: Fault Localization and Diagnosis; Test Repair<br>RQ2: Prompt Engineering | — | [🌐 Project](https://proceedings.mlr.press/v229/liu23g.html) | — |

</details>

<details>
<summary><strong>🔀 Cross-domain (2)</strong></summary>

| Paper | Date | Venue | RQ families | Models / family | Code / Hardware | Citations |
|:---|:---:|:---|:---|:---|:---|---:|
| [Exploring Critical Testing Scenarios for Decision-Making Policies: An LLM Approach](https://doi.org/10.48550/arXiv.2412.06684) | 2024-12-09 | arXiv | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering | LLM | — | 0 |
| [Test Suite Augmentation using Language Models -Applying RAG to Improve Robustness Verification](https://hal.science/hal-04615832) | 2024 | ERTS2024 | RQ1: Test Scenario Generation<br>RQ2: Prompt Engineering; Retrieval-Augmented Generation | — | [🌐 Project](https://hal.science/hal-04615832) | — |

</details>

<!-- END GENERATED CATALOG -->

[⬆ back to top](#-table-of-contents)
