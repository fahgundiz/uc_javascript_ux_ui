from controllers.base_controller import BaseController
from flask import render_template

class JavaScriptController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/javascript/lista_01/ex_01', 'lista_01_ex_01', self.proteger_rota(self.lista_01_ex_01) ),
            ('/javascript/lista_01/ex_02', 'lista_01_ex_02', self.proteger_rota(self.lista_01_ex_02)),
            ('/javascript/lista_01/ex_03','lista_01_ex_03', self.proteger_rota(self.lista_01_ex_03)),
            ('/javascript/lista_01/ex_04','lista_01_ex_04', self.proteger_rota(self.lista_01_ex_04)),
            ('/javascript/lista_01/ex_05','lista_01_ex_05', self.proteger_rota(self.lista_01_ex_05)),
            ('/javascript/lista_01/ex_06','lista_01_ex_06', self.proteger_rota(self.lista_01_ex_06)),
        ]

        super().__init__(app)

    
    def lista_01_ex_01(self):
        return render_template("html_javascript/ex_01.html")
    
    def lista_01_ex_02(self):
        return render_template("html_javascript/ex_02.html")

    def lista_01_ex_03(self):
        return render_template("html_javascript/ex_03.html")

    def lista_01_ex_04(self):
        return render_template("html_javascript/ex_04.html")
    
    def lista_01_ex_05(self):
        return render_template("html_javascript/ex_05.html")
    
    def lista_01_ex_06(self):
        return render_template("html_javascript/ex_06.html")