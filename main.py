import cv2
import time
import logging

from config.settings import *
from config.logging import setup_logging
from video.source import init_capture, read_frame
from inference.face_detection import detect_faces
from inference.head_pose import estimate_pitch
from attention.evaluator import evaluate_attention
from services.attention_service import AttentionService
from video.overlay import draw_attention

from tracker import FaceTracker
from models import load_models

setup_logging()

source = VIDEO_FILE_PATH or RTSP_URL
cap = init_capture(source, FRAME_RESOLUTION)

face_model, face_in, fh, fw, pose_model, pose_in, ph, pw = load_models("CPU")

tracker = FaceTracker()
service = AttentionService(SAVE_INTERVAL, CAMERA_ID)

logging.info("Aplicação iniciada com sucesso")

while True:
    cap, frame = read_frame(cap, source, FRAME_RESOLUTION)
    if frame is None:
        continue

    detections = detect_faces(
        frame, face_model, face_in, fw, fh,
        CONFIDENCE_THRESHOLD, MAX_FACES
    )

    ids, faces = tracker.update(detections, frame.shape)
    attention_batch = []

    for i, (x1, y1, x2, y2) in enumerate(detections):
        roi = frame[y1:y2, x1:x2]
        pitch = estimate_pitch(roi, pose_model, pose_in, pw, ph)

        fid = list(faces.keys())[i]
        counter = faces[fid][1]

        state, counter, attentive = evaluate_attention(
            pitch, counter,
            LOOKING_DOWN_PITCH_THRESHOLD,
            CONSEC_FRAMES
        )

        draw_attention(frame, (x1, y1, x2, y2), ids[fid], state)

        faces[fid] = (faces[fid][0], counter, attentive, (x1, y1, x2, y2))
        attention_batch.append((ids[fid], state))

    max_people = len(detections)

    attentive_people = sum(
        1 for (_, _, attentive, _) in faces.values()
        if attentive
    )
    
    service.add_snapshot(
        people_count=max_people,
        attentive_count=attentive_people
    )
    service.try_save()

    if not DISABLE_GUI:
        cv2.imshow("Foca.AI", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
