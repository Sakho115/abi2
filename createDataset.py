# ==========================================================
# Sign Language Dataset Creation Script
# Developed by: Abinaya B
# ==========================================================
import os
import pickle

import mediapipe as mp
import cv2

print("===========================================")
print("  ASL Dataset Extraction & Preprocessing Tool")
print("  Developed by: Abinaya B")
print("===========================================")
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Mediapipe setup
base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.3
)
detector = vision.HandLandmarker.create_from_options(options)

DATA_DIR = './data'
EXPECTED_FEATURES = 42  # Expected number of features (21 landmarks × 2 coordinates)

data = []
labels = []

for dir_ in os.listdir(DATA_DIR):
    for img_path in os.listdir(os.path.join(DATA_DIR, dir_)):
        data_aux = []

        x_ = []
        y_ = []

        # Read image
        img = cv2.imread(os.path.join(DATA_DIR, dir_, img_path))
        if img is None:
            continue
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)

        # Process image with Mediapipe Hands
        results = detector.detect(mp_image)
        if results.hand_landmarks:
            hand_landmarks = results.hand_landmarks[0]
            for i in range(len(hand_landmarks)):
                x = hand_landmarks[i].x
                y = hand_landmarks[i].y

                x_.append(x)
                y_.append(y)

            for i in range(len(hand_landmarks)):
                x = hand_landmarks[i].x
                y = hand_landmarks[i].y
                data_aux.append(x - min(x_))
                data_aux.append(y - min(y_))

            # Check if data is complete before appending
            if len(data_aux) == EXPECTED_FEATURES:
                data.append(data_aux)
                labels.append(dir_)
            else:
                print(f"Skipped image {img_path} in {dir_}: incomplete data with {len(data_aux)} features.")

# Save the dataset as a pickle file
with open('data.pickle', 'wb') as f:
    pickle.dump({'data': data, 'labels': labels}, f)

print(f"Dataset saved. Total samples: {len(data)}")
