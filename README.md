# Finger Counter

Real-time finger counting using your webcam with OpenCV + MediaPipe.

## Features

- Detects up to 2 hands
- Draws hand landmarks on video
- Shows total extended fingers on screen
- Press `q` to quit

## Requirements

- Python 3.9-3.11 (recommended)
- Webcam/camera connected
- Windows/macOS/Linux

## Setup

1. Clone or download this project.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment.

```bash
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python finger_counter.py
```

When the app opens:
- Show your hand to the camera.
- The window displays:
  - `Total Fingers`
  - `Hands`
- Press `q` to exit.

## Project Structure

- `finger_counter.py`: Main application
- `requirements.txt`: Python dependencies
- `README.md`: Project guide

## Troubleshooting

- Camera not opening:
  - Close other apps using the webcam and run again.
- Module not found:
  - Make sure the virtual environment is activated, then reinstall with `pip install -r requirements.txt`.
- Permission denied (camera):
  - Allow camera access in your OS privacy settings.
