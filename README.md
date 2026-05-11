# AI Real-Time Posture Detection System

A real-time AI-based posture detection system built using Python, OpenCV, and MediaPipe.

## Features
- Real-time webcam posture detection
- Human pose estimation
- Neck angle analysis
- Good/Bad posture classification
- Voice alerts for posture correction
- Real-time visual feedback

## Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- pyttsx3

## How It Works
The system uses MediaPipe Pose estimation to detect body landmarks from webcam input. It calculates neck posture angles and determines whether the user's sitting posture is good or bad. If bad posture is detected continuously, the assistant gives voice feedback.

## Future Improvements
- Posture analytics dashboard
- Background desktop app
- Advanced AI posture classification
- Daily posture tracking

## Run Locally

Install dependencies:

```bash
pip install opencv-python mediapipe numpy pyttsx3