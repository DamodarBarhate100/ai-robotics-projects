# TerraNode V1 — Proprioceptive Terrain Classification Baseline

**Project:** TerraNode — Proprioceptive Terrain Perception for Adaptive Robotic Mobility  
**Version:** V1  
**Status:** Functional Prototype — ML Pipeline Implemented; Mechanical and Hardware Refinement Ongoing  
**Platform:** 4WD Mobile Robot  
**Controller:** ESP32  
**Machine Learning:** Softmax Regression  
**Development Environment:** Python + Arduino IDE

---

## 1. Overview

TerraNode V1 is the first functional prototype of a 4WD robotic platform exploring proprioceptive terrain perception.

The objective is to investigate whether a mobile robot can identify terrain conditions using measurements of its own motion and motor load, without relying on a camera.

The prototype combines motion information from an **MPU6050 IMU** with motor-current measurements from an **INA219 current sensor**.

The model is trained in Python, its learned parameters are exported into a C++ header file, and the model is deployed on an **ESP32** for local inference without cloud dependency.

V1 establishes the initial terrain-perception and embedded-inference baseline for future TerraNode development.

<p align="center">
  <img src="Images/Rover%20Images/Class_grass.jpg"
       alt="TerraNode V1 Rover"
       width="600"
       height="600">
</p>

<p align="center">
  <em>TerraNode V1 during outdoor testing.</em>
</p>

---

## 2. Demonstration

**Watch the complete TerraNode V1 demonstration:**

