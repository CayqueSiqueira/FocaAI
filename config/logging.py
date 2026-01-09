import logging
import os

class ConsoleFilter(logging.Filter):
    def filter(self, record):
        if record.levelno in (logging.ERROR, logging.WARNING):
            return True
        if record.levelno == logging.INFO and any(
            k in record.getMessage().lower() for k in ("conexão", "salvos")
        ):
            return True
        return False


def setup_logging():
    level = os.getenv("LOG_LEVEL", "INFO").upper()

    # garante que a pasta logs existe
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    log_file = os.path.join(log_dir, "foca_ai.log")

    logging.basicConfig(
        level=getattr(logging, level, logging.INFO),
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
    )

    for h in logging.getLogger().handlers:
        if isinstance(h, logging.StreamHandler):
            h.addFilter(ConsoleFilter())
