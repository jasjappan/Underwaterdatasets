# Underwater Robotics & Vision Datasets

A curated index of public underwater datasets for **Visual-Inertial Odometry (VIO) / SLAM**, **3D Reconstruction / Gaussian Splatting**, and **Vision-Language / Open-Vocabulary / VLA** models.

---

## 1. Underwater VIO & SLAM Datasets

| Dataset | Platform | Cameras & Sensors | Trajectory / Ground Truth | Where to Get It |
| :--- | :--- | :--- | :--- | :--- |
| **NTNU Multi-Camera VI** | BlueROV2 Heavy (*Ariel*) | 5× mono cameras + IMU (Alphasense Core), barometer, rangefinder, thruster PWM | MoCap & ReAqROVIO reference trajectories (`.tum`), ROS bags / MCAP | [Hugging Face (`ntnu-arl/underwater-datasets`)](https://huggingface.co/datasets/ntnu-arl/underwater-datasets) |
| **AFRL Stereo VI (SVIn2)** | Diver rig & Aqua2 AUV | Stereo cameras, IMU, depth/pressure, profiling sonar | Scale-corrected COLMAP trajectories (ROS1 & ROS2 bags) | [Hugging Face (`afrl-uw/stereo-vi-underwater-dataset`)](https://huggingface.co/datasets/afrl-uw/stereo-vi-underwater-dataset) |
| **SubPipe** | LAUV (OceanScan) | 2 downward cameras (RGB + mono), side-scan sonar, INS, DVL | 6-DOF pose/trajectory from INS + DVL Kalman filter | [GitHub (`remaro-network/SubPipe-dataset`)](https://github.com/remaro-network/SubPipe-dataset) / Zenodo |
| **FLSea** | Underwater rig | Forward-looking stereo & camera+IMU (FLSea-VI) | Offline photogrammetry (Metashape) poses & depth maps | [FLSea / ArXiv (`2302.12972`)](https://arxiv.org/abs/2302.12972) |
| **SOLAQUA** | BlueROV2 | Mono/stereo cameras, multibeam sonar, DVL, USBL, IMU | DVL + USBL + IMU navigation logs (ROS bags) | SINTEF Ocean / [`awesome_slam_dataset_downloaders`](https://github.com/olayasturias/awesome_slam_dataset_downloaders) |
| **AQUALOC** | ROV (Dumbo) | Mono/stereo camera, IMU, pressure/depth, sonar | USBL / COLMAP reference trajectories | LIRMM / [`awesome_slam_dataset_downloaders`](https://github.com/olayasturias/awesome_slam_dataset_downloaders) |
| **Underwater Caves** | Sparus AUV | Downward camera, 2× MSIS sonar, DVL, 2× IMU, depth | Raw DVL + IMU + depth logs (no external MoCap GT) | [CIRS / UdG](https://cirs.udg.edu/caves-dataset/) |

### Synthetic Multi-Camera Underwater Datasets

| Dataset | Simulator | Cameras & Sensors | Trajectory / Ground Truth | Where to Get It |
| :--- | :--- | :--- | :--- | :--- |
| **MIMIR-UW** | AirSim | 3 cameras (forward stereo pair + downward camera), IMU, depth, segmentation | Exact high-frequency SE(3) polynomial trajectories | Paper / Project Page |
| **VAROS** | Blender / Cycles | Multi-camera / multi-sensor ROV rig with realistic water scattering & absorption | Exact camera poses & pipeline-following trajectories | NTNU / Paper |

---

## 2. Underwater VLM, VLA & Open-Vocabulary Datasets

| Dataset | Task / Modality | Scale & Contents | Where to Get It |
| :--- | :--- | :--- | :--- |
| **UWBench** | VLM Instruction Tuning & VQA | 15K high-res underwater images, 15K+ referring expressions, 124K+ QA pairs | Hugging Face (`da1018/UWBench`) |
| **Nautilus** | VLM Visual Instruction Tuning | Large-scale underwater image-level scene understanding dataset | arXiv (2025) |
| **AquaVLM** | Mobile VLM / Situational Awareness | Auto-generated underwater diver conversation dataset | arXiv (2025) |
| **UVLM** | Video-Language Understanding | Underwater video-language benchmark covering turbidity, lighting, marine life | arXiv (2025) |
| **AquaticCLIP** | Vision-Language Alignment (CLIP) | ~2M underwater image-text pairs from heterogeneous sources | arXiv (2025) |
| **AquaOV255 / UOVSBench** | Open-Vocabulary Segmentation | 20K+ images across 255 underwater categories | GitHub / Paper (2025–2026) |
| **USIM** | Underwater VLA (Robotics) | 905K+ frames across 2,275 BlueROV2 trajectories with language instructions | Hugging Face / Paper (2025–2026) |
| **FathomNet** | Marine Object Detection | Expert-annotated marine imagery (MBARI) | [Hugging Face (`FathomNet`)](https://huggingface.co/FathomNet) |
| **SUIM** | Semantic Segmentation | Natural underwater scenes (divers, wrecks, reefs, robots, vertebrates) | [GitHub (`IRVLab/SUIM`)](https://github.com/IRVLab/SUIM) / Hugging Face (`SatwikKambham/suim`) |

---

## 3. Useful Aggregators & Downloaders

* [`olayasturias/awesome_slam_dataset_downloaders`](https://github.com/olayasturias/awesome_slam_dataset_downloaders) — Automated download scripts for AQUALOC, SubPipe, SOLAQUA, and EiffelTower.
* [`youngguncho/awesome-slam-datasets`](https://github.com/youngguncho/awesome-slam-datasets) — Indexed catalog of underwater AUV/ROV SLAM datasets.
* [`Voxel51/NTNU-Underwater-Multicam`](https://huggingface.co/datasets/Voxel51/NTNU-Underwater-Multicam) — FiftyOne-packaged mirror of the NTNU multi-camera dataset for visualization and filtering.
