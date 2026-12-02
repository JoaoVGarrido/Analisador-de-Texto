from texto_utils import (
    validar_texto,
    limpar_texto,
    separar_palavras
)

def exibir_menu():
    print("\n" + "=" * 40)
    print("Analisador de Texto - Menu Principal")
    print("=" * 40)
    print("\n1 - Inserir Texto")
    print("2 - Alterar Texto")
    print("3 - Exibir Matriz de Palavras")
    print("4 - Exibir Estatísticas")
    print("5 - Buscar Palavra")
    print("0 - Sair")

def executar_sistema():
    texto = ""
    while True:
        exibir_menu()
        opcao = input("\nEscolha uma opção: ").strip()
        if opcao == "1":
            texto = input("\nDigite o texto: ").strip()
            if validar_texto(texto):
                print("\nTexto inserido com sucesso.")
            else:
                print("\nTexto inválido. O Texto não pode estar vazio ou conter apenas símbolos.")
        elif opcao == "2":
            continue
        elif opcao == "3":
            continue
        elif opcao == "4":
            continue
        elif opcao == "5":
            continue 
        elif opcao == "0":
            print("\nSaindo do sistema...")
            break
        else:
            print("\nOpção inválida. Tente novamente.")

executar_sistema()