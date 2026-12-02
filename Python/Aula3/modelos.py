import requests


class AwesomeAPI:
    URL = "https://economia.awesomeapi.com.br/json"

    def buscar_cotacao(self, de, para):
        par = f"{de.strip()}-{para.strip()}".upper()  # ex.: USD-BRL
        try:
            resposta = requests.get(f"{self.URL}/last/{par}", timeout=10)
        except requests.RequestException:
            print("Erro de conexão.")
            return None

        if resposta.status_code != 200:
            print(f"Cotação {par} não encontrada.")
            return None

        dados = resposta.json()[par.replace("-", "")]  # a API devolve com a chave "USDBRL"
        return Cotacao(dados)

    def listar_moedas(self):
        try:
            resposta = requests.get(f"{self.URL}/available/uniq", timeout=10)
        except requests.RequestException:
            print("Erro de conexão.")
            return {}
        return resposta.json()  # ex.: {"USD": "Dólar Americano", ...}


class Cotacao:
    def __init__(self, dados):
        self.code = dados["code"]
        self.codein = dados["codein"]
        self.name = dados["name"]
        self.bid = float(dados["bid"])
        self.pctChange = dados["pctChange"]
        self.create_date = dados["create_date"]

    def converter(self, quantidade):
        return quantidade * self.bid

    def __str__(self):
        return (
            f"{self.name}\n"
            f"  1 {self.code} = {self.bid} {self.codein}\n"
            f"  Variação: {self.pctChange}%\n"
            f"  Atualizado em: {self.create_date}"
        )
