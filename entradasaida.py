
# Simulação de Barramentos do Computador
# Barramentos: Dados, Endereço e Controle

memoria = {
    1: "Dado A",
    2: "Dado B",
    3: "Dado C"
}

def ler_memoria(endereco):
    
    # Barramento de Controle
    print("\n[BARRAMENTO DE CONTROLE] -> Operação: LEITURA")

    # Barramento de Endereço
    print("[BARRAMENTO DE ENDEREÇO] -> Endereço enviado:", endereco)

    # Acesso à memória
    if endereco in memoria:
        dado = memoria[endereco]

        # Barramento de Dados
        print("[BARRAMENTO DE DADOS] -> Dado retornado:", dado)
    else:
        print("[MEMÓRIA] Endereço não encontrado")


def escrever_memoria(endereco, dado):

    # Barramento de Controle
    print("\n[BARRAMENTO DE CONTROLE] -> Operação: ESCRITA")

    # Barramento de Endereço
    print("[BARRAMENTO DE ENDEREÇO] -> Endereço enviado:", endereco)

    # Barramento de Dados
    print("[BARRAMENTO DE DADOS] -> Dado enviado:", dado)

    memoria[endereco] = dado

    print("[MEMÓRIA] Dado armazenado com sucesso!")


# Programa principal

while True:

    print("\n--- SIMULAÇÃO DE BARRAMENTOS ---")
    print("1 - Ler memória")
    print("2 - Escrever memória")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        endereco = int(input("Digite o endereço da memória: "))
        ler_memoria(endereco)

    elif opcao == "2":
        endereco = int(input("Digite o endereço da memória: "))
        dado = input("Digite o dado a ser armazenado: ")
        escrever_memoria(endereco, dado)

    elif opcao == "3":
        print("Encerrando simulação...")
        break

    else:
        print("Opção inválida!")