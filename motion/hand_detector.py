import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks.python import BaseOptions, vision


_last_timestamp_ms = -1


def create_hand_detector():
    model = Path(__file__).resolve().parent.parent / "hand_landmarker.task"
    options = vision.HandLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=str(model)),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
    )
    return vision.HandLandmarker.create_from_options(options)


def detect_index_tip(detector, frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    global _last_timestamp_ms
    _last_timestamp_ms = max(time.monotonic_ns() // 1_000_000, _last_timestamp_ms + 1)
    result = detector.detect_for_video(image, _last_timestamp_ms)

    if not result.hand_landmarks:
        return None

    tip = result.hand_landmarks[0][8]  # 8번: 검지 끝
    return tip.x, tip.y