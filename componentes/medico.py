import mysql.connector
from database import conectar

# LISTAR MÉDICO

def listar_medico():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM medico")

    resultado = cursor.fetchall()

    for medico in resultado:
        print(f"ID: {medico[0]} ")
        print(f"Nome: {medico[1]}")
        print(f"Especialidade: {medico[2]}")
        print("------")

# CADASTRAR MÉDICO


def cadastrar_medico():
    conexao = conectar()
    cursor = conexao.cursor()

    nome_medico = input("Nome do médico: ")
    especialidade = input("Especialidade: ")

    sql = """
    INSERT INTO medico
    (nome_medico, especialidade)
    VALUES (%s, %s)
    """

    valores = (nome_medico, especialidade)

    cursor.execute(sql, valores)
    conexao.commit()

    print("Médico cadastrado com sucesso!")

# UPDATE MÉDICO

def atualizar_medico():
    conexao = conectar()
    cursor = conexao.cursor()

    id_medico = input("Digite o ID do médico que deseja atualizar: ")
    nova_especialidade = input("Digite a nova função: ")

    sql_update= """
    UPDATE medico
    SET especialidade = %s
    WHERE id_medico = %s
    """

    valores_update = (nova_especialidade, id_medico)

    cursor.execute(sql_update, valores_update)

    conexao.commit()

    print("Especialidade atualizada com sucesso!")

# DELETE MEDICO

def deletar_medico():
    conexao = conectar()
    cursor = conexao.cursor()

    id_medico = input("Digite o ID do médico que deseja excluir: ")

    sql_delete= """
    DELETE FROM medico
    WHERE id_medico = %s
    """

    valores_delete = (id_medico,)

    try:
        cursor.execute(sql_delete, valores_delete)
        conexao.commit()
        print("Médico excluído com sucesso!")

    except mysql.connector.IntegrityError:
        print("Não foi possível excluir o médico.")
        print("Este médico possui consultas cadastradas.")

    cursor.close()
    conexao.close()    

