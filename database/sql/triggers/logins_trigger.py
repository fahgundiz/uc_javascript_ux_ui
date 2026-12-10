class LoginsTrigger:
    def __init__(self, banco):
        self.banco = banco

    def criar_trg_login_sucesso(self):
        #Cria o nome da trigger
        nome = "trg_logins_sucesso"

        #consulta e verifica se a trigger existe
        existente = self.banco.consultar_um(
            """
            SELECT COUNT(*)
            FROM information_schema.triggers

            WHERE trigger_schema = DATABASE()
            AND trigger_name = %s
""", (nome,))

        #information_schema -> Banco de dados que guarda a estrutura do servidor como bancos, colunas, indices, triggers...
        #information_schema.trigger -> acessa a tabela triggers dessa estrutura do servidor
        #trigger_schema -> nome do banco onde a trigger está
        #DATABASE () -> Retorna o nome do banco selecionado

        #Verifica se existe a trigger, se existir retorna None e nao faz nada
        if existente and existente[0] > 0:
            return

        self.banco.executar("""
            CREATE TRIGGER trg_logins_sucesso
            AFTER INSERT ON logins
            FOR EACH ROW

            INSERT INTO auditoria (
                usuario_id,
                acao,
                entidade,
                entidade_id,
                descricao,
                ip
            )

            VALUES (
                NEW.usuario_id,
                'LOGIN_SUCESSO',
                'LOGIN',
                NEW.usuario_id,
                'Sucesso no login',
                SUBSTRING_INDEX(USER(), '@', -1)
            )

""")

    def criar_trg_login_falha(self):
        nome = "trg_logins_falha"

        existente = self.banco.consultar_um("""
            SELECT COUNT(*)
            FROM information_schema.triggers

            WHERE trigger_schema = DATABASE()
            AND trigger_name = %s
""",(nome,))

        if existente and existente[0] > 0:
            return

        self.banco.executar("""
            CREATE TRIGGER trg_logins_falha
            AFTER INSERT ON logins
            FOR EACH ROW

            INSERT INTO auditoria (
                usuario_id,
                acao,
                entidade,
                entidade_id,
                descricao,
                ip
            )

            VALUES (
                NEW.usuario_id,
                'LOGIN_FALHA',
                'LOGIN',
                NEW.usuario_id,
                'Falha no login',
                SUBSTRING_INDEX(USER(), '@', -1)
            )

""")

