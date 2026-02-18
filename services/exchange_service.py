import requests

def get_usd_to_pen():
    url = "https://hexarate.paikama.co/api/rates/USD/PEN/latest"
    res = requests.get(url, timeout=10)

    if res.status_code != 200:
        return "Error consultando tipo de cambio"

    data = res.json()
    rate = data["data"]["mid"]

    return f"Tipo de cambio actual USD -> PEN: {rate}"
