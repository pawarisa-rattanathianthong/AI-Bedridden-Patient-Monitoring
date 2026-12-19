# System Architecture

## 1. Machine Learning Pipeline

```mermaid
flowchart TD
    A[Image Dataset] --> B[Image Preprocessing]
    B --> C[MediaPipe Pose Estimation]
    C --> D[Landmark Feature Extraction]
    D --> E[Dataset Preparation]
    E --> F[Train and Test Split]
    F --> G[Machine Learning Training]
    G --> H[Model Evaluation]
    H --> I[Saved Models]
```

### Machine Learning Models

- Decision Tree
- Random Forest
- Support Vector Machine
- Artificial Neural Network

The research experiments involved 10 dataset variations and
13 model configurations, resulting in 130 trained models.

## 2. Real-Time Detection Pipeline

```mermaid
flowchart TD
    A[Camera or Video Input] --> B[OpenCV]
    B --> C[MediaPipe Pose Estimation]
    C --> D[Landmark Extraction]
    D --> E[Saved Machine Learning Model]
    E --> F[Posture Classification]
    F --> G[Prediction Smoothing]
    G --> H[Posture Monitoring]
    H --> I[Duration Tracking]
    H --> J[Repositioning Counter]
    I --> K[Alert System]
```

### Posture Classes

- Supine
- Left Lateral
- Right Lateral

## 3. Web Application Architecture

```mermaid
flowchart LR
    A[Camera] --> B[Python Detection Module]
    B --> C[Monitoring Module]
    B --> D[Flask Backend]
    C --> D
    D --> E[REST API]
    D --> F[Video Streaming]
    E --> G[Web Dashboard]
    F --> G
```

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming | Python |
| Computer Vision | OpenCV, MediaPipe, YOLOv8 |
| Machine Learning | scikit-learn |
| Data Processing | NumPy, Pandas |
| Model Serialization | Joblib |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Visualization | Matplotlib, Chart.js |
| Version Control | Git, GitHub |

## 5. Research Privacy

Participant datasets, identifiable images, videos, and restricted
research artifacts are not included in this repository.

## 6. Research Prototype

This system is an academic research prototype and has not been
clinically validated for patient care.
