import mysql.connector
import psycopg2
import pandas as pd
import os

def conectar_ao_banco_de_dados(tipo_db, host, usuario, senha, banco):
    """
    Estabelece conexão com banco de dados MySQL ou PostgreSQL
    
    Argumentos:
        tipo_db: "mysql" ou "postgresql"
        host: endereço do servidor do banco de dados
        usuario: nome de usuário do banco de dados
        senha: senha do banco de dados
        banco: nome do banco de dados
        
    Retorna:
        Objeto de conexão com o banco de dados
    """
    try:
        if tipo_db.lower() == "mysql":
            conexao = mysql.connector.connect(
                host=host,
                user=usuario,
                password=senha,
                database=banco
            )
            print(f"Conexão bem-sucedida ao MySQL: {banco}")
            return conexao
        
        elif tipo_db.lower() == "postgresql":
            conexao = psycopg2.connect(
                host=host,
                user=usuario,
                password=senha,
                dbname=banco
            )
            print(f"Conexão bem-sucedida ao PostgreSQL: {banco}")
            return conexao
            
        else:
            raise ValueError("Tipo de banco de dados não suportado. Use 'mysql' ou 'postgresql'.")
            
    except Exception as e:
        print(f"Erro ao conectar ao banco de dados: {e}")
        return None