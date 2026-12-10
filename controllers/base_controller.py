from flask import session, redirect, url_for, abort
from functools import wraps


class BaseController:
    def __init__(self, app):
        self.app = app

        if hasattr(self, 'rotas'):
            self.criar_rotas()

    def criar_rotas(self):
        for rota in self.rotas:
            if len(rota) == 3:
                endereco_url, nome_rota, funcao_resposta = rota
                self.app.add_url_rule(endereco_url, nome_rota, funcao_resposta)
            elif len(rota) == 4:
                endereco_url, nome_rota, funcao_resposta, metodos = rota
                self.app.add_url_rule(endereco_url, nome_rota, funcao_resposta, methods = metodos)
            elif len(rota) == 5:
                #Adiciona o parametro perfil: usuario ou administrador
                endereco_url, nome_rota, funcao_resposta, metodos, perfil = rota
                #Cria  a funcao protegida -> com o metodo proteger_rota com parametros funcao_resposta e perfil.
                funcao_protegida = self.proteger_rota(funcao_resposta, perfil)
                self.app.add_url_rule(endereco_url, nome_rota, funcao_protegida, methods = metodos)

    #Método proteger rotas
    def proteger_rota(self, funcao, perfil = None):
        #Faz com que a funcao passada como parametro receba os mesmos metodos, evita erro do jinja
        @wraps(funcao)
        def rota_protegida(*args,**kwargs):
            #se o usuario não estiver logado, redireciona para pagina de login
            if not session.get("usuario_logado"):
                return redirect(url_for("login"))
            #se o perfil for diferente de None
            if perfil is not None and perfil != "autenticado":
                #Se o usuario for diferente do perfil
                if session.get("perfil_logado") != perfil:
                    #mostra o erro 403
                    abort(403)
            return funcao(*args, **kwargs)
        return rota_protegida