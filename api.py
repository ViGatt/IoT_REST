from fastapi import FastAPI, BackgroundTasks
from dotenv import load_dotenv
load_dotenv()
from typing import List
from datetime import datetime
import logging
import uuid
from firebase_connector import FirebaseConnector
from tagoio_connector import send_to_tago_async
import pytz # LIB para teste de timezone, pode ser removida depois de usar o microcontrolador real, já que ele deve enviar a data formatada corretamente.

app = FastAPI(redirect_slashes=False)

# Inicializa o Firebase; se as credenciais não estiverem definidas, usa um fallback em memória
try:
    db = FirebaseConnector(
        database_url="https://navarro-iot-default-rtdb.firebaseio.com/",
        credentials_env="SERVICE_ACCOUNT_JSON",
    )
except Exception as exc:
    logging.warning("Falha ao inicializar Firebase: %s. Usando fallback em memória.", exc)

    class _InMemoryDB:
        def __init__(self):
            self._store: dict = {}

        def push(self, path: str, data: dict) -> str:
            key = str(uuid.uuid4())
            self._store.setdefault(path, {})[key] = data
            logging.info(f"[InMemoryDB] PUSH: {path}/{key}")
            return key

        def get_all(self, path: str) -> list[dict]:
            data = self._store.get(path) or {}
            if not data:
                return []
            return [{"_key": k, **v} for k, v in data.items()]

    db = _InMemoryDB()

@app.post("/dados")
async def receber_dados(dados: dict, background_tasks: BackgroundTasks):
    
    # Enviamos apenas os dados puros. O TagoIO colocará a data automaticamente!
    payload = {
        "endereco": dados.get("endereco"),
        "corrente": dados.get("corrente"),
        "dispositivo_id": dados.get("id")
    }

    # REATIVANDO O FIREBASE:
    chave = db.push("/registro", payload)
    
    # Apague ou comente a linha do teste:
    # chave = "teste_sem_firebase"

    # Agendar envio ao TagoIO
    background_tasks.add_task(send_to_tago_async, payload)

    return {"message": "Dados recebidos com sucesso", "payload": payload, "chave": chave}

@app.get("/dados")
async def obter_dados():
    todos = db.get_all("/registro")
    return {"message": "Dados do Firebase", "database": todos}