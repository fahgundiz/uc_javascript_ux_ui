import mysql.connector
import mysql.connector #permite a conexão com o banco
from mysql.connector import Error #importa os Erros especificos do MySQL
from dotenv import load_dotenv #biblioteca que permite ler um arquivo .env 
import os  #Serve para ler as variaveis do .env

load_dotenv() #Carrega as variáveis do .env

class BancoMySQL: #Cria a classe do Banco
    def __init__(self, nome_banco = None):
        nome_banco = nome_banco or os.getenv("DB_NAME") 
        try:#Primeira conexão (sem database) para checar se existe o banco
            conexao = mysql.connector.connect(#Cria conexao e atribui os parametros
                host = os.getenv("DB_HOST"),
                user= os.getenv("DB_USER"),
                password= os.getenv("DB_PASSWORD"),
                port= int(os.getenv("DB_PORT")),
                use_pure=True
            )

            cursor = conexao.cursor() #o cursor é a ferramenta que executa os comandos sql, enquanto a conexao é o canal
            cursor.execute(#Procura quantos bancos existem com o nome = nome_banco
                """SELECT COUNT(*) FROM information_schema.SCHEMATA 
                    WHERE SCHEMA_NAME = %s""", (nome_banco,)) #cursor verifica se existe o banco

            num_results = cursor.fetchone()[0] #cursor.fetchone() pega a linha do resultado da query, uma tupla (0,) ou (1,) o [0] pega o primeiro e unico valor
            if num_results == 0:
                cursor.execute(f"CREATE DATABASE `{nome_banco}`")
                print(f"Banco de dados '{nome_banco}' criado com sucesso")

            cursor.close() #fecha a conexao com o cursor
            conexao.close() #fecha conexao

            self.conexao = mysql.connector.connect(#conexão real
                host= os.getenv("DB_HOST"),
                user= os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=nome_banco,
                port=int(os.getenv("DB_PORT")),
                use_pure=True

            )
            self.cursor = self.conexao.cursor(buffered=True)
        
        except Error as e:
            print(f"Erro ao conectar ao MySQL: {e}")
            raise 

    # def executar(self, sql, parametros=None):
    #     self.cursor.execute(sql, parametros or ()) 
    #     self.conexao.commit()

    def executar(self, sql, parametros=None):
        try:
            self.cursor.execute(sql, parametros or ())
            self.conexao.commit()
        except Exception:
            self.conexao.rollback()
            raise

    def consultar(self, sql, parametros= None):
        self.conexao.commit()
        self.cursor.execute(sql,parametros or ())
        return self.cursor.fetchall()
    
    def consultar_um(self, sql, parametros=None):
        #Inicia a conexao e o cursor como vazios
        conexao = None
        cursor = None

        try:
            #Cria uma nova conexão
            conexao = mysql.connector.connect(
                host= os.getenv("DB_HOST"),
                user = os.getenv("DB_USER"),
                password = os.getenv("DB_PASSWORD"),
                database = os.getenv("DB_NAME"),
                port =int(os.getenv("DB_PORT","3306")),
                connection_timeout = 10,
                use_pure=True
                

            )

            cursor = conexao.cursor(buffered=True)
            cursor.execute(sql, parametros or ())
            return cursor.fetchone()
        
        finally:
            if cursor is not None:
                cursor.close()

            if conexao is not None and conexao.is_connected():
                conexao.close()
    
    def fechar(self):
        if self.cursor: #se o cursor estiver aberto
            self.cursor.close()
        
        if self.conexao:
            self.conexao.close()

    def __del__(self):
        try:
            self.fechar()
        except Exception:
            pass