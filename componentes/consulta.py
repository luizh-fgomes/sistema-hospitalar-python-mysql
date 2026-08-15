import mysql.connector
from database import conectar

# LISTAR CONSULTAS 

def listar_consulta():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM consulta")

    resultado = cursor.fetchall()

    for consulta in resultado:
        print(f"ID consulta: {consulta[0]}")
        print(f"Data consulta: {consulta[1]}")
        print(f"ID paciente: {consulta[2]}")
        print(f"ID medico: {consulta[3]}")
        print(f"---------")

# CADASTRAR CONSULTA

def cadastrar_consulta():
    conexao = conectar()
    cursor = conexao.cursor()

    data_consulta = input("Data da consulta (AAAA-MM-DD): ")
    id_paciente = input("ID do paciente: ")
    id_medico = input("ID do médico: ")

# Verificar se o paciente existe

    sql_paciente = """
    SELECT id_paciente
    FROM paciente
    WHERE id_paciente = %s
    """

    cursor.execute(sql_paciente, (id_paciente,))

    paciente = cursor.fetchone()

    if paciente is None:
        print("Paciente não encontrado!")
        cursor.close()
        conexao.close()
        return

# Verificar se o médico existe 

    sql_medico = """
    SELECT id_medico
    FROM medico 
    WHERE id_medico = %s
    """

    cursor.execute(sql_medico, (id_medico,))

    medico = cursor.fetchone()

    if medico is None:
        print("Médico não encontrado!")
        cursor.close()
        conexao.close()
        return

    sql = """
    INSERT INTO consulta
    (data_consulta, id_paciente, id_medico)
    VALUES(%s, %s, %s)
    """

    valores = (data_consulta, id_paciente, id_medico)

    cursor.execute(sql, valores)

    conexao.commit()

    print("Consulta cadastrada com sucesso!")

# UPDATE CONSULTA

def atualizar_consulta():
    conexao = conectar()
    cursor = conexao.cursor()

    id_consulta = input("Digite o ID da consulta: ")
    data_consulta = input("Digite a nova data da consulta (AAAA-MM-DD): ")

# Verificar se a Consulta existe

    sql_consulta = """
    SELECT id_consulta
    FROM consulta
    WHERE id_consulta = %s
    """

    cursor.execute(sql_consulta, (id_consulta,))
    consulta = cursor.fetchone()

    if consulta is None:
        print("ID da consulta não encontrada!")
        cursor.close()
        conexao.close()
        return
    
    sql_update = """
    UPDATE consulta 
    SET data_consulta = %s
    WHERE id_consulta = %s
    """

    valores_update= (data_consulta, id_consulta)

    cursor.execute(sql_update, valores_update)

    conexao.commit()

    print("Data da consulta atualizada com sucesso!")

# DELETE CONSULTA

def deletar_consulta():
    conexao = conectar()
    cursor = conexao.cursor()

    id_consulta = input("Digite o ID da consulta que deseja excluir: ")

# Verificar se a consulta existe

    sql_consulta = """
    SELECT id_consulta
    FROM consulta
    WHERE id_consulta = %s
    """

    cursor.execute(sql_consulta, (id_consulta,))
    consulta = cursor.fetchone()

    if consulta is None:
        print("Consulta não encontrada")
        cursor.close()
        conexao.close
        return

    sql_delete = """
    DELETE FROM consulta
    WHERE id_consulta = %s
    """

    valores_delete = (id_consulta,)

    cursor.execute(sql_delete, valores_delete)

    conexao.commit()

    print("Consulta deleteda com sucesso!")


    cursor.close()
    conexao.close()

