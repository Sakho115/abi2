# ==========================================================
# Sign Language to Text and Speech Conversion System
# Designed & Developed by: Abinaya B
# ==========================================================
import pickle
import cv2
import mediapipe as mp
import numpy as np
import pyttsx3
import tkinter as tk
from tkinter import StringVar, Label, Button, Frame, messagebox
from PIL import Image, ImageTk
import threading
import queue
import time
import warnings
warnings.filterwarnings("ignore", category=UserWarning)

print("===========================================")
print("  Sign Language to Text and Speech Conversion")
print("  System Initialization...")
print("  Designed & Developed by Abinaya B")
print("===========================================")

model_dict = pickle.load(open('./model.p', 'rb'))
model = model_dict['model']

# Mediapipe setup
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision import HandLandmarksConnections

base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.5
)
detector = vision.HandLandmarker.create_from_options(options)

mp_drawing = vision.drawing_utils
mp_drawing_styles = vision.drawing_styles
HAND_CONNECTIONS = HandLandmarksConnections.HAND_CONNECTIONS

# Text-to-Speech setup
speech_queue = queue.Queue()

# label mapping
labels_dict = {
    0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E', 5: 'F', 6: 'G', 7: 'H', 8: 'I', 9: 'J', 10: 'K', 11: 'L', 12: 'M',
    13: 'N', 14: 'O', 15: 'P', 16: 'Q', 17: 'R', 18: 'S', 19: 'T', 20: 'U', 21: 'V', 22: 'W', 23: 'X', 24: 'Y',
    25: 'Z', 26: '0', 27: '1', 28: '2', 29: '3', 30: '4', 31: '5', 32: '6', 33: '7', 34: '8', 35: '9',
    36: ' ',
    37: '.'
}
expected_features = 42

# Initialize buffers and history
stabilization_buffer = []
stable_char = None
word_buffer = ""
sentence = ""
last_registered_char = None
no_hand_counter = 0

def tts_worker():
    try:
        engine = pyttsx3.init()
    except Exception as e:
        print(f"Error initializing TTS engine: {e}")
        return
    while True:
        text = speech_queue.get()
        if text is None:
            break
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"TTS speaking error: {e}")
        speech_queue.task_done()

# Start background TTS worker thread
threading.Thread(target=tts_worker, daemon=True).start()

# Speak text in a thread-safe manner
def speak_text(text):
    if text and text.strip():
        speech_queue.put(text)


# GUI Setup
root = tk.Tk()
root.title("Sign Language to Speech Conversion")
root.geometry("1300x650")  # Adjusted window size for additional button
root.configure(bg="#2c2f33")  # Dark theme
root.resizable(False, False)  # Disable resizing

# Variables for GUI
current_alphabet = StringVar(value="N/A")
current_word = StringVar(value="N/A")
current_sentence = StringVar(value="N/A")
is_paused = StringVar(value="False")

# Title
title_label = Label(root, text="Sign Language to Speech Conversion", font=("Arial", 28, "bold"), fg="#ffffff", bg="#2c2f33")
title_label.grid(row=0, column=0, columnspan=2, pady=10)

# Layout Frames
video_frame = Frame(root, bg="#2c2f33", bd=5, relief="solid", width=500, height=400)  # Reduced camera feed size
video_frame.grid(row=1, column=0, rowspan=3, padx=20, pady=20)
video_frame.grid_propagate(False)  # Prevent resizing

content_frame = Frame(root, bg="#2c2f33")
content_frame.grid(row=1, column=1, sticky="n", padx=(20, 40), pady=(60, 20))  # Added right-side margin

button_frame = Frame(root, bg="#2c2f33")
button_frame.grid(row=3, column=1, pady=(10, 20),padx=(10, 20), sticky="n")  # Adjusted to fit the new button

# Video feed
video_label = tk.Label(video_frame)
video_label.pack(expand=True)

# Labels
Label(content_frame, text="Current Alphabet:", font=("Arial", 20), fg="#ffffff", bg="#2c2f33").pack(anchor="w", pady=(0, 10))
Label(content_frame, textvariable=current_alphabet, font=("Arial", 24, "bold"), fg="#1abc9c", bg="#2c2f33").pack(anchor="center")

Label(content_frame, text="Current Word:", font=("Arial", 20), fg="#ffffff", bg="#2c2f33").pack(anchor="w", pady=(20, 10))
Label(content_frame, textvariable=current_word, font=("Arial", 20), fg="#f39c12", bg="#2c2f33", wraplength=500, justify="left").pack(anchor="center")

Label(content_frame, text="Current Sentence:", font=("Arial", 20), fg="#ffffff", bg="#2c2f33").pack(anchor="w", pady=(20, 10))
Label(content_frame, textvariable=current_sentence, font=("Arial", 20), fg="#9b59b6", bg="#2c2f33", wraplength=500, justify="left").pack(anchor="center")

def reset_sentence():
    global word_buffer, sentence
    word_buffer = ""
    sentence = ""
    current_word.set("N/A")
    current_sentence.set("N/A")
    current_alphabet.set("N/A")  # Clear current alphabet display

def toggle_pause():
    if is_paused.get() == "False":
        is_paused.set("True")
        pause_button.config(text="Play")
    else:
        is_paused.set("False")
        pause_button.config(text="Pause")

