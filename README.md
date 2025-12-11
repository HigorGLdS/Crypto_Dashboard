# 💹 Crypto Dashboard — Monitoramento em Tempo Real + Alertas

Este projeto é um **dashboard em Flask + WebSockets (SocketIO)** que exibe preços de criptomoedas em tempo real e permite configurar **alertas automáticos** quando uma moeda atingir um valor desejado.

---

## 🚀 Tecnologias Utilizadas

- Python 3  
- Flask  
- Flask-SocketIO  
- HTML, CSS, JavaScript  
- WebSockets  
- API pública CoinGecko  

---

## 📁 Estrutura

crypto_dashboard/
│── app.py
│── services/
│ └── crypto_api.py
│── static/
│ ├── style.css
│ └── script.js
│── templates/
│ └── index.html
│── README.md
│── .gitignore

## ▶ Como Rodar

### 1. Instalar dependências

```bash
pip install -r requirements.txt
2. Executar o servidor

python app.py
3. Acessar

http://127.0.0.1:5000

📡 Recursos implementados
✔ Preço de criptomoedas em tempo real
✔ Seleção dinâmica de moeda
✔ Alertas automáticos: sobe ou cai
✔ Interface limpa
✔ WebSockets rodando em thread paralela

