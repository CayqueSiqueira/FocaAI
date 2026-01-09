import os
import logging
import time
from datetime import datetime

def connect_to_db(max_retries=3, retry_delay=10):
    """Conecta ao banco de dados com reintentos"""
    try:
        import psycopg2
        from psycopg2.extras import RealDictCursor
    except ImportError:
        logging.error("Módulo psycopg2 não instalado. Execute: pip install psycopg2-binary")
        return None

    # Configuração para PostgreSQL
    connection_string = {
        'host': os.getenv("PG_HOST", "localhost"),
        'port': int(os.getenv("PG_PORT", 5432)),
        'database': os.getenv("SQL_DATABASE"),
        'user': os.getenv("PG_USER"),
        'password': os.getenv("PG_PASSWORD")
    }
    for attempt in range(max_retries):
        try:
            conn = psycopg2.connect(**connection_string)
            conn.autocommit = True
            logging.debug("Conexão com PostgreSQL estabelecida.")
            return conn
        except Exception as err:
            logging.warning(f"Tentativa {attempt+1}/{max_retries} de conexão ao PostgreSQL falhou: {err}. Reintentando em {retry_delay} segundos...")
            time.sleep(retry_delay)
    
    logging.error(f"Falha ao conectar ao banco após todas as tentativas.")
    return None

def save_attention_data_to_db(max_pessoas, num_atentos, camera_id):
    conn = connect_to_db()
    if conn is None:
        logging.error(f"Não foi possível salvar dados da câmera {camera_id} devido a falha na conexão.")
        return

    try:
        hora = datetime.now()

        cursor = conn.cursor()
        query = """
            INSERT INTO "Dashboards"
            ("CameraId", "Hora", "Max_Pessoas", "Num_Atentos")
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (
            camera_id,
            hora,
            max_pessoas,
            num_atentos
        ))

        conn.commit()

        logging.info(
            f"Dados agregados da câmera {camera_id} salvos: "
            f"{max_pessoas} pessoas, {num_atentos} atentos."
        )

    except Exception as err:
        logging.error(f"Erro ao salvar dados agregados da câmera {camera_id}: {err}")
        raise
    finally:
        if conn:
            conn.close()
