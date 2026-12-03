def calcular_frequencia(lista_palavras):
    if not lista_palavras:
        return []

    palavras_unicas = []
    contagens = []

    for palavra in lista_palavras:
        if palavra in palavras_unicas:
            idx = palavras_unicas.index(palavra)
            contagens[idx] += 1
        else:
            palavras_unicas.append(palavra)
            contagens.append(1)

    ranking = []
    for i in range(len(palavras_unicas)):
        ranking.append([palavras_unicas[i], contagens[i]])

    n = len(ranking)
    for i in range(n - 1):
        indice_maior = i
        for j in range(i + 1, n):
            if ranking[j][1] > ranking[indice_maior][1]:
                indice_maior = j
        ranking[i], ranking[indice_maior] = ranking[indice_maior], ranking[i]

    return ranking

def buscar_palindromos(lista_palavras):
    palindromos = []

    for palavra in lista_palavras:
        if len(palavra) >= 3 and palavra == palavra[::-1]:
            if palavra not in palindromos:
                palindromos.append(palavra)

    palindromos.sort()
    return palindromos

def calcular_tamanho_medio(lista_palavras):
    if not lista_palavras:
        return 0.0

    soma_caracteres = 0
    for palavra in lista_palavras:
        soma_caracteres += len(palavra)

    return soma_caracteres / len(lista_palavras)

def buscar_substring(texto_original, trecho):
    posicoes = []
    texto_base = texto_original.lower()
    alvo = trecho.lower().strip()

    if not alvo:
        return posicoes

    inicio = 0
    while inicio <= len(texto_base) - len(alvo):
        indice = texto_base.find(alvo, inicio)
        if indice == -1:
            break
        posicoes.append(indice)
        inicio = indice + 1

    return posicoes

def exibir_estatisticas_gerais(texto_original, lista_palavras, ranking, media, palindromos):
    print("\n" + "=" * 60)
    print("RELATÓRIO ESTATÍSTICO DO TEXTO")
    print("=" * 60)

    # Slicing para exibir uma prévia do texto ativo
    previa = texto_original.strip()
    if len(previa) > 55:
        previa = previa[:55] + "..."

    print(f"Prévia do texto       : \"{previa}\"")
    print(f"Total de caracteres   : {len(texto_original)}")
    print(f"Palavras relevantes   : {len(lista_palavras)}")
    print(f"Tamanho médio         : {media:.2f} caracteres/palavra")

    if palindromos:
        print(f"Palíndromos ({len(palindromos)})       : {', '.join(palindromos)}")
    else:
        print("Palíndromos           : Nenhum palíndromo encontrado.")

    print("\nTop palavras mais frequentes:")
    if not ranking:
        print("  (Nenhuma palavra relevante encontrada após filtragem)")
    else:
        limite = min(5, len(ranking))
        for i in range(limite):
            palavra, qtd = ranking[i][0], ranking[i][1]
            print(f"  {i + 1}º. {palavra:<18} -> {qtd} ocorrência(s)")

    print("=" * 60)