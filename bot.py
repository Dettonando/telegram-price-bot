import requests
import json
import os

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def enviar(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def get_price_aliexpress(link):
    # Simples (placeholder)
    return 199.99

def get_price_shopee(link):
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(link, headers=headers)
    
    # Extração simples (ajustável)
    if "R$" in r.text:
        return float(r.text.split("R$")[1].split("<")[0].replace(",", "."))
    
    return None

def main():
    with open("produtos.json") as f:
        produtos = json.load(f)

    if os.path.exists("prices.json"):
        with open("prices.json") as f:
            old_prices = json.load(f)
    else:
        old_prices = {}

    new_prices = {}

    for p in produtos:
        if p["tipo"] == "aliexpress":
            preco = get_price_aliexpress(p["link"])
        else:
            preco = get_price_shopee(p["link"])

        if preco:
            nome = p["nome"]
            new_prices[nome] = preco

            if nome in old_prices:
                if preco < old_prices[nome]:
                    enviar(f"🔥 BAIXOU!\n{nome}\nR${preco}\n{p['link']}")
            else:
                enviar(f"🆕 Novo produto:\n{nome}\nR${preco}")

    with open("prices.json", "w") as f:
        json.dump(new_prices, f)

if __name__ == "__main__":
    main()
