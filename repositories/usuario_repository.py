from database.connection import BancoMySQL

class UsuarioRepository:
    def __init__(self, banco):
        self.db = banco

    #Busca por um usuario unico pelo Nome de usuario
    def buscar_por_usuario(self, usuario):
        return self.db.consultar_um(
            """
                SELECT
                    id,
                    usuario,
                    senha,
                    data_nascimento,
                    perfil
                FROM usuarios
                WHERE usuario = %s
            """,
            (usuario,)
        )

    #Busca por usuário pelo seu id
    def buscar_por_id(self, usuario_id):
        comando_sql = """
                            SELECT
                                id,
                                usuario,
                                data_nascimento,
                                perfil
                            FROM usuarios
                            WHERE id = %s"""
        return self.db.consultar_um(comando_sql, (usuario_id,))

    #Cria um novo usuario
    # def criar(
    #     self,
    #     usuario,
    #     senha_hash,
    #     data_nascimento,
    #     perfil="usuario"
    # ):
    #     self.db.executar(
    #         """
    #             INSERT INTO usuarios
    #             (
    #                 usuario,
    #                 senha,
    #                 data_nascimento,
    #                 perfil
    #             )
    #             VALUES
    #             (
    #                 %s,
    #                 %s,
    #                 %s,
    #                 %s
    #             )
    #         """,
    #         (
    #             usuario,
    #             senha_hash,
    #             data_nascimento,
    #             perfil
    #         )
    #     )
    #     #Retorna o ID do usuário criado
    #     return self.db.cursor.lastrowid

    #Novo metodo criar usando procedure
    def criar(self, usuario, senha_hash, data_nascimento, perfil="usuario"):
        try:
            resultado = self.db.cursor.callproc(
                "criar_usuario",
                (usuario, senha_hash, data_nascimento, perfil, 0)#O valor zero é um placeholder, pois o banco preenche
            )
            
            for conjunto in self.db.cursor.stored_results():
                conjunto.fetchall()
                conjunto.close()

            self.db.conexao.commit()
            return resultado[4]

        except Exception:
            self.db.conexao.rollback()
            raise

    #Atualiza registro de usuario
    # def atualizar(self, usuario_id, usuario, data_nascimento, perfil, senha_hash=None):
    #     if senha_hash:
    #         self.db.executar("""
    #                             UPDATE usuarios
    #                             SET
    #                                 usuario = %s,
    #                                 senha = %s,
    #                                 data_nascimento = %s,
    #                                 perfil = %s,
    #                             WHERE id = %s""", (usuario,senha_hash, data_nascimento, perfil,usuario_id))
    #     else:
    #         self.db.executar("""
    #                         UPDATE usuarios
    #                         SET
    #                             usuario = %s,
    #                             data_nascimento = %s,
    #                             perfil = %s
    #                         WHERE id = %s
    #                         """, (usuario, data_nascimento, perfil, usuario_id))

    def atualizar(self, usuario_id, usuario, data_nascimento,perfil, senha_hash = None):
        if senha_hash:
            try:
                #nome da procedure
                procedure = "alterar_usuario_com_senha"
                parametros = (usuario_id, usuario, data_nascimento, perfil, senha_hash)

                resultado = self.db.cursor.callproc(procedure, parametros)

                self.db.conexao.commit()
            except Exception:
                self.db.conexao.rollback()
                raise
        else:
            try:
                procedure = "alterar_usuario_sem_senha"
                parametros = (usuario_id, usuario, data_nascimento, perfil)

                resultado = self.db.cursor.callproc(procedure, parametros)

                self.db.conexao.commit()

            except Exception:
                self.db.conexao.rollback()
                raise

    #Excluir um usuário pelo seu id
    def excluir (self,usuario_id):
        self.db.executar("""
            DELETE FROM usuarios
            WHERE id = %s""",(usuario_id,))

    #Verifica se um usuário já existe e retorna verdadeiro ou falso
    def existe(self, usuario):
        resultado = self.db.consultar_um(
            """
                SELECT id
                FROM usuarios
                WHERE usuario = %s
            """,
            (usuario,)
        )

        return resultado is not None

    #Método para atualizar o próprio perfil
    def atualizar_perfil(self, usuario_id, usuario, data_nascimento, senha_hash = None):
        #Se tiver senha com hash altera a senha
        if senha_hash:
            self.db.executar(
                """
                UPDATE usuarios
                SET
                    usuario = %s,
                    senha = %s,
                    data_nascimento = %s
                WHERE id = %s
                """,(usuario, senha_hash, data_nascimento, usuario_id) 
            )
        else:
            self.db.executar(
                """
                UPDATE usuarios
                SET
                    usuario = %s,
                    data_nascimento = %s
                WHERE id = %s
                """, (usuario, data_nascimento, usuario_id)
            )

    #Método para listar todos os usuários do banco
    def listar_todos(self):
        return self.db.consultar(
            """
                SELECT 
                    id,
                    usuario,
                    data_nascimento,
                    perfil
                FROM usuarios
                ORDER BY id
            """
        )

    #Método para salvar a imagem no banco, caso já exista, atualiza a nova imagem
    def salvar_imagem(self, usuario_id, imagem):
        sql = """
            INSERT INTO imagens(
                usuario_id,
                nome,
                tipo,
                formato,
                tamanho_original,
                dados
            )
            VALUES (
                %s,
                %s,
                %s,
                %s,
                %s,
                %s
            )
            ON DUPLICATE KEY UPDATE
                nome = VALUES(nome),
                tipo = VALUES(tipo),
                formato = VALUES(formato),
                tamanho_original = VALUES(tamanho_original),
                dados = VALUES(dados),
                data_hora = CURRENT_TIMESTAMP
"""
        self.db.executar(sql, (usuario_id, imagem["nome"], imagem["tipo"], imagem["formato"], imagem["tamanho_original"], imagem["dados"]))

    #método para buscar imagem do banco
    def buscar_imagem(self, usuario_id):
        sql = """
            SELECT 
                nome,
                tipo,
                dados
                
            FROM imagens
            WHERE usuario_id = %s
"""

        return self.db.consultar_um(sql, (usuario_id,))
        