# CAPTCHA Breaker using YOLOv8 & Selenium

An automated image CAPTCHA solver developed for a Cybersecurity course project. This project demonstrates how a fine-tuned YOLOv8 Classification model can recognize CAPTCHA image tiles and solve image-based challenges automatically through Selenium browser automation.

> **Disclaimer**
>
> This project was developed **solely for educational and cybersecurity research purposes**. It is intended to study the limitations of image-based CAPTCHA systems and should **not** be used against real-world services without explicit authorization.

---

## Project Overview

Modern image CAPTCHAs rely on object recognition tasks to distinguish humans from bots. Recent advances in computer vision models such as YOLO have significantly improved automated image classification performance.

This project combines:

- **YOLOv8 Classification** for recognizing CAPTCHA image tiles
- **Selenium** for browser automation
- **Python** for integrating the complete pipeline

The system automatically:

1. Opens the CAPTCHA webpage.
2. Reads the requested object.
3. Captures screenshots of each image tile.
4. Classifies each tile using the trained YOLO model.
5. Clicks matching images.
6. Submits the CAPTCHA.
7. Repeats the process automatically.

---
## Dataset Link
 -https://www.kaggle.com/datasets/cry2003/google-recaptcha-v2-images
---

## Features

- Fine-tuned YOLOv8 Classification model
- Selenium-based browser automation
- Element Screenshot pipeline (required by the assignment)
- Automatic CAPTCHA solving
- 100% success rate over 5 consecutive rounds
- Complete training and evaluation pipeline

---

## Dataset

The model was trained using the **Google reCAPTCHA Dataset** provided for the course assignment.

Classes include:

- Bicycle
- Bridge
- Bus
- Car
- Chimney
- Crosswalk
- Hydrant
- Motorcycle
- Other
- Palm
- Stair
- Traffic Light

---

## Model

**Model:** YOLOv8s Classification

Training configuration:

| Parameter | Value |
|-----------|-------|
| Epochs | 10 |
| Image Size | 224 × 224 |
| Batch Size | 16 |
| Device | CPU |

Final performance:

| Metric | Score |
|---------|------:|
| Top-1 Accuracy | **86.57%** |
| Top-5 Accuracy | **99.36%** |

---

## Project Structure

```text
.
├── dataset/
│   ├── train/
│   └── val/
│
├── website/
│   └── website.html
│
├── runs/
│   └── classify/
│       └── train/
│           ├── weights/
│           │   ├── best.pt
│           │   └── last.pt
│           ├── results.png
│           └── confusion_matrix.png
│
├── train.py
├── solver.py
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/captcha-breaker-yolov8.git
cd captcha-breaker-yolov8
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Training

Train the classification model:

```bash
python train.py
```

The trained model will be saved in:

```text
runs/classify/train/weights/best.pt
```

---

## Running the CAPTCHA Solver

```bash
python solver.py
```

The program will:

- Launch Chrome
- Load the local CAPTCHA webpage
- Predict every tile
- Click matching images
- Submit the answer
- Repeat automatically

---

## Results

Training Results:

- Train Loss steadily decreased.
- Validation Loss converged without significant overfitting.
- Final Top-1 Accuracy: **86.57%**
- Final Top-5 Accuracy: **99.36%**

Automation Results:

| Rounds | Successful | Failed |
|---------|-----------:|-------:|
| 5 | 5 | 0 |

Overall Success Rate:

**100%**

---

## Technologies Used

- Python
- YOLOv8 (Ultralytics)
- Selenium
- Pillow
- OpenCV
- ChromeDriver

---

## Future Improvements

- Train using YOLOv11 Classification
- Increase dataset size
- Apply data augmentation
- GPU training
- Ensemble learning
- Object Detection instead of Classification
- Support dynamic CAPTCHA layouts

---

## Educational Purpose

This repository demonstrates how advances in deep learning can impact traditional CAPTCHA systems. It also highlights why modern web security should combine image recognition challenges with behavioral analysis and adaptive verification mechanisms.

---

## License

This project is released for **educational and research purposes only**.
