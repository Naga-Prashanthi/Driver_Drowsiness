# Driver Drowsiness Detection System Using AI

A real-time driver drowsiness detection system built with Python, OpenCV, and Dlib. It tracks the driver's eyes using facial landmarks and calculates the Eye Aspect Ratio (EAR) to detect drowsiness. If the driver's eyes remain closed for more than 3 seconds, an alarm will sound to alert them.

## Features
- Real-time webcam video capture
- Eye tracking using Dlib's 68-point facial landmark model
- Drowsiness detection based on Eye Aspect Ratio (EAR)
- Real-time Blink counter
- Visual overlays for driver status, EAR value, and landmarks
- Audio alarm using built-in `winsound`

## Project Structure
- `main.py`: The entry point that captures video and handles the main application loop.
- `detector.py`: Contains the logic for facial landmark detection and EAR calculation.
- `alarm.py`: Handles the audio alarm in a separate background thread.
- `requirements.txt`: Required Python dependencies.
- `alarm.wav`: The sound file played when drowsiness is detected.

## Prerequisites
- Python 3.7+
- Windows/Linux/macOS
- A working webcam

## Installation

1. **Install Dependencies:**
   Open a terminal in this project folder and run:
   ```bash
   pip install -r requirements.txt
   ```

2. **Download the Dlib Model:**
   The application requires the Dlib facial landmark predictor model.
   - Download it from here: [shape_predictor_68_face_landmarks.dat.bz2](http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2)
   - Extract the `.bz2` archive.
   - Place the extracted `shape_predictor_68_face_landmarks.dat` file directly in this project folder.

## Usage

1. Start the system by running the main script:
   ```bash
   python main.py
   ```
2. The application will open a window showing your webcam feed.
3. If you close your eyes for more than 3 seconds (adjustable in code), the alarm will sound and a visual warning message will be displayed.
4. Press the **'q'** key on your keyboard to exit the application gracefully.
