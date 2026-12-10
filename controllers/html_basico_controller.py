from flask import render_template, session
from controllers.base_controller import BaseController

class HTMLBasicoController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/','home',self.proteger_rota(self.pagina_inicial)),
        ]

        super().__init__(app)

    
    def pagina_inicial(self):
        usuario_email = session["usuario"]
        return render_template("home.html", usuario_email = usuario_email)
     