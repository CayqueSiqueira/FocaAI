import cv2
import numpy as np

def estimate_pitch(face_roi, model, input_name, w, h):
    data = cv2.resize(face_roi, (w, h))
    data = data.transpose((2, 0, 1)).reshape(1, 3, h, w).astype(np.float32)
    result = model.infer_new_request({input_name: data})
    return result["angle_p_fc"][0][0]
