# FocaAI

FocaAI é um sistema de monitoramento de atenção baseado em Inteligência Artificial, utilizando visão computacional para detectar se pessoas estão **atentas ou não** em tempo real.  \
O sistema opera com câmeras RTSP (ex.: Tapo C500)/processamento de videos locais, utiliza modelos OpenVINO para inferência e salva métricas agregadas em um banco PostgreSQL.

---

### Ambiente
- **Python**: 3.12.5
- **Sistema operacional**: Windows (testado)

### Dependências Python
numpy==2.2.6 \
opencv-python==4.11.0.86 \
openvino==2025.1.0 \
openvino-telemetry==2025.1.0 \
packaging==25.0 \
pyodbc==5.2.0 \
psycopg2-binary==2.9.9 \
python-dotenv==1.1.0 

### Modelos OpenVINO:
face-detection-retail-0004 (detecção de rostos, otimizado para ambientes internos multi-pessoa) \
head-pose-estimation-adas-0001 (estimação da pose da cabeça) 

### Configuração
Clone o repositório:

primeira versão (compatível com diferentes bancos de dados)
```bash
git clone https://github.com/pegadalg/FocaAI.git
```
segunda versão (compatível com postgreSQL / modularizado)
```bash
git clone https://github.com/CayqueSiqueira/FocaAI.git
cd FocaAI 
```
Crie um ambiente virtual:
```bash
python -m venv openvino_env
.\openvino_env\Scripts\Activate.ps1  # Windows
```
Instale as dependências:
```bash
pip install -r requirements.txt
```
Baixe os modelos OpenVINO:
```bash
omz_downloader --name face-detection-retail-0004 --precision FP16
omz_downloader --name head-pose-estimation-adas-0001 --precision FP16
```

Mova os arquivos baixados para 
```
models/intel/face-detection-retail-0004/FP16/
e
models/intel/head-pose-estimation-adas-0001/FP16/
```
Configure o arquivo .env (use env.example como base):
```
VIDEO_FILE_PATH=C:\dev\FocaAI\videos\video6full.mp4
RTSP_URL=rtsp://<usuario>:<senha>@<ip-da-camera>/stream2
FRAME_RESOLUTION=1280,720

LOOKING_DOWN_PITCH_THRESHOLD=20
CONSEC_FRAMES=5
FRAME_TIMEOUT=2
SAVE_INTERVAL=60
CONFIDENCE_THRESHOLD=0.5
MAX_FACES=30

DISABLE_GUI=false
LOG_LEVEL=INFO
CAMERA_ID=3

PG_HOST=localhost
PG_PORT=5432
PG_USER=postgres
PG_PASSWORD=your_password
SQL_DATABASE=Foca.Ai
```
### Configure o banco de dados:
PostgreSQL:
```bash
CREATE DATABASE "Foca.Ai";
\c Foca.Ai

CREATE TABLE IF NOT EXISTS public."Dashboards"
(
    "Id" integer NOT NULL GENERATED ALWAYS AS IDENTITY,
    "Hora" timestamp without time zone NOT NULL DEFAULT now(),
    "CameraId" integer NOT NULL,
    "Max_Pessoas" integer NOT NULL,
    "Num_Atentos" integer NOT NULL,
    CONSTRAINT "Dashboards_pkey" PRIMARY KEY ("Id")
);

CREATE INDEX idx_dashboards_hora_cameraid
ON public."Dashboards" ("Hora", "CameraId");
```

Certifique-se de que a porta 1433 está aberta (firewall) para SQL Server.

Execute localmente:
```bash
python main.py
```
"Q" encerra a aplicação



### Notas
O modelo face-detection-retail-0004 foi adotado para melhorar a detecção de rostos em salas de aula, especialmente para alunos na parte traseira.
Pressione q para encerrar a execução local com GUI.
Para suporte a PostgreSQL, instale psycopg2-binary: pip install psycopg2-binary


