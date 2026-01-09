import cv2
import time
import logging
import os

def init_capture(source, resolution):
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        logging.error("Não foi possível abrir a fonte de vídeo")
        return None

    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, resolution[0])
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, resolution[1])

    logging.info("Fonte de vídeo inicializada")
    return cap

def read_frame(cap, source, resolution, timeout=2):
    start = time.time()

    while True:
        if not cap or not cap.isOpened():
            logging.warning("Fonte desconectada. Reabrindo...")
            cap = init_capture(source, resolution)
            time.sleep(1)

        ret, frame = cap.read()

        if ret:
            if (frame.shape[1], frame.shape[0]) != resolution:
                frame = cv2.resize(frame, resolution)
            return cap, frame

        if time.time() - start > timeout:
            if os.path.isfile(source):
                logging.info("Fim do vídeo. Reiniciando...")
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                start = time.time()
                continue

            logging.warning("Timeout de frame. Reconectando...")
            cap.release()
            cap = init_capture(source, resolution)
            start = time.time()
