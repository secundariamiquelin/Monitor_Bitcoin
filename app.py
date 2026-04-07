from flask import Flask, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)  # Habilita CORS para todas as rotas

# lista simples para guardar histórico
prices = []

def get_btc_price():
    url = "https://api.binance.com/api/v3/ticker/price"
    params = {"symbol": "BTCUSDT"}

    response = requests.get(url, params=params)
    data = response.json()

    return float(data["price"])

@app.route("/")
def home():
    return jsonify({
        "mensagem": "API de Criptomoedas funcionando!",
        "rotas_disponiveis": {
            "/btc": "Retorna preço atual do BTC, média e sinal de compra/venda"
        },
        "exemplo": "Acesse http://127.0.0.1:5000/btc"
    })

@app.route("/btc")
def btc():
    price = get_btc_price()

    # salva histórico (máx 20 valores)
    prices.append(price)
    if len(prices) > 20:
        prices.pop(0)

    # média simples
    media = sum(prices) / len(prices)

    # sinal básico
    if price > media:
        sinal = "COMPRA"
    elif price < media:
        sinal = "VENDA"
    else:
        sinal = "NEUTRO"

    return jsonify({
        "preco_atual": price,
        "media": media,
        "sinal": sinal,
        "historico": prices
    })

if __name__ == "__main__":
    app.run(debug=True)