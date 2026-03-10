print('Bem-vindo a fábrica de camisetas do Hamon Nágera da Rosa')

def escolha_modelo():
    while True:
        modelo = input("Digite o modelo da camiseta:\n"
            "MCS - Camiseta Manga Curta Simples\n"
            "MLS - Camiseta Manga Longa Simples\n"
            "MCE - Camiseta Manga Curta Com Estampa\n"
            "MLE - Camiseta Manga Longa Com Estampa\n")
        if modelo == "MCS":
            return 1.80
        elif modelo == "MLS":
            return 2.10
        elif modelo == "MCE":
            return 2.90
        elif modelo == "MLE":
            return 3.20
        else:
            print("Escolha inválida. Tente novamente.")  


def num_camisetas():
    while True:
        try:
            qtd = int(input("Digite o número de camisetas: "))
            if qtd > 20000:
                print("Não aceitamos tantas camisetas de uma vez.\n" \
                "Insira outra quantidade")  
            elif qtd < 20:
                return qtd, 0  
            elif 20 <= qtd < 200:
                return qtd, 0.05  
            elif 200 <= qtd < 2000:
                return qtd, 0.07  
            elif 2000 <= qtd <= 20000:
                return qtd, 0.12  
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")


def frete():
    while True:
        tipo = input("Escolha o tipo de frete: (1) Transportadora | (2) Sedex | (0) Retirar na Fábrica: ")
        if tipo == "1":
            return 100
        elif tipo == "2":
            return 200
        elif tipo == "0":
            return 0


try:
    preco_unitario = escolha_modelo()  
    qtd_camisetas, desconto = num_camisetas()  
    valor_frete = frete()  
    subtotal = preco_unitario * qtd_camisetas
    desconto_valor = subtotal * desconto
    total = subtotal - desconto_valor + valor_frete

 
    print("\nResumo do Pedido:")
    print(f"Quantidade de camisetas: {qtd_camisetas}")
    print(f"Preço unitário: R$ {preco_unitario:.2f}")
    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Desconto aplicado: R$ {desconto_valor:.2f}")
    print(f"Valor do frete: R$ {valor_frete:.2f}")
    print(f"Total a pagar: R$ {total:.2f}")  

except Exception as e:
    print("Ocorreu um erro inesperado:", e)