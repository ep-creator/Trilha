from modelos import AwesomeAPI

MENU = """
===== CÂMBIO =====
1. Ver cotação
2. Converter
3. Listar moedas
0. Sair
"""

def ler_numero(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Digite um número.")


def main():
    api = AwesomeAPI()

    while True:
        print(MENU)
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            de = input("De (ex.: USD): ")
            para = input("Para (ex.: BRL): ")
            cotacao = api.buscar_cotacao(de, para)
            if cotacao:
                print(cotacao)

        elif opcao == "2":
            de = input("De (ex.: USD): ")
            para = input("Para (ex.: BRL): ")
            cotacao = api.buscar_cotacao(de, para)
            if cotacao:
                quantidade = ler_numero(f"Quantos {cotacao.code}? ")
                resultado = cotacao.converter(quantidade)
                print(f"{quantidade} {cotacao.code} = {resultado:.2f} {cotacao.codein}")

        elif opcao == "3":
            moedas = api.listar_moedas()
            for codigo, nome in moedas.items():
                print(f"{codigo} - {nome}")

        elif opcao == "0":
            print("Até mais!")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
