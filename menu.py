# MENU PACIENTE!

from componentes.paciente import (
    listar_paciente,
    cadastrar_paciente,
    atualizar_paciente,
    deletar_paciente
)

def menu_paciente():

    while True:
        print("\n==================")
        print(" MENU DE PACIENTES ")
        print("==================")
        print("1 - Cadastrar paciente")
        print("2 - Listar pacientes")
        print("3 - Atualizar paciente")
        print("4 - Excluir paciente")
        print("5 - Voltar")

        opcao = input("Escolha uma opção: ")

        match opcao:

            case "1":
                cadastrar_paciente()

            case "2":
                listar_paciente()

            case "3":
                atualizar_paciente()

            case "4":
                deletar_paciente()

            case "5":
                break

            case _:
                print("Opção inválida!")

# MENU MÉDICO!

from componentes.medico import(
    listar_medico,
    cadastrar_medico,
    atualizar_medico,
    deletar_medico
)


def menu_medico():
    while True:
        print("\n==================")
        print(" MENU DE MÉDICOS ")
        print("==================")
        print("1 - Cadastrar médico")
        print("2 - Listar médico")
        print("3 - Atualizar médico")
        print("4 - Excluir médico")
        print("5 - Voltar")

        opcao = input("Escolha uma opção: ")

        match opcao:

            case "1":
                cadastrar_medico()

            case "2":
                listar_medico()

            case "3":
                atualizar_medico()

            case "4":
                deletar_medico()

            case "5":
                break

            case _:
                print("Opção inválida")

# MENU CONSULTA!

from componentes.consulta import(
    listar_consulta,
    cadastrar_consulta,
    atualizar_consulta,
    deletar_consulta
)

def menu_consulta():
    while True:
        print("\n==================")
        print(" MENU DE CONSULTAS ")
        print("==================")
        print("1 - Cadastrar consulta")
        print("2 - Listar consulta")
        print("3 - Atualizar consulta")
        print("4 - Excluir consulta")
        print("5 - Voltar")

        opcao = input("Escolha uma opção: ")

        match opcao:

            case "1":
                cadastrar_consulta()

            case "2":
                listar_consulta()

            case "3":
                atualizar_consulta()

            case "4":
                deletar_consulta()

            case "5":
                break

            case _:
                print("Opção inválida!")