# Hard Hat Detection Using YOLOv8

## Project Overview

This project implements an object detection system using **YOLOv8** to identify safety-related objects in construction environments.

The model detects three classes:

- **Helmet:** Detects safety helmets worn by workers.
- **Head:** Detects human heads.
- **Person:** Detects people in the scene.

The project demonstrates how computer vision can support safety monitoring in construction and industrial environments.

## Project Objectives

- Train a YOLOv8 object detection model.
- Prepare and convert Pascal VOC annotations into YOLO format.
- Evaluate the trained model using object detection metrics.
- Perform predictions on unseen images.
- Detect objects in uploaded videos.
- Implement real-time webcam detection using OpenCV.

## Dataset

**Source:** [Hard Hat Detection Dataset – Kaggle](https://www.kaggle.com/datasets/andrewmvd/hard-hat-detection)

The dataset contains images of construction workers with Pascal VOC XML annotations.

The original object classes are:

- helmet
- head
- person

The annotations were converted into YOLO format for model training.

## Technologies and Libraries

- Python
- YOLOv8
- Ultralytics
- PyTorch
- OpenCV
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Google Colab
- Visual Studio Code

## Project Workflow

1. Dataset acquisition and exploration.
2. Image and annotation inspection.
3. Pascal VOC to YOLO annotation conversion.
4. Dataset splitting into training, validation, and testing sets.
5. YOLOv8 model training.
6. Model evaluation.
7. Image prediction.
8. Video detection.
9. Real-time webcam detection.

### Model Configuration

The project uses the YOLOv8 Nano (YOLOv8n) architecture with pretrained weights for transfer learning.

| Parameter | Configuration |
|---|---|
| Model | YOLOv8n |
| Image size | 640 × 640 |
| Configured epochs | 30 |
| Batch size | 16 |
| Confidence threshold | 0.25 |
| Number of classes | 3 (`helmet`, `head`, `person`) |
| Pretrained weights | Enabled |

**Note:** The training configuration specified 30 epochs.
## Model Evaluation

The trained model is evaluated using:

- Precision
- Recall
- mAP@50
- mAP@50-95
- Confusion Matrix

### Test Results

The model was evaluated on 500 test images containing 2,566 object instances.

| Metric | Result |
|---|---:|
| Precision | 92.92% |
| Recall | 59.06% |
| mAP@50 | 61.65% |
| mAP@50-95 | 40.39% |

## Detection Demonstrations

The trained model supports three detection modes:

### 1. Image Detection
Detects helmets, heads, and people in individual images or multiple images.

### 2. Video Detection
Processes uploaded videos frame by frame and generates an annotated video with bounding boxes and class labels.

### 3. Real-Time Webcam Detection
Uses OpenCV to capture live webcam frames and display YOLO predictions in real time.

## Project Structure

```text
Hard_Hat_Detection/
│
├── hard_hat_detection.ipynb
├── webcam_detection.py
├── best.pt
├── requirements.txt
├── README.md
└── .gitignore
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Hard-Hat-Detection-YOLOv8
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run webcam detection

Make sure `best.pt` is in the project folder, then run:

```bash
python webcam_detection.py
```

Press **Q** to stop webcam detection.

## Limitations

- The model detects the dataset's original classes and does not directly classify workers as compliant or non-compliant.
- Detecting a head does not necessarily mean that a worker is not wearing a helmet.
- Detection performance depends on image quality, lighting, camera angle, and object visibility.
- The model requires further testing in real construction environments before practical safety deployment.

## Future Improvements

- Improve detection accuracy with additional training data.
- Explore more robust detection architectures.
- Develop a dedicated helmet compliance classification system.
- Integrate real-time safety alerts.


