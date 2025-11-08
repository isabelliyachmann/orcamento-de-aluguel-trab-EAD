import csv
import os

class Imovel:
    def __init__(self, tipo, quartos, garagem, criancas):
        self.tipo = tipo.lower()
        self.quartos = quartos
        self.garagem = garagem
        self.criancas = criancas

    def calcular_aluguel(self):
        # --- VALORES BASE ---
        if self.tipo == "apartamento":
            valor = 700
            if self.quartos == 2:
                valor += 200
            if self.garagem:
                valor += 300
            if not self.criancas:
                valor *= 0.95  # desconto de 5%

        elif self.tipo == "casa":
            valor = 900
            if self.quartos == 2:
                valor += 250
            if self.garagem:
                valor += 300

        elif self.tipo == "estudio":
            valor = 1200
            valor += 250  # 2 vagas padrão
            while True:
                try:
                    vagas_extras = int(input("Quantas vagas extras você deseja adicionar? "))
                    if vagas_extras < 0:
                        print("Digite um número válido (0 ou mais).")
                        continue
                    valor += vagas_extras * 60
                    break
                except ValueError:
                    print("Por favor, digite um número válido.")
        else:
            print("Tipo de imóvel inválido.")
            valor = 0

        return valor


def gerar_csv(valor_total):
    """Gera um arquivo CSV com as 12 parcelas do aluguel."""
    pasta = "relatorios"
    os.makedirs(pasta, exist_ok=True)  # cria a pasta se não existir
    caminho_arquivo = os.path.join(pasta, "parcelas_aluguel.csv")

    with open(caminho_arquivo, mode="w", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["Mês", "Valor da Parcela (R$)"])
        for mes in range(1, 13):
            escritor.writerow([f"{mes}º mês", f"{valor_total:.2f}"])

    print(f"\nArquivo '{caminho_arquivo}' gerado com sucesso!")


def main():
    print("=== Sistema de Orçamento de Aluguel - Imobiliária R.M ===\n")

    while True:  # Loop principal — permite repetir o orçamento

        # --- ENTRADAS DO USUÁRIO COM TRATAMENTO ---
        while True:
            tipo = input("Digite o tipo de imóvel (apartamento / casa / estudio): ").strip().lower()
            if tipo in ["apartamento", "casa", "estudio"]:
                break
            print("Tipo inválido. Tente novamente.")

        while True:
            try:
                quartos = int(input("Quantos quartos? (1 ou 2): "))
                if quartos in [1, 2]:
                    break
                else:
                    print("Digite 1 ou 2.")
            except ValueError:
                print("Por favor, digite um número válido (1 ou 2).")

        garagem = input("Deseja incluir garagem? (s/n): ").strip().lower() == "s"
        criancas = input("Possui crianças? (s/n): ").strip().lower() == "s"

        # --- CÁLCULO DO ALUGUEL ---
        imovel = Imovel(tipo, quartos, garagem, criancas)
        aluguel = imovel.calcular_aluguel()

        # --- DADOS DO CONTRATO ---
        contrato = 2000
        parcelas_contrato = 5
        valor_parcela_contrato = contrato / parcelas_contrato
        total_mensal = aluguel + valor_parcela_contrato
        total_anual = aluguel * 12

        # --- SAÍDA FORMATADA ---
        print("\n--- RESUMO DO ORÇAMENTO ---")
        print(f"Tipo de imóvel: {tipo.capitalize()}")
        print(f"Valor mensal do aluguel: R$ {aluguel:.2f}")
        print(f"Valor do contrato: R$ {contrato:.2f}")
        print(f"Contrato pode ser parcelado em {parcelas_contrato}x de R$ {valor_parcela_contrato:.2f}")
        print(f"Valor total mensal (aluguel + 1 parcela do contrato): R$ {total_mensal:.2f}")
        print(f"Valor total anual (12 meses de aluguel): R$ {total_anual:.2f}")

        # --- GERAÇÃO DO CSV ---
        gerar_csv(aluguel)

        # --- PERGUNTA SE QUER RODAR NOVAMENTE ---
        repetir = input("\nDeseja fazer outro orçamento? (s/n): ").strip().lower()
        if repetir != "s":
            print("\nEncerrando o sistema... Obrigado por usar a Imobiliária R.M!")
            break  # Sai do loop e encerra o programa
        else:
            print("\n--- Novo orçamento ---\n")


if __name__ == "__main__":
    main()
