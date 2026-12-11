from controllers.base_controller import BaseController

class JavaScriptController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/javascript/lista_01/ex_01', 'lista_01_ex_01', self.proteger_rota(self.lista_01_ex_01) ),
            ('/javascript/lista_01/ex_02', 'lista_01_ex_02', self.proteger_rota(self.lista_01_ex_02)),
            ('/javascript/lista_01/ex_03','lista_01_ex_03', self.proteger_rota(self.lista_01_ex_03)),
            ('/javascript/lista_01/ex_04','lista_01_ex_04', self.proteger_rota(self.lista_01_ex_04)),
            ('/javascript/lista_01/ex_05','lista_01_ex_05', self.proteger_rota(self.lista_01_ex_05)),
            ('/javascript/lista_01/ex_06','lista_01_ex_06', self.proteger_rota(self.lista_01_ex_06)),
            ('/javascript/lista_01/ex_07','lista_01_ex_07', self.proteger_rota(self.lista_01_ex_07)),
            ('/javascript/lista_01/ex_08','lista_01_ex_08', self.proteger_rota(self.lista_01_ex_08)),
        ]

        super().__init__(app)

    
    def lista_01_ex_01(self):
        return self.renderizar("lista_01/ex_01.html")
    
    def lista_01_ex_02(self):
        return self.renderizar("lista_01/ex_02.html")

    def lista_01_ex_03(self):
        return self.renderizar("lista_01/ex_03.html")

    def lista_01_ex_04(self):
        return self.renderizar("lista_01/ex_04.html")
    
    def lista_01_ex_05(self):
        return self.renderizar("lista_01/ex_05.html")
    
    def lista_01_ex_06(self):
        return self.renderizar("lista_01/ex_06.html")

    def lista_01_ex_07(self):
        return self.renderizar("lista_01/ex_07.html")

    def lista_01_ex_08(self):
        return self.renderizar("lista_01/ex_08.html")
    
    def renderizar(self,pagina):
        from flask import render_template
        return render_template(f"html_javascript/{pagina}")