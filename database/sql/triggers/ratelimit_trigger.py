class RateLimitTrigger:
    def __init__(self, banco):
        self.banco = banco

    def criar(self):
        nome = "trg_rate_limit"

        existente = self.banco.consultar_um(
            """
            SELECT COUNT(*)
            FROM information_schema.triggers

            WHERE trigger_schema = DATABASE()
            AND trigger_name = %s
            """, (nome,)
        )

        if existente and existente[0] > 0:
            return
        
        self.banco.executar(
            """
            CREATE TRIGGER trg_rate_limit
            AFTER INSERT ON rate_limit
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
                'RATE_LIMIT',
                'SEGURANCA',
                NEW.id,
                LEFT(
                    CONCAT(
                        'Bloqueio de IP: ', NEW.ip,
                        'Rota: ', NEW.rota,
                        'Método: ', NEW.metodo,
                        'Limite: ', NEW.limite,
                        'Motivo: ',
                        COALESCE(NEW.motivo, 'Não informado')
                    ),
                    255
                ),
                NEW.ip
            )
"""
        )