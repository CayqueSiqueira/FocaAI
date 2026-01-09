import time
from database import save_attention_data_to_db

class AttentionService:
    def __init__(self, interval, camera_id):
        self.last_saved = time.time()
        self.interval = interval
        self.camera_id = camera_id

        # snapshot do último frame válido
        self.last_people = 0
        self.last_attentive = 0

    def add_snapshot(self, people_count, attentive_count):
        # proteção lógica
        if attentive_count > people_count:
            attentive_count = people_count

        self.last_people = people_count
        self.last_attentive = attentive_count

    def try_save(self):
        now = time.time()
        if now - self.last_saved >= self.interval:
            save_attention_data_to_db(
                self.last_people,
                self.last_attentive,
                self.camera_id
            )
            self.last_saved = now
