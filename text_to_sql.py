import ollama
import time

class TextToSQLConverter:
    def __init__(self, model_name="codellama:7b-instruct"):
        """
        Inicializa o conversor de texto para SQL usando o Ollama
        
        Argumentos:
            model_name: Nome do modelo Ollama a ser usado
        """
        self.model_name = model_name
        
    def obter_detalhes_esquema(self, esquema):
        """
        Gera uma descrição textual do esquema para usar em prompts
        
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
    
    def converter(self, pergunta, esquema):
        """
        Converte pergunta em linguagem natural para SQL
        
        Argumentos:
            pergunta: Pergunta em linguagem natural
            esquema: Esquema do banco de dados
            
        Retorna:
            Consulta SQL correspondente
        """
        descricao_esquema = self.obter_detalhes_esquema(esquema)
        
        prompt = f"""
        Você é um especialista em SQL que converte perguntas em linguagem natural para consultas SQL válidas.
        Use apenas as tabelas e colunas fornecidas no esquema abaixo.
        Retorne APENAS a consulta SQL sem explicações adicionais.
        
        {descricao_esquema}
        
        Pergunta: {pergunta}
        
        Consulta SQL:
        """
        
        try:
            # Chamar a API Ollama
            start_time = time.time()
            print("Enviando consulta para o Ollama...")
            
            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {
                        'role': 'system', 
                        'content': 'Você é um assistente especializado em converter texto para SQL.'
                    },
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ],
            )
            
            # Extrair a resposta
            sql = response['message']['content'].strip()
            
            # Limpar a resposta para garantir que seja apenas SQL
            # Remover blocos de código markdown se presentes
            if sql.startswith("```sql"):
                sql = sql.replace("```sql", "").replace("```", "").strip()
            elif sql.startswith("```"):
                sql = sql.replace("```", "").strip()
                
            elapsed_time = time.time() - start_time
            print(f"Resposta recebida em {elapsed_time:.2f} segundos")
            
            return sql
            
        except Exception as e:
            print(f"Erro ao chamar Ollama: {e}")
            # Fornecer uma consulta genérica em caso de erro
            return "-- Erro na conversão: não foi possível gerar SQL"