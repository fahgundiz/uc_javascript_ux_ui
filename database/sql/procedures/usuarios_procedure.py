class UsuariosProcedure:
    def __init__(self, banco):
        self.banco = banco

    def criar_criar_usuario(self):
        sql = """
            CREATE PROCEDURE criar_usuario(
                IN p_usuario VARCHAR(255),
                IN p_senha VARCHAR(255),
                IN p_data_nascimento DATE,
                IN p_perfil VARCHAR(50),
                OUT p_id INT
            )

                BEGIN
                    INSERT INTO usuarios (usuario, senha, data_nascimento, perfil)
                    VALUES (p_usuario, p_senha, p_data_nascimento, p_perfil);
                    SET p_id = LAST_INSERT_ID();
                END     
"""
        cursor = self.banco.conexao.cursor()

        try:
            cursor.execute("DROP PROCEDURE IF EXISTS criar_usuario")

            cursor.execute(sql)
            self.banco.conexao.commit()
        
        except Exception:
            self.banco.conexao.rollback()
            raise

        finally:
            cursor.close()

    def criar_alterar_usuario_com_senha(self):
        sql = """
            CREATE PROCEDURE alterar_usuario_com_senha(
                IN p_id INT,
                IN p_usuario VARCHAR(255),
                IN p_senha VARCHAR(255),
                IN p_data_nascimento DATE,
                IN p_perfil VARCHAR(50)
            )

            BEGIN
                UPDATE usuarios 
                
                SET 

                    usuario = p_usuario,
                    senha = p_senha,
                    data_nascimento = p_data_nascimento,
                    perfil = p_perfil

                WHERE id = p_id;
            END
"""
        cursor = self.banco.conexao.cursor()

        try:
            cursor.execute("DROP PROCEDURE IF EXISTS alterar_usuario_com_senha")

            cursor.execute(sql)

            self.banco.conexao.commit()

        except Exception:
            self.banco.conexao.rollback()
            raise

        finally:
            cursor.close()

    def criar_alterar_usuario_sem_senha(self):
        sql = """
            CREATE PROCEDURE alterar_usuario_sem_senha(
                IN p_id INT,
                IN p_usuario VARCHAR(255),
                IN p_data_nascimento DATE,
                IN p_perfil VARCHAR(50)
            )

            BEGIN 
                UPDATE usuarios

                SET
                    usuario = p_usuario,
                    data_nascimento = p_data_nascimento,
                    perfil = p_perfil
                
                WHERE id = p_id;
            END
"""
        #criar o cursor
        cursor = self.banco.conexao.cursor()

        try:
            #Exclui a procedure se ela existir
            cursor.execute("DROP PROCEDURE IF EXISTS alterar_usuario_sem_senha")
            #Cria a procedure
            cursor.execute(sql)

            #faz o commit do update
            self.banco.conexao.commit()

        except Exception:
            self.banco.conexao.rollback()
            raise

        finally:
            cursor.close()