[![TerraNode V1 — Proprioceptive Terrain Classification on ESP32](https://img.youtube.com/vi/Xmbyhz4SYuo/hqdefault.jpg)](https://www.youtube.com/watch?v=Xmbyhz4SYuo)

[Watch on YouTube](https://youtu.be/Xmbyhz4SYuo)

---

## 3. Project Objectives

The objectives of TerraNode V1 were to:

- Build a functional 4WD robotic prototype.
- Collect sensor data across different surface conditions.
- Extract meaningful features from IMU and motor-current measurements.
- Train a lightweight machine-learning model for terrain classification.
- Export trained model parameters into a C++ header file.
- Deploy and test the model on an ESP32.
- Establish an initial classification baseline for future development.

---

## 4. Hardware Components

| Component | Purpose |
|---|---|
| ESP32 | Microcontroller and on-device inference |
| MPU6050 IMU | Acceleration and angular-velocity measurements |
| INA219 | Motor-current measurement |
| 4WD acrylic chassis | Mobile robotic platform |
| Jumper wires | Prototype wiring and sensor connections |

The current version uses an acrylic 4WD kit with provisional jumper-wire connections. A custom CAD-designed chassis and integrated PCB are planned for future versions.

---

## 5. System Architecture

The TerraNode V1 pipeline connects physical sensor measurements to a machine-learning model deployed on the ESP32.

```text
              TerraNode V1 — Data & Inference Pipeline

       ┌──────────────────────┐
       │      MPU6050 IMU     │
       │ Acceleration + Gyro  │
       └──────────┬───────────┘
                  │
       ┌──────────▼───────────┐
       │   INA219 Current     │
       │      Sensing         │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │ Data Acquisition     │
       │ and Logging          │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │ Feature Extraction   │
       │                      │
       │ Acceleration stats   │
       │ Gyroscope stats      │
       │ Pitch angle          │
       │ Motor-current stats  │
       │ PWM                  │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │ Softmax Regression   │
       │ Offline Training     │
       │      (Python)        │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │ Export Model         │
       │ Parameters to C++    │
       │ Header (.h)          │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │        ESP32         │
       │   On-device Model    │
       │      Inference       │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │ Terrain Classification│
       └──────────────────────┘
```

---

## 6. Data Collection & Feature Engineering

The rover was profiled across five outdoor test conditions:

1. Smooth
2. Smooth Inclined
3. Grass
4. Rough
5. Gravel

Sensor measurements from the MPU6050 and INA219 were collected while operating the rover on these conditions.

The feature pipeline includes motion and load-related measurements such as:

- Acceleration statistics
- Gyroscope statistics
- Windowed Z-axis vibration
- Yaw-rate variability (Gyro Z standard deviation)
- Pitch angle
- Motor-current statistics
- PWM

### Motor-Current Observations

The recorded motor-current profile showed:

- Smooth terrain: approximately 1.4 A median current.
- Some higher-load and inclined conditions: approximately 1.7–1.8 A.

These are observations from the current prototype's experiments, rather than universal current values for individual terrain types.

---

## 7. Model Training & On-Device Deployment

TerraNode V1 uses a lightweight **Softmax Regression** model.

The development pipeline consists of:

1. Collecting and logging rover sensor measurements.
2. Extracting relevant features from the collected data.
3. Training the Softmax Regression classifier in Python.
4. Exporting trained model parameters into a standalone C++ header file (`.h`).
5. Integrating the exported model into ESP32 firmware.
6. Running and testing local terrain-classification inference on the ESP32.

### Model Inference Performance

The measured model inference time on the ESP32 is approximately:

**0.14–0.16 ms per prediction**

This measurement refers to model inference itself, not the complete sensor-acquisition-to-prediction pipeline.

The deployed model performs local inference without cloud dependency.

---

## 8. Results — Initial Evaluation

The rover was profiled across five test conditions. However, the initial quantitative confusion-matrix evaluation covers four terrain classes:

- Grass
- Gravel
- Rough
- Smooth

### Evaluation Summary

| Metric | Result |
|---|---:|
| Model | Softmax Regression |
| Evaluation classes | 4 |
| Test runs | 25 |
| Correct predictions | 22 / 25 |
| Classification accuracy | **88.0%** |
| Model inference time | **0.14–0.16 ms** |

### Misclassification Analysis

The three misclassifications were:

- 1 Gravel sample predicted as Rough.
- 2 Smooth samples predicted as Grass.

These initial results provide a baseline for future experimentation. Additional testing across more samples and operating conditions is required to evaluate generalization and improve classification reliability.

**Note:** Smooth Inclined was included in the five-condition profiling, but it is not included in the four-class confusion-matrix evaluation.

### 8.1 Terrain Feature Clusters
<p align="center">
  <img src="Images/visualizations/Terrain_Feature_Clusters.png"
       alt="TerraNode V1 Rover"
       width="600"
       height="600">
</p>

*Feature-space visualization showing terrain-related variation in Z-axis vibration and yaw-rate variability.*

### 8.2 Motor-Current Profile
<p align="center">
  <img src="Images/visualizations/02_Motor_Current_Profile.png"
       alt="TerraNode V1 Rover"
       width="600"
       height="600">
</p>

*Recorded motor-current profiles across the tested surface conditions.*

### 8.3 Confusion Matrix
<p align="center">
  <img src="Images/visualizations/05_Confusion_Matrix.png"
       alt="TerraNode V1 Rover"
       width="600"
       height="600">
</p>

*Initial four-class evaluation showing 88.0% accuracy across 25 test runs.*

---

## 9. Current Limitations

TerraNode V1 is a functional baseline prototype, not a finished robotic platform.

Current limitations include:

- The platform uses an acrylic 4WD kit rather than a custom CAD-designed chassis.
- The wiring arrangement is provisional.
- A custom integrated PCB has not yet been developed.
- Some vibration signatures overlap, particularly between Gravel and Rough conditions.
- Provisional wiring may introduce electrical noise, requiring cleaner integration and further validation.
- The current motor-control implementation uses open-loop PWM, with speed variation during operation.
- The current quantitative evaluation covers four classes and 25 test runs; broader evaluation is still required.

---

## 10. Planned Development

| Version | Development Focus |
|---|---|
| **V1.1** | Improved mechanical design, custom PCB and cleaner electronics integration |
| **V2** | Expanded terrain classification, wheel encoders and closed-loop motor control |
| **V3** | Terrain-aware adaptive mobility |

These are planned development objectives, not features completed in V1.

---


*TerraNode V1 establishes the initial proprioceptive terrain-perception and on-device inference baseline. Mechanical refinement, broader evaluation and adaptive mobility remain part of its future development.*
