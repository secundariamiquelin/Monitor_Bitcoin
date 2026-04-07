# 🚀 Monitor de Bitcoin (BTC) com Flask + Dashboard

Este projeto é uma aplicação simples para monitoramento do preço do Bitcoin em tempo real utilizando a API da Binance.

## 📌 Funcionalidades

- 🔧 Backend em Flask (Python)
- 📊 Dashboard com Chart.js
- 🔄 Atualização automática a cada 3 segundos
- 📈 Sinal automático de mercado (COMPRA / VENDA / NEUTRO)
- 📉 Histórico dos últimos 20 preços

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- Flask
- Flask-CORS
- Requests
- HTML5
- Chart.js

---

## ⚙️ Como executar

### 1. Clonar o repositório

```bash
git clone <seu-repositorio>
cd <nome-do-projeto>
```

### 2. Instalar dependências

```bash
pip install flask flask-cors requests
```

### 3. Rodar o backend

```bash
python app.py
```

A API estará disponível em:

http://127.0.0.1:5000

### 4. Abrir o frontend

Abra o arquivo `dashboard.html` no navegador.

---

## 🔗 Rotas da API

### `GET /`

Retorna informações básicas:

```json
{
  "mensagem": "API de Criptomoedas funcionando!"
}
```

---

### `GET /btc`

Retorna dados do Bitcoin:

```json
{
  "preco_atual": 65000.00,
  "media": 64800.00,
  "sinal": "COMPRA",
  "historico": []
}
```

---

## 📊 Dashboard

O dashboard exibe:

- 💰 Preço atual do BTC
- 📊 Média dos últimos 20 valores
- 📈 Sinal de mercado
- 📉 Gráfico em tempo real

Atualização automática a cada **3 segundos**.

---

## 🧠 Lógica do Sinal

```python
if price > media:
    sinal = "COMPRA"
elif price < media:
    sinal = "VENDA"
else:
    sinal = "NEUTRO"
```

---

## ⚠️ Aviso

Este projeto é apenas para fins educacionais e não constitui recomendação financeira.

---

## 💡 Melhorias Futuras

- 📊 Média móvel exponencial (EMA)
- 🪙 Suporte a outras criptomoedas
- 🔐 Autenticação de usuários
- ☁️ Deploy em nuvem
- ⚡ Uso de WebSockets

---

## 👨‍💻 Autor

Projeto desenvolvido para estudo de APIs, Flask e visualização de dados.
