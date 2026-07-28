# 🖱️ Virtual Mouse using OpenCV & MediaPipe

## Overview

The **Virtual Mouse** is a computer vision project that enables users to control their computer without a physical mouse. Using a webcam, the system tracks hand movements in real time with **OpenCV** and **MediaPipe Hands**, allowing users to move the cursor and perform mouse actions through simple hand gestures.

The application maps the index finger's position to the screen for smooth cursor movement, while different thumb-to-finger gestures trigger actions such as **left click**, **right click**, and **taking screenshots**. Cursor smoothing and gesture delay mechanisms help provide accurate and stable control while reducing unintended actions.

## Features

* 🎥 Real-time hand tracking using a webcam
* 🖱️ Move the mouse cursor with the index finger
* 👆 Left-click using a thumb + index finger gesture
* 👉 Right-click using a thumb + middle finger gesture
* 📸 Capture screenshots using a thumb + ring finger gesture
* ✨ Smooth cursor movement with interpolation and motion smoothing
* 🖐️ Visual display of hand landmarks and finger tracking
* ⏱️ Gesture cooldown to prevent accidental repeated clicks
* 💾 Automatically saves screenshots with sequential filenames
* ❌ Press **Q** to exit the application

## Technologies Used

* Python
* OpenCV
* MediaPipe
* NumPy
* PyAutoGUI
* Math
* Time

## How It Works

1. The webcam continuously captures live video frames.
2. MediaPipe detects a single hand and identifies its 21 landmarks.
3. The position of the index finger is mapped from camera coordinates to the computer screen.
4. Cursor movement is smoothed using interpolation to reduce jitter.
5. The distances between the thumb and the index, middle, and ring fingers are continuously calculated.
6. Different gestures trigger different actions:

   * **Thumb + Index Finger** → Left Mouse Click
   * **Thumb + Middle Finger** → Right Mouse Click
   * **Thumb + Ring Finger** → Capture and save a screenshot
7. A cooldown timer prevents multiple actions from being triggered unintentionally.

## Project Structure

```text
Virtual-Mouse/
│── virtual_mouse.py
│── requirements.txt
│── README.md
│── screenshots/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/code-with-SKS/Virtual-Mouse.git
```

Move into the project directory:

```bash
cd Virtual-Mouse
```

Install the required dependencies:

```bash
pip install opencv-python mediapipe pyautogui numpy
```

Run the project:

```bash
python virtual_mouse.py
```

## Gesture Controls

| Gesture               | Action             |
| --------------------- | ------------------ |
| Move Index Finger     | Move Mouse Cursor  |
| Thumb + Index Finger  | Left Click         |
| Thumb + Middle Finger | Right Click        |
| Thumb + Ring Finger   | Capture Screenshot |
| Press **Q**           | Exit Application   |

## Requirements

* Python 3.10 or later
* Webcam
* Windows, Linux, or macOS
* Required Python libraries:

  * OpenCV
  * MediaPipe
  * NumPy
  * PyAutoGUI

## Future Improvements

* Mouse scrolling using finger gestures
* Drag-and-drop functionality
* Double-click gesture
* Volume and brightness control
* Multi-hand gesture recognition
* Customizable gesture sensitivity
* Gesture-based keyboard shortcuts
* AI-powered gesture customization

## Applications

* Touch-free computer interaction
* Accessibility for users with limited mobility
* Smart classrooms and presentations
* Gesture-controlled kiosks
* Computer vision and AI learning projects
* Human-computer interaction research

## Author

**Saransh Kumar Singh**

If you found this project useful, consider giving it a ⭐ on GitHub.
