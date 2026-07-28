# 🖱️ Virtual Mouse using OpenCV & MediaPipe

## Overview

The **Virtual Mouse** is a computer vision project that allows users to control their computer's mouse pointer using hand gestures instead of a physical mouse. The system uses a webcam to detect and track hand movements in real time with the help of **OpenCV** and **MediaPipe Hands**. By moving the index finger, the cursor moves across the screen, and bringing the thumb close to the index finger performs a mouse click.

This project demonstrates how computer vision and hand tracking can be used to create a simple human-computer interaction system without requiring any additional hardware.

## Features

* 🎥 Real-time hand tracking using a webcam
* 🖐️ Detects a single hand with high accuracy
* 🖱️ Controls the mouse cursor using the index finger
* 👆 Performs left-click when the thumb and index finger come close together
* ✨ Smooth cursor movement using interpolation and movement smoothing
* 📍 Displays hand landmarks and finger positions on the camera feed
* ❌ Press **Q** to exit the application

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* PyAutoGUI
* Math Module

## How It Works

1. The webcam captures live video frames.
2. MediaPipe detects the hand and identifies 21 hand landmarks.
3. The position of the index finger is mapped from camera coordinates to the screen resolution.
4. Cursor movement is smoothed to reduce jitter and provide a natural experience.
5. The distance between the thumb and index finger is continuously calculated.
6. When the distance becomes smaller than the predefined threshold, a left mouse click is triggered.

## Project Structure

```
Virtual-Mouse/
│── virtual_mouse.py
│── requirements.txt
│── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Virtual-Mouse.git
```

Navigate to the project folder:

```bash
cd Virtual-Mouse
```

Install the required libraries:

```bash
pip install opencv-python mediapipe pyautogui numpy
```

Run the project:

```bash
python virtual_mouse.py
```

## Controls

| Gesture                       | Action            |
| ----------------------------- | ----------------- |
| Move Index Finger             | Move Mouse Cursor |
| Thumb + Index Finger Together | Left Click        |
| Press **Q**                   | Exit Application  |

## Future Improvements

* Right-click gesture
* Double-click gesture
* Drag and drop support
* Scroll using finger gestures
* Multi-hand gesture recognition
* Custom gesture controls
* Gesture sensitivity adjustment
* Voice command integration

## Applications

* Touch-free computer interaction
* Accessibility for users with limited mobility
* Smart classrooms
* Interactive presentations
* Gesture-based control systems
* Computer vision learning projects

## Author

**Saransh Kumar Singh**

If you found this project helpful, consider giving it a ⭐ on GitHub.
