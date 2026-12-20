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
- Posture duration tracking
- Repositioning counter
- Repositioning history
- Alert notification for prolonged periods without repositioning

## Posture Classification

The system focuses on three primary lying positions:

- Supine Position
- Left Position
- Right Position

The monitoring prototype also represents posture transitions using
a Reposition state. This state is not an additional trained posture class.

## Technologies

### Programming and Web Development

- Python
- Flask
- HTML
- CSS
- JavaScript

### Computer Vision and Machine Learning

- OpenCV
- MediaPipe Pose
- YOLOv8n
- Scikit-learn

### Data Processing and Visualization

- NumPy
- Pandas
- Matplotlib

## Machine Learning Models

- Decision Tree
- Random Forest
- Support Vector Machine (SVM)
- Artificial Neural Network (ANN)

The research compared 13 model configurations across 10 dataset
variations, resulting in a total of 130 trained models.

## Research Workflow

1. Data collection and image selection
2. Image preprocessing
3. Human pose estimation
4. Landmark extraction
5. Dataset preparation
6. Machine learning model training
7. Model evaluation
8. Real-time monitoring prototype development

## System Architecture

For more information about the machine learning pipeline
and application architecture, see:

[System Architecture](docs/architecture.md)

## System Screenshots

The following screenshots were captured from a self-demonstration
of the original research prototype.

### Monitoring Dashboard

![Monitoring Dashboard](docs/images/dashboard(2).jpeg)


![Monitoring Dashboard](docs/images/dashboard.jpeg)

Real-time camera monitoring and posture timeline visualization.

### Real-Time Posture Timeline

![Posture Timeline](docs/images/posture_timeline.jpeg)

Visualization of detected posture states over time.

### Posture Duration and Repositioning Monitoring

![Posture Monitoring](docs/images/posture_monitoring.jpeg)

Monitoring of the current posture, posture duration,
repositioning count, and posture history.

### Patient Alert System

![Alert System](docs/images/alert_system.jpeg)

Automated alert displayed when the configured
repositioning time threshold is reached.

## Application Demonstration

[Watch Demo Video](docs/demo/bedridden-monitoring-demo.mp4)

The demonstration illustrates:

- Real-time posture monitoring
- Posture timeline visualization
- Posture duration tracking
- Repositioning history
- Automated alerts

The video has been edited to protect the privacy of other
individuals and uses a shortened alert interval for demonstration purposes.

## Research and Competition

### National Software Contest (NSC 2026)

- Competition: 28th National Software Contest
- Region: Western Thailand
- Level: University
- Category: Software for Health, People with Disabilities, and Older Adults
- Project ID: 28P13W01466
- Role: Team Leader
- Achievement: Passed the proposal selection round
- Project Development Grant: 2,000 THB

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

Additional evaluation on held-out volunteers is planned as part
of ongoing research development.

## Privacy and Ethical Considerations

To protect participant privacy, restricted research datasets,
volunteer images, videos, and personal information are excluded
from the intended public distribution of this project.

The demonstration media uses self-demonstration footage
and has been edited for privacy.

This repository serves as a project portfolio
and academic research overview.

## Disclaimer

This system is an academic research prototype,
not a clinically validated medical device.

It is not intended to replace professional medical judgment
or established patient care procedures.

## Developer

**Pawarisa Rattanathianthong**

Computer Science, Faculty of Science

Silpakorn University, Thailand

[GitHub Profile](https://github.com/pawarisa-rattanathianthong)
