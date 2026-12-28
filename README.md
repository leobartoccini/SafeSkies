# SafeSkies

**An autonomous camera system that detects, tracks and locates unmanned hot-air balloons.**

> **Em português:** o SafeSkies usa câmeras e inteligência artificial para detectar balões não tripulados, seguir o balão e calcular sua posição. O objetivo é avisar parques e aeroportos antes que um balão cause um incêndio ou um acidente.

[Project page, video and poster (FEBRACE 2026)](https://virtual.febrace.org.br/2026/EXA/10062/)

## Why

More than 100,000 unmanned hot-air balloons are released in Brazil every year (CENIPA, cited by DECEA, 2023), although the practice is illegal. They carry an open flame, start wildfires and are not detected by radar. Today, authorities mostly depend on people seeing a balloon and reporting it.

## How it works

1. **Detection:** a YOLO model finds balloons, birds and airplanes in the camera feed. Slicing Aided Hyper Inference (SAHI) helps with small, distant targets.
2. **Tracking:** two cameras sit on 3D-printed pan-tilt mounts. A PID controller moves the servos to keep the target centered.
3. **Position:** the system triangulates the balloon's position from the distance between the cameras and their pan and tilt angles.
4. **Alerts:** an automatic Telegram message reports the detection, position and distances.
5. **Trajectory (in testing):** wind data and observed movement are used to estimate where the balloon will go. The Lyapunov exponent estimates how long that prediction stays reliable.

## Results

This repository holds two generations of the detection model. **The current one is the YOLOv10s.** The files in `model_training/` belong to the first model and are kept for reference.

| | First model (Nov 2024) | Current model (Sep 2025) |
|---|---|---|
| Architecture | YOLOv8s | YOLOv10s |
| Classes | Balloon | Balloon, bird, airplane |
| Images after augmentation | 4,961 | 6,073 |
| Precision (validation) | 86% | **94%** |
| Recall (validation) | 82% | **92%** |
| mAP@0.5 (validation) | 88% | **96%** |
| Weights | `model_training/training_results/weights/best.pt` | `working_directory/best.pt` |

The validation figures above are the ones saved inside each weights file. On its separate test set, the first model reached 86% precision and 85% recall (`model_training/test_results/metrics.txt`).

Other results:

- Estimated detection radius of about 2 km for a 20-meter balloon, using the pinhole camera model. This has not been measured in the field yet.
- Real-time tracking of other objects in controlled lab tests.
- Estimated hardware cost of $417 for the second prototype.

## Repository guide

| Folder | Contents |
|---|---|
| `model_training/` | Dataset, training code and results of the first model (YOLOv8s) |
| `video_inference/` | Detection on recorded videos and on a live camera |
| `relevant_parameters_calculation/` | Triangulation equations |
| `initial_prototype/` | First tracking prototype (Python and Arduino) |
| `working_directory/` | Current model weights, two-camera tracking code, alerts, Jetson code and experiments |
| `detection_tests/` | Tests of the current model on photos and videos, with and without SAHI |
| `servo_triangulation_test_code.ipynb` | Tracking and triangulation together, with angle corrections for each camera |
| `triangulation_code.py` | Triangulation as a standalone script |
| `Research Report - *.pdf` | Research report on the first model, in English and Portuguese |

The tracking notebooks follow a ball by default, because that is the target used in the lab. To track balloons, load `best.pt` and change `DESIRED_CLASSES` to `["balloon"]`.

Telegram alerts read the bot token and chat ID from the environment variables `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID`. Google Drive uploads need your own `credentials.json`.

### Second prototype (NVIDIA Jetson Orin Nano and two IMX477 cameras)

The code is in `working_directory/` and is still being tested:

- `testing-jetson-code.ipynb`: detection, tracking, triangulation and alerts with both cameras. Run all cells, then call `main()`.
- `yolo-basic-jetson-code.py`: checks both cameras with a YOLO model.
- `arduino-basic-jetson-code.py`: checks that the Jetson can move the servos through the Arduino.
- `safeskies_jetson.py`: checks one servo connected directly to the Jetson.

## Status and next steps

**Done**

- [x] Balloon detection in images and video
- [x] Two-camera tracking with pan-tilt mounts
- [x] Position by triangulation and automatic alerts
- [x] Second prototype on an embedded GPU

**Next**

- [ ] Field tests at Jaraguá State Park, São Paulo, planned for February 2027
- [ ] Measure triangulation error at different distances
- [ ] Put the cameras farther apart, with one Jetson per camera sharing timestamped angles
- [ ] Add encoders for more accurate camera angles
- [ ] Retrain the model with images collected on site
- [ ] Validate the trajectory prediction
- [ ] Send alerts with a photo of the balloon and a live location page
- [ ] Integrate with drones that could extinguish a balloon's burner in flight, in work with the University of São Paulo

## Recognition

- 4th place Grand Award in Embedded Systems and 4th place ACM Special Award, Regeneron ISEF 2026
- 1st place in Exact and Earth Sciences and São Paulo State Highlight, FEBRACE 2026
- Finalist, FEBRACE 2027
- Finalist, GENIUS Olympiad 2025
- Published in *Revista InCiência*

## Team

- **Leonardo Paschoal Bartoccini**, author and current lead
- **Lara Megda Schusterschitz**, co-author until January 2026
- **Advisors:** Prof. Rodrigo Assirati Dias and Prof. Wayner de Souza Klën, Colégio Dante Alighieri
- **Mentor:** Lucas Meyer, Microsoft

Developed in the Scientific Apprenticeship Program at Colégio Dante Alighieri, São Paulo, Brazil.

Contact: <leobartoccini1@gmail.com>
