from controllers.base_controller import BaseController
from flask import render_template

class JavaScriptController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/javascript/ex_01', 'ex_01', self.proteger_rota(self.ex_01) ),
            ('/javascript/ex_02', 'ex_02', self.proteger_rota(self.ex_02)),
            ('/javascript/ex_03','ex_03', self.proteger_rota(self.ex_03)),
            ('/javascript/ex_04','ex_04', self.proteger_rota(self.ex_04)),
            ('/javascript/ex_05','ex_05', self.proteger_rota(self.ex_05)),
        ]

        super().__init__(app)

    
    def ex_01(self):
        return render_template("html_javascript/ex_01.html")
    
    def ex_02(self):
        return render_template("html_javascript/ex_02.html")

    def ex_03(self):
        return render_template("html_javascript/ex_03.html")

    def ex_04(self):
        return render_template("html_javascript/ex_04.html")
    
    def ex_05(self):
        return render_template("html_javascript/ex_05.html")