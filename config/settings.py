import os
from dotenv import load_dotenv

load_dotenv()

DISABLE_GUI = os.getenv("DISABLE_GUI", "false").lower() == "true"
FRAME_RESOLUTION = tuple(map(int, os.getenv("FRAME_RESOLUTION", "1280,720").split(',')))

VIDEO_FILE_PATH = os.getenv("VIDEO_FILE_PATH")
RTSP_URL = os.getenv("RTSP_URL")

LOOKING_DOWN_PITCH_THRESHOLD = float(os.getenv("LOOKING_DOWN_PITCH_THRESHOLD", 20))
CONSEC_FRAMES = int(os.getenv("CONSEC_FRAMES", 5))
FRAME_TIMEOUT = int(os.getenv("FRAME_TIMEOUT", 2))
SAVE_INTERVAL = int(os.getenv("SAVE_INTERVAL", 60))
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.6))
MAX_FACES = int(os.getenv("MAX_FACES", 5))
CAMERA_ID = int(os.getenv("CAMERA_ID", 3))
