import bcrypt
from dotenv import load_dotenv
import os
load_dotenv()

#Importa procedures de auditoria e usuarios
from database.sql.procedures.auditoria_procedure import (AuditoriaProcedure,)
from database.sql.procedures.usuarios_procedure import (UsuariosProcedure,)

#Importa triggers de ratelimit e logins
from database.sql.triggers.ratelimit_trigger import (RateLimitTrigger,)
from database.sql.triggers.logins_trigger import (LoginsTrigger,)


class BancoTabelas:

    def __init__(self, banco):

        self.banco = banco
        


    def criar_tabelas(self):

        self._criar_tabela_usuarios()
        self._criar_tabela_logins()
        self._criar_tabela_rate_limit()
        #30/08/2026
        self._criar_tabela_auditoria()

        #06/10/2026
        self._criar_tabela_imagens()
        #12/10/2026
        self.criar_indices()
        #22/10/2026
        self.criar_procedures()

        self.criar_triggers()

        self.usuario_admin()

        



    def _criar_tabela_usuarios(self):

        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS usuarios (

                id INT AUTO_INCREMENT PRIMARY KEY,

                usuario VARCHAR(255) UNIQUE NOT NULL,

                senha VARCHAR(255) NOT NULL,

                data_nascimento DATE NOT NULL,

                perfil VARCHAR(50) NOT NULL DEFAULT 'usuario'

            )
        """)




    def _criar_tabela_logins(self):

        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS logins (

                id INT AUTO_INCREMENT PRIMARY KEY,

                usuario_id INT NOT NULL,

                data_hora TIMESTAMP NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE CASCADE

            )
        """)



    def _criar_tabela_rate_limit(self):

        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS rate_limit (

                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario_id INT NULL,
                ip VARCHAR(45) NOT NULL,
                rota VARCHAR(255) NOT NULL,
                metodo VARCHAR(10) NOT NULL,
                limite VARCHAR(50) NOT NULL,
                data_hora DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,
                motivo VARCHAR(255),
                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE SET NULL
            )
        """)


    def _criar_tabela_auditoria(self):

        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS auditoria (

                id INT AUTO_INCREMENT PRIMARY KEY,

                usuario_id INT NULL,

                acao VARCHAR(50) NOT NULL,

                entidade VARCHAR(50) NOT NULL,

                entidade_id INT NULL,

                descricao VARCHAR(255),

                ip VARCHAR(45),

                data_hora DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE SET NULL

            )
        """)

    def usuario_admin(self):
        senha_admin = os.getenv("ADMIN_PASSWORD")
        if not senha_admin:
            raise ValueError("ADMIN_PASSWORD não configurada.")

        resultado = self.banco.consultar_um(
            """SELECT id FROM usuarios WHERE perfil = %s""",
            ("administrador",)
        )

        if not resultado:

            senha_hash = bcrypt.hashpw(senha_admin.encode(),
            bcrypt.gensalt()).decode()

            self.banco.executar(
                """
                INSERT INTO usuarios
                (
                    usuario,
                    senha,
                    data_nascimento,
                    perfil
                )
                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    "admin@senacrs.com.br",
                    senha_hash,
                    "1990-07-15",
                    "administrador"
                )
            )


    def _criar_tabela_imagens(self):
        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS imagens (
                id INT NOT NULL AUTO_INCREMENT,
                usuario_id INT NOT NULL,
                nome VARCHAR(255) NOT NULL,
                tipo VARCHAR(50) NOT NULL,
                formato VARCHAR(10) NOT NULL,
                tamanho_original INT NOT NULL,
                dados LONGTEXT NOT NULL,
                data_hora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

                PRIMARY KEY (id),

                UNIQUE KEY usuario_imagem (usuario_id),

                CONSTRAINT imagens_ibfk_1
                    FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE CASCADE
            ) ENGINE=InnoDB
            DEFAULT CHARSET=utf8mb4
            COLLATE=utf8mb4_general_ci;
            
                """)
    


    def _criar_indice_se_nao_existir(self, tabela, indice, colunas):
        resultado = self.banco.consultar_um(
            """
            SELECT COUNT(*)
            FROM information_schema.statistics
            WHERE table_schema = DATABASE()
            AND table_name = %s
            AND index_name = %s
            """,
            (tabela, indice)
        )

        if resultado and resultado[0] == 0:
            self.banco.executar(f"CREATE INDEX {indice} ON {tabela} ({colunas})")

    def _criar_indices_usuarios(self):
        self._criar_indice_se_nao_existir("usuarios", "idx_usuarios_perfil", "perfil")

    def _criar_indices_logins(self):
        self._criar_indice_se_nao_existir("logins", "idx_logins_usuario_id", "usuario_id")
        self._criar_indice_se_nao_existir("logins", "idx_logins_data_hora", "data_hora")

    def _criar_indices_rate_limit(self):
        self._criar_indice_se_nao_existir("rate_limit", "idx_rate_limit_ip_rota", "ip, rota")
        self._criar_indice_se_nao_existir("rate_limit", "idx_rate_limit_usuario_id", "usuario_id")
        self._criar_indice_se_nao_existir("rate_limit", "idx_rate_limit_data_hora", "data_hora")

    def _criar_indices_auditoria(self):
        self._criar_indice_se_nao_existir("auditoria", "idx_auditoria_usuario_id", "usuario_id")
        self._criar_indice_se_nao_existir( "auditoria", "idx_auditoria_entidade", "entidade, entidade_id")
        self._criar_indice_se_nao_existir("auditoria", "idx_auditoria_data_hora", "data_hora")

    def _criar_indices_imagens(self):
        self._criar_indice_se_nao_existir("imagens", "idx_imagens_data_hora", "data_hora")

    def criar_indices(self):
        self._criar_indices_usuarios()
        self._criar_indices_logins()
        self._criar_indices_rate_limit()
        self._criar_indices_auditoria()
        self._criar_indices_imagens()

    def criar_procedures(self):
        procedure_auditoria = AuditoriaProcedure(self.banco)
        procedure_auditoria.criar()

        procedure_usuario = UsuariosProcedure(self.banco)
        procedure_usuario.criar_criar_usuario()

        procedure_usuario.criar_alterar_usuario_com_senha()
        procedure_usuario.criar_alterar_usuario_sem_senha()
        

    def criar_triggers(self):
        trigger_rate_limit = RateLimitTrigger(self.banco)
        trigger_rate_limit.criar()

        trigger_logins = LoginsTrigger(self.banco)
        trigger_logins.criar_trg_login_sucesso()
        trigger_logins.criar_trg_login_falha()
