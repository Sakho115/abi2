# 🤟 Sign Language to Speech Conversion

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://python.org)
[![Mediapipe](https://img.shields.io/badge/Mediapipe-0.10.14-green?logo=google&logoColor=white)](https://google.github.io/mediapipe/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.10-red?logo=opencv&logoColor=white)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An intelligent, real-time desktop application designed to bridge the communication gap for individuals who use sign language. This system captures webcam input, translates American Sign Language (ASL) gestures into text in real time, forms complete words and sentences, and speaks them aloud.

---

## 👤 Developer Profile
This project was designed, developed, and maintained by:
*   **Abinaya B** — *Lead Developer & Machine Learning Engineer*

---

## 🎯 Key Features

*   **Real-Time Hand Tracking**: Extracts 21 hand landmarks using Google's **MediaPipe Hands** framework.
*   **Intelligent Word & Sentence Formation**: Detects special gestures for **spaces** and **periods** to auto-segment words and construct coherent sentences.
*   **Text-to-Speech (TTS) Integration**: Translates written gestures into natural spoken audio dynamically in a thread-safe background loop.
*   **Predictive Stabilization**: Employs a temporal stabilization window to prevent letter flickering and ensure highly accurate classification.
*   **Intuitive GUI**: A polished, responsive dark-themed **Tkinter** interface showing live video feed, active character, word, and sentence buffers.

---

## ⚙️ How It Works

1.  **Feature Extraction**: MediaPipe converts webcam frames into a structured vector of 21 hand joints (42 coordinates).
2.  **Normalization**: Coordinates are translation-normalized relative to the bounding box origin to remain position-invariant.
3.  **Classification**: A pre-trained **Random Forest Classifier** evaluates the vector against 38 classes (A–Z, 0–9, space, and full stop).
4.  **Speech Synthesis**: The system speaks completed words and full sentences using `pyttsx3` through an isolated background thread queue.

---

## 🚀 Getting Started

### Prerequisites
*   Python 3.8 or higher
*   A working webcam

### Quick Start (Linux / macOS)
The project includes a startup script that automatically configures a Python virtual environment, installs all required libraries, and runs the application:

```bash
./run.sh
```

### Manual Setup
If you prefer to configure the environment manually:

1.  **Create and activate a virtual environment**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
2.  **Install requirements**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the main script**:
    ```bash
    python main.py
    ```

---

## 📂 Custom Model Training

If you want to train your own custom gesture classifier:

1.  **Collect Images**:
    Run `collectImgs.py` to capture training frames for each gesture class via your webcam.
2.  **Extract Dataset**:
    Run `createDataset.py` to process the raw images with MediaPipe and extract normalized landmark files (`data.pickle`).
3.  **Train Classifier**:
    Run `trainClassifier.py` to fit the Random Forest Classifier. This will output a fresh `model.p` binary, which the GUI will automatically load.

---

## 📄 License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
