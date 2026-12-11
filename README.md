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

## 3. Underwater Sonar Datasets

### Forward-Looking Sonar (FLS / MFLS)

| Dataset | Sonar / Platform | Contents & Task | Where to Get It |
| :--- | :--- | :--- | :--- |
| **ARACATI (2014 / 2017)** | Teledyne BlueView P900-130 on Seabotix ROV | Acoustic images + DGPS, compass, USBL trajectories (SLAM, registration, place recognition) | Paper / GitHub |
| **UATD** | Tritech Gemini 1200ik (MFLS) | 9,000+ images, bounding boxes across 10 target classes (cubes, cylinders, tyres, etc.) | [GitHub (`cabinx/UATD_dataset`)](https://github.com/cabinx/UATD_dataset) / Kaggle |
| **MFLS2oT** | Multibeam FLS | 50 videos, 15,000+ frames for single-object tracking | [GitHub (`phan1007/MFLS2oT`)](https://github.com/phan1007/MFLS2oT) |
| **Marine Debris FLS** | ARIS Explorer 3000 (Nessie AUV / tank) | Thousands of grayscale FLS images with pixel-level segmentation masks for marine debris | Paper / Heriot-Watt |
| **Oculus FLS Detection & Segmentation** | Oculus M1200d | Object detection & segmentation (victims, boats, planes) in PASCAL VOC format | [Detection](https://github.com/XingYZhu/Forward-looking-Sonar-Detection-Dataset) / [Segmentation](https://github.com/XingYZhu/Forward-looking-Sonar-Segmentation-Dataset) |
| **Mines & Debris FLS** | FLS sonograms | 11 underwater mine & debris classes in YOLO format | GitHub / Kaggle |

### Synthetic Aperture Sonar (SAS)

| Dataset | Sonar / Platform | Contents & Task | Where to Get It |
| :--- | :--- | :--- | :--- |
| **SASSED** | High-frequency single-channel SAS (NSWC PCD) | Complex-valued `1001×1001` SAS snippets (HDF5) with hand-segmented seafloor masks (sand, mud, seagrass, rock, ripples) | Mendeley Data (*Synthetic Aperture Sonar Seabed Environment Dataset*) |
| **SCTD** *(SAS / SSS)* | Real-measured multi-frequency (e.g., 240 kHz, 450 kHz) | Thousands of target snippets (ships, aircraft, human targets) across varying seabed types & burial states | Paper / GitHub |

### Side-Scan Sonar (SSS)

| Dataset | Sonar / Platform | Contents & Task | Where to Get It |
| :--- | :--- | :--- | :--- |
| **DeeperSense Seafloor Scan** | Side-Scan Sonar | Hundreds of thousands of waterfall image patches for self-supervised pretraining & seafloor segmentation | Zenodo / [GitHub (`DeeperSense/deepersense-seafloorscan`)](https://github.com/DeeperSense/deepersense-seafloorscan) |
| **SeabedObjects-KLSG** | Side-Scan Sonar | Target recognition across shipwrecks, aircraft, mines, and seafloor textures | Paper / ResearchGate |
| **SubPipe** | Side-scan sonar + cameras + INS/DVL on LAUV | Pipeline inspection with side-scan sonar object detection + 6-DOF trajectory | [GitHub (`remaro-network/SubPipe-dataset`)](https://github.com/remaro-network/SubPipe-dataset) / Zenodo |
| **NNSSS** | Side-Scan Sonar (UTM-CSIC) | Multi-class seafloor segmentation (rock, sand, other) with sample real-world data | [GitHub (`aburguera/NNSSS`)](https://github.com/aburguera/NNSSS) |

### Multibeam Echosounder (MBES) & Mechanically Scanned (MSIS)

| Dataset | Sonar / Platform | Contents & Task | Where to Get It |
| :--- | :--- | :--- | :--- |
| **SOLAQUA** | Multibeam sonar + DVL + USBL + cameras on BlueROV2 | Aquaculture net-pen inspection trajectories in ROS bags | SINTEF Ocean / [`awesome_slam_dataset_downloaders`](https://github.com/olayasturias/awesome_slam_dataset_downloaders) |
| **Underwater Caves (Cala Viuda)** | 2× MSIS + DVL + IMU + camera on Sparus AUV | Confined cave SLAM trajectories (ROS bags) | [CIRS / UdG](https://cirs.udg.edu/caves-dataset/) |
| **INFOMAR / EU Open Data MBES** | Survey ship MBES | Large-scale public bathymetry & water-column datasets for 3D mapping / MBES-SLAM | EU Open Data Portal / INFOMAR |

---

## 4. Useful Aggregators & Downloaders

* [`remaro-network/OpenSonarDatasets`](https://github.com/remaro-network/OpenSonarDatasets) — Community-curated directory categorizing open-source FLS, SSS, SAS, and MBES datasets.
* [`olayasturias/awesome_slam_dataset_downloaders`](https://github.com/olayasturias/awesome_slam_dataset_downloaders) — Automated download scripts for AQUALOC, SubPipe, SOLAQUA, and EiffelTower.
* [`youngguncho/awesome-slam-datasets`](https://github.com/youngguncho/awesome-slam-datasets) — Indexed catalog of underwater AUV/ROV SLAM datasets.
* [`Voxel51/NTNU-Underwater-Multicam`](https://huggingface.co/datasets/Voxel51/NTNU-Underwater-Multicam) — FiftyOne-packaged mirror of the NTNU multi-camera dataset for visualization and filtering.
