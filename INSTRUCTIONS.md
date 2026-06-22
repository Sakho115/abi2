# 📖 Application Instructions & Guide

Welcome to the **Sign Language to Text and Speech Conversion System** designed and developed by **Abinaya B**. This guide provides step-by-step instructions on setting up, running, training, and troubleshooting the application.

---

## 📂 Project Structure

*   **`main.py`**: The primary application. It runs the Tkinter desktop GUI, processes live camera feed, extracts hand landmark coordinates, evaluates gestures, and speaks words/sentences.
*   **`run.sh`**: Automatic environment builder and launcher. Sets up `.venv`, verifies dependencies, and executes `main.py`.
*   **`collectImgs.py`**: Helper script to collect images of custom hand gestures.
*   **`createDataset.py`**: Helper script to extract hand coordinates from raw dataset images using MediaPipe.
*   **`trainClassifier.py`**: Helper script to train the Random Forest model on the extracted landmark data.
*   **`model.p`**: The serialized pre-trained machine learning model containing the classifier.

---

## 🚀 How to Run the Application

### Method 1: Automatic Quick Start (Recommended)
Simply execute the launcher script in your terminal. It detects your environment, updates pip, installs required libraries, and starts the system:

```bash
chmod +x run.sh  # Make sure it's executable (only needed once)
./run.sh
```

### Method 2: Manual Installation & Execution
If you prefer running it manually step-by-step:

1.  **Set up Virtual Environment**:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
2.  **Install Required Libraries**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Main Application**:
    ```bash
    python main.py
    ```

---

## 🎯 Supported Gestures (38 Classes)

The system is calibrated to recognize 38 distinct gestural classes:
*   **A–Z**: 26 letters of the American Sign Language alphabet.
*   **0–9**: 10 sign language digits.
*   **Space Gesture**: Inserts a space character, saves/speaks the currently formed word.
*   **Full Stop (Period) Gesture**: Inserts a period character `.`, saves/speaks the currently formed word, and updates the sentence buffer.

---

## 🎮 Interface Controls & Easter Eggs

### GUI Buttons:
*   **Reset Sentence** (Red): Clears the word and sentence memory buffers and resets the display.
*   **Pause / Play** (Blue): Toggles the real-time webcam feed and model prediction on/off.
*   **Speak Sentence** (Green): Manually speaks the entire accumulated sentence text aloud.

### Developer Easter Eggs:
To reveal the project's developer metadata:
*   **Mouse Shortcut**: Double-click on the top title text (*"Sign Language to Speech Conversion"*) in the GUI window.
*   **Keyboard Shortcut**: Press `Ctrl + Shift + A` anywhere inside the active application window.

---

## 🛠️ Custom Model Training Guide

To train your own classifier from scratch using your own hands:

1.  **Collect Custom Image Data**:
    *   Open `collectImgs.py` and set `number_of_classes` (default 38) and `dataset_size` (default 100 images per class).
    *   Run `python collectImgs.py`.
    *   Follow the console instructions. It will ask you to show the gesture to the camera and press `Q` to capture 100 samples per class.
2.  **Generate Features**:
    *   Run `python createDataset.py`.
    *   This parses raw dataset frames, extracts 2D hand landmark coordinates, shift-normalizes them, and dumps them into `data.pickle`.
3.  **Train and Save Model**:
    *   Run `python trainClassifier.py`.
    *   This fits a Random Forest Classifier on the extracted dataset and prints the cross-validation classification accuracy. It outputs a fresh `model.p` file.
    *   Restart `main.py` to use your new model automatically!

---

## ⚠️ Troubleshooting & Common Issues

### 1. Tkinter Library Missing (`ImportError: libtk8.6.so ...`)
Tkinter requires native system libraries.
*   **Arch Linux**: Install the `tk` package:
    ```bash
    sudo pacman -S tk
    ```
*   **Ubuntu / Debian**: Install the `python3-tk` package:
    ```bash
    sudo apt-get install python3-tk -y
    ```

### 2. Camera Fails to Open (`cv2.VideoCapture`)
If the camera feed is blank or errors out:
*   Ensure no other software (Zoom, Teams, Discord) is currently using your webcam.
*   Change the index in `main.py` (`cap = cv2.VideoCapture(0)`) to `1` or `2` if you have multiple cameras plugged in.

### 3. Text-to-Speech (TTS) Engine Errors
On Linux, `pyttsx3` requires the `espeak` library to operate:
```bash
# Ubuntu / Debian
sudo apt-get install espeak -y

# Arch Linux
sudo pacman -S espeak-ng
```

---
*Created with ♥ by Abinaya B*
