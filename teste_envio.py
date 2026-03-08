import requests

url = "http://127.0.0.1:8000/dados"

payload = {
    "corrente": 18.5,
    "endereco": "Laboratorio_Teste",
    "id": "sensor_01"
}

print("Enviando dados para a API local...")

try:
    resposta = requests.post(url, json=payload, timeout=5)
    print(f"Status Code: {resposta.status_code}")
    print(f"Resposta do Servidor: {resposta.json()}")
except requests.exceptions.Timeout:
    print("Erro: A API demorou demais para responder (Timeout).")
except requests.exceptions.ConnectionError:
    print("Erro: Não foi possível conectar. O Uvicorn está rodando?")