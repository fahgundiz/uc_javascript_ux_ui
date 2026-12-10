from flask import request

from security.brasil_ip import ValidadorIP

def configurar_waf(app):
    validador_ip = ValidadorIP()
    
    #Antes de cada requisicao, aciona verificar_ip
    @app.before_request
    def verificar_ip():
        #Faz a requisicao do IP da maquina
        ip = request.remote_addr

        if not ip:
            return "IP não identificado.", 403
        
        #Se o ip não for válido
        if not validador_ip.ip_autorizado(ip):
            #
            app.logger.warning("IP bloqueado: %s | rota= %s | metodo = %s",
                            ip,
                            request.path,
                            request.method
                            )
            return "Acesso não autorizado.", 403
        
        app.logger.info("IP autorizado: %s | rota = %s",
                        ip,
                        request.path)
