def extrair_esquema(conexao, tipo_db):
    """
    Extrai informações do esquema do banco de dados (tabelas e colunas)
    
    Argumentos:
        conexao: Objeto de conexão com o banco de dados
        tipo_db: Tipo do banco de dados
        
    Retorna:
        Dicionário de tabelas e suas colunas com tipos de dados
    """
    esquema = {}
    
    try:
        cursor = conexao.cursor()
        
        if tipo_db.lower() == "mysql":
            # Obter lista de tabelas
            cursor.execute("SHOW TABLES")
            tabelas = [tabela[0] for tabela in cursor.fetchall()]
            
            # Para cada tabela, obter suas colunas e tipos de dados
            for tabela in tabelas:
                cursor.execute(f"DESCRIBE {tabela}")
                colunas = cursor.fetchall()
                esquema[tabela] = {coluna[0]: coluna[1] for coluna in colunas}
                
        elif tipo_db.lower() == "postgresql":
            # Obter lista de tabelas
            cursor.execute("""
                SELECT table_name FROM information_schema.tables
                WHERE table_schema = 'public'
            """)
            tabelas = [tabela[0] for tabela in cursor.fetchall()]
            
            # Para cada tabela, obter suas colunas e tipos de dados
            for tabela in tabelas:
                cursor.execute(f"""
                    SELECT column_name, data_type
                    FROM information_schema.columns
                    WHERE table_name = '{tabela}'
                """)
                colunas = cursor.fetchall()
                esquema[tabela] = {coluna[0]: coluna[1] for coluna in colunas}
                
        cursor.close()
        return esquema
        
    except Exception as e:
        print(f"Erro ao extrair esquema do banco de dados: {e}")
        return {}

def obter_detalhes_esquema(esquema):
    """
    Gera uma descrição textual do esquema para usar em prompts de LLM
    
    Argumentos:
        esquema: Dicionário de esquema do banco de dados
        
    Retorna:
        Descrição textual do esquema
    """
    descricao = "Esquema do banco de dados:\n\n"
    
    for tabela, colunas in esquema.items():
        descricao += f"Tabela: {tabela}\n"
        for coluna, tipo in colunas.items():
            descricao += f"  - {coluna} ({tipo})\n"
        descricao += "\n"
        
    return descricao