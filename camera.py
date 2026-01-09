import cv2
import os
import logging
import time

def mask_rtsp_url(rtsp_url):
    """Mascara a URL RTSP para logs."""
    return "camera_tapo_c500"

def open_video_source(source, max_retries=5, retry_delay=2, initial_timeout=2):
    """Abre a fonte de vídeo: arquivo local ou RTSP com tentativas de reconexão."""
    if os.path.isfile(source):  # Se for um arquivo local
        cap = cv2.VideoCapture(source)
        if cap.isOpened():
            logging.info(f"Arquivo de vídeo aberto: {source}")
            return cap
        else:
            logging.error(f"Falha ao abrir o arquivo de vídeo: {source}")
            return None
    else:  # Se for RTSP (câmera)
        camera_id = mask_rtsp_url(source)
        os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = f"stimeout;{initial_timeout*1000000}|rtsp_transport;tcp|reorder_queue_size;0"
        for attempt in range(max_retries):
            cap = cv2.VideoCapture(source, cv2.CAP_FFMPEG)
            if cap.isOpened():
                cap.set(cv2.CAP_PROP_BUFFERSIZE, 0)
                logging.info(f"Conectado à câmera: {camera_id}")
                return cap
            logging.warning(f"Tentativa {attempt+1}/{max_retries} falhou para {camera_id}. Reintentando em {retry_delay} segundos...")
            time.sleep(retry_delay)
        logging.error(f"Falha ao abrir a câmera {camera_id} após {max_retries} tentativas. Continuando a tentar...")
        return None