import numpy as np

class FaceTracker:
    def __init__(self):
        self.faces = {}
        self.next_internal_id = 0

    def update(self, detections, frame_shape):
        """Atualiza o rastreamento de rostos."""
        current_centers = []
        for i, (xmin, ymin, xmax, ymax) in enumerate(detections):
            center = ((xmin + xmax) / 2, (ymin + ymax) / 2)
            current_centers.append((center, (xmin, ymin, xmax, ymax)))

        new_faces = {}
        matched_ids = set()

        for center, bbox in current_centers:
            matched_id = None
            min_dist = float('inf')
            for fid, (prev_center, frame_counter, attentive, _) in self.faces.items():
                if fid in matched_ids:
                    continue
                dist = np.sqrt((center[0] - prev_center[0])**2 + (center[1] - prev_center[1])**2)
                if dist < 100 and dist < min_dist:
                    min_dist = dist
                    matched_id = fid

            if matched_id is None:
                matched_id = self.next_internal_id
                self.next_internal_id += 1
                new_faces[matched_id] = (center, 0, True, bbox)
            else:
                new_faces[matched_id] = (center, self.faces[matched_id][1], self.faces[matched_id][2], bbox)
            matched_ids.add(matched_id)

        self.faces = new_faces
        dynamic_ids = {fid: i + 1 for i, fid in enumerate(sorted(self.faces.keys()))}
        return dynamic_ids, self.faces