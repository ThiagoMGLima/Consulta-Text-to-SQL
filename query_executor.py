import pandas as pd

def executar_consulta(conexao, consulta_sql):
    """
    Executa consulta SQL no banco de dados
    
    Argumentos:
        conexao: Conexão com o banco de dados
        consulta_sql: Consulta SQL a ser executada
        
    Retorna:
        Resultados da consulta como DataFrame pandas
    """
    try:
        return pd.read_sql_query(consulta_sql, conexao)
    except Exception as e:
        print(f"Erro ao executar consulta: {e}")
        return pd.DataFrame({'erro': [str(e)]})