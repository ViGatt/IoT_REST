## Resumo do Projeto: Monitoramento IoT de Corrente

O projeto consiste em um sistema de monitoramento de energia em tempo real, integrando hardware simulado, uma API intermediária para processamento e uma plataforma de nuvem para visualização.

### 1. O Fluxo do Dado (Arquitetura)

1. **Hardware (Wokwi):** Um ESP32 simula a leitura de um sensor de corrente. Ele envia esses dados via protocolo **HTTP (JSON)**.
2. **Túnel (Ngrok):** Como a API está rodando localmente, usamos o Ngrok para criar uma URL pública que o Wokwi consiga acessar.
3. **API (FastAPI/Python):** Nossa API recebe o dado, salva no **Firebase** (Histórico) e, simultaneamente, envia para o **TagoIO** em segundo plano.
4. **Nuvem (TagoIO):** Recebe o dado e atualiza o Dashboard e os alertas de e-mail instantaneamente.

### 2. O que configuramos hoje:

* **Ajuste de Região:** Corrigimos o envio para o servidor da Europa (`eu-w1`) do TagoIO.
* **Tratamento de Dados:** Convertemos a corrente de "texto" para "número" para permitir a geração de gráficos.
* **Estabilidade:** Implementamos o envio *Assíncrono* (Background Tasks) para que a API não trave caso o TagoIO demore a responder.

---

##  Comandos para Rodar o Sistema

Para apresentar, você precisará de **três terminais** abertos:

### Terminal 1: A API (O Coração)

Navegue até a pasta do projeto e ligue o servidor:

```powershell
uvicorn api:app --reload

```

### Terminal 2: O Túnel (A Ponte)

Crie o link para o Wokwi acessar seu PC:

```powershell
.\ngrok.exe http 8000

```

*(Copie a URL `https://...` gerada e cole no código do Wokwi antes de dar o Play).*

### Terminal 3: Teste Rápido (Opcional)

Se quiser mostrar o TagoIO funcionando sem precisar abrir o Wokwi:

```powershell
python teste_envio.py

```

---

## O que mostrar no TagoIO?

Na hora da apresentação, abra o TagoIO e destaque:

1. **Dashboard:** O ponteiro (Gauge) subindo e descendo conforme o ESP32 liga/desliga o relé.
2. **Live Inspector:** Vá em *Devices > Live Inspector* para mostrar o código JSON chegando em tempo real.
3. **Alerta:** Mostre a aba de *Actions* onde configuramos o e-mail automático.