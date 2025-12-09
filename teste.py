import requests

def obter_preco_shib_brl():
    url = "https://api.binance.com/api/v3/ticker/price?symbol=SHIBBRL"

    try:
        resposta = requests.get(url, timeout=5)
        dados = resposta.json()

        if "price" in dados:
            preco = float(dados["price"])
            return preco
        else:
            print("Erro ao obter preço:", dados)
            return None

    except Exception as e:
        print("Erro na requisição:", e)
        return None


preco = obter_preco_shib_brl()
if preco:
    print(f"Cotação atual SHIB/BRL: R$ {preco:.8f}")
