# ---------------------------------------
# Sistema de Gerenciamento de Notas
# ---------------------------------------

def exibir_menu():
    print("\n===== MENU =====")
    print("1 - Cadastrar aluno")
    print("2 - Adicionar notas ao aluno")
    print("3 - Listar alunos e médias")
    print("4 - Buscar aluno")
    print("5 - Sair")
    return input("Escolha uma opção: ")


def cadastrar_aluno(turma):
    nome = input("Nome do aluno: ").capitalize()
    if nome in turma:
        print("Aluno já cadastrado!")
    else:
        turma[nome] = []  # lista de notas vazia
        print(f"Aluno {nome} cadastrado com sucesso!")


def adicionar_nota(turma):
    nome = input("Nome do aluno: ").capitalize()
    if nome not in turma:
        print("Aluno não encontrado!")
        return

    while len(turma[nome]) < 3:
        try:
            nota = float(input(f"Digite a nota {len(turma[nome])+1} (0 a 10): "))
            if 0 <= nota <= 10:
                turma[nome].append(nota)
                print("Nota adicionada com sucesso!")
            else:
                print("Nota inválida! Digite entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

    if len(turma[nome]) == 3:
        print(f"Todas as 3 notas de {nome} foram cadastradas.")


def calcular_media(notas):
    return sum(notas) / len(notas) if notas else 0


def situacao_aluno(media):
    return "Aprovado" if media >= 6 else "Reprovado"


def listar_alunos(turma):
    if not turma:
        print("Nenhum aluno cadastrado.")
        return

    print("\n===== LISTA DE ALUNOS =====")
    for aluno, notas in turma.items():
        media = calcular_media(notas)
        status = situacao_aluno(media)
        print(f"Aluno: {aluno} | Notas: {notas} | Média: {media:.2f} | Situação: {status}")


def buscar_aluno(turma):
    nome = input("Nome do aluno para buscar: ").capitalize()

    if nome in turma:
        notas = turma[nome]
        media = calcular_media(notas)
        status = situacao_aluno(media)
        print(f"\nAluno: {nome}")
        print(f"Notas: {notas}")
        print(f"Média: {media:.2f}")
        print(f"Situação: {status}")
    else:
        print("Aluno não encontrado!")


# ---------------------------------------
# Programa Principal
# ---------------------------------------

def main():
    turma = {}  # dicionário: chave = nome do aluno, valor = lista de notas

    while True:
        opcao = exibir_menu()

        if opcao == "1":
            cadastrar_aluno(turma)

        elif opcao == "2":
            adicionar_nota(turma)

        elif opcao == "3":
            listar_alunos(turma)

        elif opcao == "4":
            buscar_aluno(turma)

        elif opcao == "5":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")


# Executa o programa
main()
