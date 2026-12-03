Analisador de Texto

Aluno: João Victor Medeiros Garrido da Silva

Matrícula: 20250047460

Disciplina: Algoritmos e Programação

Projeto Sorteado: Analisador de Texto

Descrição do Sistema

O Analisador de Texto é uma aplicação de linha de comando desenvolvida em Python para processar cadeias de caracteres e extrair indicadores estatísticos e estruturais. O sistema permite inserir textos dinâmicos com validação de entrada, filtrar palavras irrelevantes (stopwords), calcular a frequência de ocorrência dos termos, determinar o tamanho médio das palavras, identificar palíndromos, localizar posições exatas de substrings e gerar uma matriz quantitativa ($N \times 4$) por frase.

Instruções de Execução

Certifique-se de ter o Python 3.8+ instalado em sua máquina.

Clone ou baixe os arquivos deste repositório para uma pasta local.

No terminal, acesse o diretório do projeto e execute:

python main.py


(Em sistemas Linux/macOS, utilize python3 main.py caso necessário.)

Estrutura dos Módulos

├── main.py          # Ponto de entrada, menu interativo e validação de entradas
├── texto_utils.py   # Validação de texto, limpeza de pontuação e separação de palavras
├── estaticas.py     # Cálculo de frequência, palíndromos, tamanho médio e busca de substrings
├── matriz.py        # Construção, percurso com laço duplo e análise da matriz N x 4 por frase
├── README.md        # Documentação geral do projeto
└── relatorio/       # Relatório técnico completo em LaTeX (.tex e .pdf)
