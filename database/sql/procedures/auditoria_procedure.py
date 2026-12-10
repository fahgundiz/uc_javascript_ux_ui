class AuditoriaProcedure:
    def __init__(self, banco):
        self.banco = banco

    def criar(self):
        sql = """
        CREATE PROCEDURE registrar_auditoria(
            IN p_usuario_id INT,
            IN p_acao VARCHAR(50),
            IN p_entidade VARCHAR(50),
            IN p_entidade_id INT,
            IN p_descricao VARCHAR(255),
            IN p_ip VARCHAR(45),
            OUT p_id INT
        )
        BEGIN

            INSERT INTO auditoria (
                usuario_id,
                acao,
                entidade,
                entidade_id,
                descricao,
                ip
            )
            VALUES (
                p_usuario_id,
                p_acao,
                p_entidade,
                p_entidade_id,
                p_descricao,
                p_ip
            );

            SET p_id = LAST_INSERT_ID();

        END
"""

        cursor = self.banco.conexao.cursor()

        try:
            cursor.execute(
                "DROP PROCEDURE IF EXISTS registrar_auditoria"
            )

            # 2. ESSA É A CORREÇÃO: Consome os pacotes pendentes do DROP no MySQL
            while cursor.nextset():
                pass
            
            cursor.execute(sql)
            self.banco.conexao.commit()

        except Exception:
            self.banco.conexao.rollback()
            raise

        finally:
            cursor.close()