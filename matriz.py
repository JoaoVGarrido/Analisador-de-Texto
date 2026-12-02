from texto_utils import limpar_texto

def gerar_matriz_frases(texto):
    vogais = "aeiouáéíóúâêîôûãõà"
    texto_unificado = texto.replace("!", ".").replace("?", ".")
    partes = texto_unificado.split(".")

    matriz = []

    for frase in partes:
        frase_limpa = frase.strip()
        if not frase_limpa:
            continue

        palavras_frase = limpar_texto(frase_limpa).split()
        qtd_palavras = len(palavras_frase)
        qtd_caracteres = len(frase_limpa)

        qtd_vogais = 0
        for char in frase_limpa.lower():
            if char in vogais:
                qtd_vogais += 1

        qtd_palindromos = 0
        for p in palavras_frase:
            if len(p) >= 3 and p == p[::-1]:
                qtd_palindromos += 1

        matriz.append([qtd_palavras, qtd_caracteres, qtd_vogais, qtd_palindromos])

    return matriz


def analisar_matriz(matriz):
    if not matriz:
        return [0, 0, 0, 0], -1

    num_linhas = len(matriz)
    num_colunas = len(matriz[0])
    totais = [0] * num_colunas

    indice_maior = 0
    maior_qtd_palavras = matriz[0][0]

    for i in range(num_linhas):
        if matriz[i][0] > maior_qtd_palavras:
            maior_qtd_palavras = matriz[i][0]
            indice_maior = i

        for j in range(num_colunas):
            totais[j] += matriz[i][j]

    return totais, indice_maior


def exibir_matriz_frases(matriz):
    if not matriz:
        print("\n[Aviso] Não foi possível extrair frases válidas do texto.")
        return

    totais, indice_maior = analisar_matriz(matriz)

    print("\n" + "=" * 62)
    print("MATRIZ DE MÉTRICAS POR FRASE (N x 4)")
    print("=" * 62)
    print(f"{'Frase':<8} | {'Palavras':>9} | {'Caracteres':>11} | {'Vogais':>8} | {'Palíndromos':>12}")
    print("-" * 62)

    for i in range(len(matriz)):
        linha_formatada = f"Frase {i + 1:<2} |"
        for j in range(len(matriz[i])):
            largura = [10, 12, 9, 13][j]
            linha_formatada += f" {matriz[i][j]:>{largura - 1}} |"
        print(linha_formatada[:-2])

    print("-" * 62)
    print(
        f"{'TOTAL':<8} | {totais[0]:>9} | {totais[1]:>11} | "
        f"{totais[2]:>8} | {totais[3]:>12}"
    )
    print("=" * 62)
    print(
        f"Destaque: A Frase {indice_maior + 1} possui a maior extensão "
        f"({matriz[indice_maior][0]} palavra(s))."
    )