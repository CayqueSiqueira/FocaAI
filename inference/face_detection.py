import cv2
import numpy as np

def detect_faces(frame, model, input_name, w, h, threshold, max_faces):
    data = cv2.resize(frame, (w, h))
    data = data.transpose((2, 0, 1)).reshape(1, 3, h, w).astype(np.float32)

    result = model.infer_new_request({input_name: data})
    detections = result[model.output(0)][0][0]

    faces = []
    for d in detections[:max_faces]:
        if d[2] > threshold:
            faces.append((
                int(d[3] * frame.shape[1]),
                int(d[4] * frame.shape[0]),
                int(d[5] * frame.shape[1]),
                int(d[6] * frame.shape[0]),
            ))
    return faces
