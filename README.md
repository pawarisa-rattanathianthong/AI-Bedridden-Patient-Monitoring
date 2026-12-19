# AI-Based Bedridden Patient Repositioning Detection System

## Project Overview

An AI-based monitoring system designed to detect bedridden patient 
postures and repositioning events using computer vision, human pose 
estimation, machine learning, and on-device processing.

This project was developed as a senior project in Computer Science, 
Faculty of Science, Silpakorn University.

## Objectives

- Detect and classify bedridden patient postures.
- Monitor patient repositioning in real time.
- Compare different image preprocessing techniques and machine learning models.
- Develop a monitoring prototype using on-device processing.
- Support caregivers in monitoring patient repositioning.

## Main Features

- Real-time camera monitoring
- Human pose estimation
- Posture classification
- Repositioning detection
- Posture timeline visualization
- Repositioning counter
- Alert notification for prolonged inactivity

## Posture Classification

The system focuses on three primary lying positions:

- Supine Position
- Left Position
- Right Position

The prototype also represents transitions using a Reposition state.

## Technologies

- Python
- OpenCV
- MediaPipe Pose
- YOLOv8n
- Scikit-learn
- NumPy
- Pandas
- Matplotlib
- Flask
- HTML
- CSS
- JavaScript

## Machine Learning Models

- Decision Tree
- Random Forest
- Support Vector Machine (SVM)
- Artificial Neural Network (ANN)

The research compared 13 model configurations across 10 dataset 
variations, resulting in 130 trained models.

## Research Workflow

1. Data collection and image selection
2. Image preprocessing
3. Human pose estimation
4. Landmark extraction
5. Dataset preparation
6. Machine learning model training
7. Model evaluation
8. Real-time monitoring prototype development

## Achievement

- Participant in the 28th National Software Contest (NSC 2026)
- Western Region, University Level
- Health, Disability, and Elderly Care Software Category
- Project ID: 28P13W01466
- Research development grant: 2,000 THB
- Role: Team Leader

## Research Status

Additional evaluation on held-out volunteers is planned as part of 
ongoing research development.

## Privacy and Ethical Considerations

Volunteer images, videos, personal information, and restricted 
research datasets are not publicly distributed.

This repository serves as a project portfolio and research overview.

## Disclaimer

This system is an academic research prototype, not a clinically 
validated medical device.

## Developer

Pawarisa Rattanathianthong

Computer Science, Silpakorn University

## System Architecture

For more information about the machine learning pipeline
and application architecture, see:

[System Architecture](docs/architecture.md)

## Installation Guide

### Prerequisites

- Python
- Git
- Webcam or video input
- Compatible trained machine learning model

### 1. Clone the Repository

```bash
git clone https://github.com/pawarisa-rattanathianthong/AI-Bedridden-Patient-Monitoring.git

cd AI-Bedridden-Patient-Monitoring
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Dependency compatibility has not yet been verified in a clean
environment. A compatible environment is required to load
the original trained model.

### 4. Prepare the Trained Model

Place the authorized trained model in:

```text
models/Original_RF_200.pkl
```

Research datasets and trained model files are not publicly
distributed due to research privacy and publication considerations.

Only load trusted model files.

### 5. Run the Application

From the repository root:

```bash
python app/app.py
```

### 6. Open the Dashboard

```text
http://127.0.0.1:1000
```

## Project Status

Academic research prototype.

- Image preprocessing
- Human pose estimation
- Machine learning classification
- Real-time posture monitoring
- Web-based monitoring dashboard

This prototype is not intended for clinical use without
further validation.

## System Screenshots

Screenshots from the original research prototype.

### Monitoring Dashboard

![Monitoring Dashboard](docs/images/dashboard.jpeg)

### Human Pose Estimation

![Human Pose Estimation](docs/images/pose_estimation.jpeg)

### Real-Time Posture Timeline

![Posture Timeline](docs/images/posture_timeline.jpeg)

### Posture Duration and Repositioning Monitoring

![Posture Monitoring](docs/images/posture_monitoring.jpeg)

### Alert System

![Alert System](docs/images/alert_system.jpeg)

## Research and Competition

### National Software Contest (NSC 2026)

- 28th National Software Contest
- Region: Western Thailand
- Level: University
- Category: Software for Health, People with Disabilities, and Older Adults
- Project ID: 28P13W01466
- Role: Team Leader
- Achievement: Passed the proposal selection round
- Project funding: 2,000 THB
