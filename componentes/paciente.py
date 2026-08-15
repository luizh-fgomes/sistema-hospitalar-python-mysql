import mysql.connector
from database import conectar

# LISTAR PACIENTE

def listar_paciente():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM paciente")

    resultado = cursor.fetchall()

    for paciente in resultado:
        print(f"ID: {paciente[0]}")
        print(f"Nome: {paciente[1]}")
        print(f"RG: {paciente[2]}")
        print(f"Data de nascimento: {paciente[3]}")
        print(f"Telefone: {paciente[4]}")
        print(f"CPF: {paciente[5]}")
        print ("-----------")

# CADASTRAR PACIENTE

def cadastrar_paciente():
    conexao = conectar()
    cursor= conexao.cursor()

    nome = input("Nome do paciente: ")
    rg = input("RG: ")
    data_nascimento = input("Data de nascimento (AAAA-MM-DD): ")
    telefone = input("Telefone: ")
    cpf = input("CPF: ")

    sql = """
    INSERT INTO paciente
    (nome, rg, data_nascimento, telefone, cpf)
    VALUES (%s, %s, %s, %s, %s)
    """

    valores = (nome, rg, data_nascimento, telefone, cpf)

    cursor.execute(sql, valores)

    conexao.commit()

    print("Pacinte cadastrado com sucesso!")

# UPDATE PACIENTE 

def atualizar_paciente():
    conexao = conectar()
    cursor = conexao.cursor()

    id_paciente = input("Digite o ID do paciente que deseja atualizar: ")
    novo_telefone = input("Digite o novo telefone: ")

    sql_update= """
    UPDATE paciente
    SET telefone = %s
    WHERE id_paciente = %s
    """

    valores_update = (novo_telefone, id_paciente)

    cursor.execute(sql_update, valores_update)

    conexao.commit()

    print("Telefone atualizado com sucesso!")

#DELETE PACIENTE 

def deletar_paciente():
    conexao = conectar()
    cursor = conexao.cursor()

    id_paciente = input("Digite o ID do paciente que deseja excluir: ")

    sql_delete = """"
    DELETE FROM paciente
    WHERE id_paciente = %s
    """

    valores_delete = (id_paciente,)

    try:
        cursor.execute(sql_delete, valores_delete)

        conexao.commit()

        print("Paciente excluído com sucesso!")

    except mysql.connector.IntegrityError:
        print("Não foi possível excluir o paciente.")
        print("Este paciente possui consultas cadastradas.")

    cursor.close()
    conexao.close()

