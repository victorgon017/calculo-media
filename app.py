# Entrada de dados
nome_do_aluno = input("Digite o nome do aluno: ")
nota_minima = float(input("Nota mínima para aprovação: "))

# Função para validar as notas
def validar_nota(nota):
    return 0 <= nota <= 10

# Entrada das quatro notas com validação
notas = []

for i in range(4):
    nota = float(input(f"Digite a nota {i + 1}: "))

    while not validar_nota(nota):
        print("Nota inválida! Digite um valor entre 0 e 10.")
        nota = float(input(f"Digite a nota {i + 1}: "))

    notas.append(nota)

# Função para calcular a média
def calcular_media(notas):
    return sum(notas) / len(notas)

# Função para verificar a situação do estudante
def verificar_situacao(media, nota_minima):
    if media >= nota_minima:
        return "O estudante foi aprovado"
    else:
        return "O estudante foi reprovado"
    
# Gerador de relatório
def gerar_relatório(nome_aluno, notas, nota_minima):
    media = calcular_media(notas)
    situacao = verificar_situacao(media, nota_minima)

    print(f"Aluno: {nome_aluno}")
    print(f"Média: {media:.2f} - {situacao}\n")


# Chamada da função
gerar_relatório(nome_do_aluno, notas, nota_minima)
