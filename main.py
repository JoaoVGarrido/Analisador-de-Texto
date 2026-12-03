from texto_utils import (
    validar_texto,
    limpar_texto,
    separar_palavras
)

from estaticas import (
    calcular_frequencia,
    buscar_palindromos,
    calcular_tamanho_medio,
    buscar_substring,
    exibir_estatisticas_gerais
)
from matriz import (
    gerar_matriz_frases,
    exibir_matriz_frases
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
    texto = "Olá mundo, estou aqui."
    stopwords = ["o", "a", "e", "que", "de", "para"]  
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
            matriz = gerar_matriz_frases(texto)
            exibir_matriz_frases(matriz)
        elif opcao == "4":
            texto_limpo = limpar_texto(texto)
            lista_palavras = separar_palavras(texto_limpo, stopwords)
            ranking = calcular_frequencia(lista_palavras)
            media = calcular_tamanho_medio(lista_palavras)
            palindromos = buscar_palindromos(lista_palavras)
            exibir_estatisticas_gerais(texto, lista_palavras, ranking, media, palindromos)
        elif opcao == "5":
            trecho = input("\nDigite a substring que deseja buscar: ")
            if not trecho.strip():
                print("[Erro] A substring de busca não pode estar vazia.")
            else:
                indices = buscar_substring(texto, trecho)
                if indices:
                    posicoes_str = ", ".join(str(idx) for idx in indices)
                    print(
                        f"[OK] A substring '{trecho}' aparece {len(indices)} vez(es) "
                        f"nas posições: [{posicoes_str}]."
                    )
                else:
                    print(f"[Aviso] A substring '{trecho}' não foi encontrada no texto.")
        elif opcao == "0":
            print("\nSaindo do sistema...")
            break
        else:
            print("\nOpção inválida. Tente novamente.")

executar_sistema()