# Buttons
Button(button_frame, text="Reset Sentence", font=("Arial", 16), command=reset_sentence, bg="#e74c3c", fg="#ffffff", relief="flat", height=2, width=14).grid(row=0, column=0, padx=10)  # Increased padding
pause_button = Button(button_frame, text="Pause", font=("Arial", 16), command=toggle_pause, bg="#3498db", fg="#ffffff", relief="flat", height=2, width=12)
pause_button.grid(row=0, column=1, padx=10)  # Consistent padding
speak_button = Button(button_frame, text="Speak Sentence", font=("Arial", 16), command=lambda: speak_text(current_sentence.get()), bg="#27ae60", fg="#ffffff", relief="flat", height=2, width=14)
speak_button.grid(row=0, column=2, padx=10)  # Added new button with proper spacing

# Footer Label
footer_label = Label(root, text="Designed & Developed by Abinaya B | Version 1.0", font=("Arial", 11, "italic"), fg="#72767d", bg="#2c2f33")
footer_label.grid(row=4, column=0, columnspan=2, pady=(15, 0))

# Easter Egg Setup
def show_easter_egg(event=None):
    messagebox.showinfo(
        "About Developer",
        "🤟 Sign Language to Speech Converter v1.0\n\n"
        "This project was designed, trained, and built by Abinaya B.\n\n"
        "Features:\n"
        "- Real-time landmark tracking via MediaPipe\n"
        "- Random Forest gesture prediction\n"
        "- Thread-safe queue-based TTS synthesis\n\n"
        "Double-click Title / Ctrl+Shift+A Easter Egg Triggered."
    )

title_label.bind("<Double-Button-1>", show_easter_egg)
root.bind("<Control-Shift-A>", show_easter_egg)
root.bind("<Control-Shift-a>", show_easter_egg)

# Video Capture
cap = cv2.VideoCapture(0)

# Set camera feed size
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 400)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 300)

# Variables for stabilization timing
last_registered_time = time.time()
registration_delay = 1.5  # Minimum delay (in seconds) before registering the same character again

def process_frame():
    global stabilization_buffer, stable_char, word_buffer, sentence, last_registered_time
    global last_registered_char, no_hand_counter

    ret, frame = cap.read()
    if not ret:
        root.after(10, process_frame)
        return

    if is_paused.get() == "True":
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(img)
        img_tk = ImageTk.PhotoImage(image=img)
        video_label.imgtk = img_tk
        video_label.configure(image=img_tk)
        root.after(10, process_frame)
        return

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
    results = detector.detect(mp_image)

    if results.hand_landmarks:
        no_hand_counter = 0  # Reset counter since hand is detected
        hand_landmarks = results.hand_landmarks[0]
        data_aux = []
        x_ = []
        y_ = []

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

        # Ensure valid data
        if len(data_aux) < expected_features:
            data_aux.extend([0] * (expected_features - len(data_aux)))
        elif len(data_aux) > expected_features:
            data_aux = data_aux[:expected_features]

        # Predict gesture
        prediction = model.predict([np.asarray(data_aux)])
        predicted_character = labels_dict[int(prediction[0])]

        # Stabilization logic
        stabilization_buffer.append(predicted_character)
        if len(stabilization_buffer) > 30:  # Buffer size for 1 second
            stabilization_buffer.pop(0)

        if stabilization_buffer.count(predicted_character) > 25:  # Stabilization threshold
            # Register immediately if character changed.
            # If same character, enforce registration delay (1.5s).
            current_time = time.time()
            if (predicted_character != last_registered_char) or (current_time - last_registered_time > registration_delay):
                stable_char = predicted_character
                last_registered_char = predicted_character
                last_registered_time = current_time  # Update last registered time
                current_alphabet.set(stable_char)

                # Handle word and sentence formation
                if stable_char == ' ':
                    if word_buffer.strip():  # Speak word only if not empty
                        speak_text(word_buffer)
                        sentence += word_buffer + " "
                        current_sentence.set(sentence.strip())
                    word_buffer = ""
                    current_word.set("N/A")
                elif stable_char == '.':
                    if word_buffer.strip():  # Speak word before adding to sentence
                        speak_text(word_buffer)
                        sentence += word_buffer + "."
                        current_sentence.set(sentence.strip())
                    word_buffer = ""
                    current_word.set("N/A")
                else:
                    word_buffer += stable_char
                    current_word.set(word_buffer)

        # Draw landmarks and bounding box
        mp_drawing.draw_landmarks(frame, hand_landmarks, HAND_CONNECTIONS,
                                  mp_drawing_styles.get_default_hand_landmarks_style(),
                                  mp_drawing_styles.get_default_hand_connections_style())
    else:
        # Increment no-hand counter when no hands are detected
        no_hand_counter += 1
        if no_hand_counter > 15:  # ~0.5s of no hand
            stabilization_buffer.clear()
            last_registered_char = None
            current_alphabet.set("N/A")

    # Draw alphabet on the video feed
    cv2.putText(frame, f"Alphabet: {current_alphabet.get()}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)  # Yellow color

    # Update video feed in GUI
    img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    img = Image.fromarray(img)
    img_tk = ImageTk.PhotoImage(image=img)
    video_label.imgtk = img_tk
    video_label.configure(image=img_tk)

    root.after(10, process_frame)


# Start processing frames
process_frame()
root.mainloop()
