def validar_texto(texto):
    if not texto or not texto.strip():
        return False

    for caractere in texto:
        if caractere.isalnum():
            return True

    return False

def limpar_texto(texto):
    pontuacoes = ".,!?;:\"'()[{]}—–-/\\@#$%&*+=<>|~^`"
    texto_normalizado = texto.lower().strip()

    for simbolo in pontuacoes:
        texto_normalizado = texto_normalizado.replace(simbolo, " ")

    return texto_normalizado

def separar_palavras(texto_limpo, stopwords):
    palavras_brutas = texto_limpo.split()
    palavras_filtradas = []

    for palavra in palavras_brutas:
        if palavra not in stopwords:
            palavras_filtradas.append(palavra)

    return palavras_filtradas