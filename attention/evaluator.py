def evaluate_attention(pitch, frame_counter, threshold, consec_frames):
    if pitch > threshold:
        frame_counter += 1
        if frame_counter >= consec_frames:
            return "NÃO ATENTO", frame_counter, False
    else:
        return "ATENTO", 0, True

    return "ATENTO", frame_counter, True
