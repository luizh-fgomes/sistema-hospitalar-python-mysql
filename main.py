from menu import menu_paciente, menu_medico, menu_consulta

def menu_principal():

    while True:
        print("\n================================")
        print("       SISTEMA HOSPITALAR")
        print("================================")
        print("1 - Pacientes")
        print("2 - Médicos")
        print("3 - Consultas")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        match opcao:

            case "1":
                menu_paciente()

            case "2":
                menu_medico()

            case "3":
                menu_consulta()

            case "4":
                print("Encerrando o sistema...")
                break

            case _:
                print("Opção inválida!")

menu_principal()