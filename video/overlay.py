import cv2

def draw_attention(frame, bbox, person_id, state):
    x1, y1, x2, y2 = bbox
    color = (0, 255, 0) if state == "ATENTO" else (0, 0, 255)

    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    cv2.putText(
        frame,
        f"ID {person_id}: {state}",
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        color,
        2,
    )
