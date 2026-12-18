# Hard Hat Detection Using YOLOv8

An object detection project built using **YOLOv8** to identify helmets, heads, and people in construction environments.

The project explores how Computer Vision and deep learning can be applied to construction safety monitoring through object detection, model evaluation, and real-time video processing.

## Project Objectives

- Train a YOLOv8 object detection model using pretrained weights.
- Convert Pascal VOC XML annotations into YOLO format.
- Prepare training, validation, and testing datasets.
- Evaluate model performance using object detection metrics.
- Perform predictions on unseen images.
- Process videos with bounding-box annotations.
- Implement real-time webcam detection using OpenCV.

## Dataset

**Source:** [Hard Hat Detection Dataset – Kaggle](https://www.kaggle.com/datasets/andrewmvd/hard-hat-detection)

The dataset contains construction-related images with Pascal VOC XML annotations.

The model detects three object classes:

- **Helmet:** Safety helmets worn by workers.
- **Head:** Human heads.
- **Person:** People in construction environments.

The original annotations were converted from Pascal VOC XML format into YOLO format to prepare the dataset for training.

## Technologies and Libraries

- **Programming:** Python
- **Object Detection:** YOLOv8, Ultralytics
- **Deep Learning:** PyTorch
- **Computer Vision:** OpenCV
- **Data Processing:** NumPy, Pandas
- **Visualization:** Matplotlib
- **Development:** Google Colab, Visual Studio Code

## Project Workflow

### 1. Dataset Preparation

- Download and inspect the dataset.
- Explore images and annotations.
- Validate bounding-box annotations.
- Convert Pascal VOC XML annotations into YOLO format.
- Split the dataset into training, validation, and testing sets.

### 2. Model Training

The project uses the YOLOv8 Nano (YOLOv8n) architecture with pretrained weights for transfer learning.

**Model Configuration**

| Parameter | Value |
|---|---|
| Architecture | YOLOv8n |
| Image Size | 640 × 640 |
| Epochs | 30 |
| Batch Size | 16 |
| Confidence Threshold | 0.25 |
| Classes | 3 |
| Pretrained Weights | Yes |

Training was performed using Google Colab.

### 3. Model Evaluation

The model was evaluated on a separate test dataset containing:

- **500 test images**
- **2,566 object instances**

Evaluation metrics include:

- Precision
- Recall
- mAP@50
- mAP@50-95
- Confusion Matrix

### Test Results

| Metric | Result |
|---|---:|
| Precision | 92.92% |
| Recall | 59.06% |
| mAP@50 | 61.65% |
| mAP@50-95 | 40.39% |

These results represent the overall model performance across the three detection classes.

**Performance Analysis:**

The model demonstrates stronger detection performance for helmets and heads than for people. The person class remains a significant limitation and requires further improvement.

### 4. Detection Demonstrations

The trained model supports three detection modes.

**Image Detection**

- Detect objects in individual images.
- Display predicted classes and bounding boxes.
- Support predictions on unseen images.

**Video Detection**

- Process uploaded videos frame by frame.
- Detect objects throughout the video.
- Generate annotated video output with bounding boxes and class labels.

**Real-Time Webcam Detection**

- Capture live video using OpenCV.
- Run YOLOv8 predictions on webcam frames.
- Display detected objects and confidence scores in real time.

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

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Engineer-ZainabTaleb/Hard-Hat-Detection-YOLOv8.git
```

### 2. Navigate to the Project Directory

```bash
cd Hard-Hat-Detection-YOLOv8
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Webcam Detection

Make sure `best.pt` is available in the project directory.

Run:

```bash
python webcam_detection.py
```

Press **Q** to stop webcam detection.

**Note:** The training notebook requires the dataset and its configuration files. The trained weights are provided separately for inference.

## Limitations

- The model detects the original dataset classes but does not directly classify workers as compliant or non-compliant.
- Detecting a head does not necessarily indicate whether a worker is wearing a helmet.
- The person class has significantly weaker detection performance than the other classes.
- Detection accuracy depends on image quality, lighting, camera angles, and object visibility.
- Further testing is required before considering deployment in real construction environments.

## Future Improvements

- Improve person detection through additional data and training experiments.
- Investigate class imbalance and missed detections.
- Experiment with different YOLO architectures and training configurations.
- Develop a dedicated helmet compliance classification system.
- Integrate real-time safety alerts.
- Evaluate the model on additional construction-site datasets.

## Author

**Zainab Taleb**

- [GitHub](https://github.com/Engineer-ZainabTaleb)
- [LinkedIn](https://linkedin.com/in/zainab-taleb22/)
