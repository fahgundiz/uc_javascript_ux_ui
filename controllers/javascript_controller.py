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
            # Lista de javascript 01
            ('/javascript/lista_01/lista_01.html','lista_javascript_01', self.proteger_rota(self.lista_javascript_01)),
            # Lista de javascript 02
            ('/javascript/lista_02/lista_02.html','lista_javascript_02', self.proteger_rota(self.lista_javascript_02)),

            ('/javascript/lista_02/ex_01.html', 'lista_02_ex_01', self.proteger_rota(self.lista_02_ex_01)),
            ('/javascript/lista_02/ex_02.html', 'lista_02_ex_02', self.proteger_rota(self.lista_02_ex_02)),
            ('/javascript/lista_02/ex_03.html', 'lista_02_ex_03', self.proteger_rota(self.lista_02_ex_03)),
            ('/javascript/lista_02/ex_04.html', 'lista_02_ex_04', self.proteger_rota(self.lista_02_ex_04)),
            ('/javascript/lista_02/ex_05.html', 'lista_02_ex_05', self.proteger_rota(self.lista_02_ex_05)),
            ('/javascript/lista_02/ex_06.html', 'lista_02_ex_06', self.proteger_rota(self.lista_02_ex_06)),
            ('/javascript/lista_02/ex_07.html', 'lista_02_ex_07', self.proteger_rota(self.lista_02_ex_07)),
            ('/javascript/lista_02/ex_08.html', 'lista_02_ex_08', self.proteger_rota(self.lista_02_ex_08)),

            # Lista de javascript 03
            ('/javascript/lista_03/lista_03.html','lista_javascript_03', self.proteger_rota(self.lista_javascript_03)),

            ('/javascript/lista_03/ex_01.html', 'lista_03_ex_01', self.proteger_rota(self.lista_03_ex_01)),
            ('/javascript/lista_03/ex_02.html', 'lista_03_ex_02', self.proteger_rota(self.lista_03_ex_02)),
            ('/javascript/lista_03/ex_03.html', 'lista_03_ex_03', self.proteger_rota(self.lista_03_ex_03)),
            ('/javascript/lista_03/ex_04.html', 'lista_03_ex_04', self.proteger_rota(self.lista_03_ex_04)),
            ('/javascript/lista_03/ex_05.html', 'lista_03_ex_05', self.proteger_rota(self.lista_03_ex_05)),
            ('/javascript/lista_03/ex_06.html', 'lista_03_ex_06', self.proteger_rota(self.lista_03_ex_06)),
            ('/javascript/lista_03/ex_07.html', 'lista_03_ex_07', self.proteger_rota(self.lista_03_ex_07)),
            ('/javascript/lista_03/ex_08.html', 'lista_03_ex_08', self.proteger_rota(self.lista_03_ex_08)),
            ('/javascript/lista_03/ex_09.html', 'lista_03_ex_09', self.proteger_rota(self.lista_03_ex_09)),
            ('/javascript/lista_03/ex_10.html', 'lista_03_ex_10', self.proteger_rota(self.lista_03_ex_10)),
            ('/javascript/lista_03/ex_11.html', 'lista_03_ex_11', self.proteger_rota(self.lista_03_ex_11)),
            ('/javascript/lista_03/ex_12.html', 'lista_03_ex_12', self.proteger_rota(self.lista_03_ex_12)),
            ('/javascript/lista_03/ex_13.html', 'lista_03_ex_13', self.proteger_rota(self.lista_03_ex_13)),
            ('/javascript/lista_03/ex_14.html', 'lista_03_ex_14', self.proteger_rota(self.lista_03_ex_14)),
            ('/javascript/lista_03/ex_15.html', 'lista_03_ex_15', self.proteger_rota(self.lista_03_ex_15)),

            # Lista de javascript 04
            ('/javascript/lista_04/lista_04.html','lista_javascript_04', self.proteger_rota(self.lista_javascript_04)),


            # Lista de javascript 05
            ('/javascript/lista_05/lista_05.html','lista_javascript_05', self.proteger_rota(self.lista_javascript_05)),

            ('/javascript/lista_05/ex_01.html', 'lista_05_ex_01', self.proteger_rota(self.lista_05_ex_01)),
            ('/javascript/lista_05/ex_02.html', 'lista_05_ex_02', self.proteger_rota(self.lista_05_ex_02)),
            ('/javascript/lista_05/ex_03.html', 'lista_05_ex_03', self.proteger_rota(self.lista_05_ex_03)),
            ('/javascript/lista_05/ex_04.html', 'lista_05_ex_04', self.proteger_rota(self.lista_05_ex_04)),
            ('/javascript/lista_05/ex_05.html', 'lista_05_ex_05', self.proteger_rota(self.lista_05_ex_05)),
            ('/javascript/lista_05/ex_06.html', 'lista_05_ex_06', self.proteger_rota(self.lista_05_ex_06)),
            ('/javascript/lista_05/ex_07.html', 'lista_05_ex_07', self.proteger_rota(self.lista_05_ex_07)),
            ('/javascript/lista_05/ex_08.html', 'lista_05_ex_08', self.proteger_rota(self.lista_05_ex_08)),
            ('/javascript/lista_05/ex_09.html', 'lista_05_ex_09', self.proteger_rota(self.lista_05_ex_09)),
            ('/javascript/lista_05/ex_10.html', 'lista_05_ex_10', self.proteger_rota(self.lista_05_ex_10)),
            ('/javascript/lista_05/ex_11.html', 'lista_05_ex_11', self.proteger_rota(self.lista_05_ex_11)),
            ('/javascript/lista_05/ex_12.html', 'lista_05_ex_12', self.proteger_rota(self.lista_05_ex_12)),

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

    def lista_javascript_01(self):
        return self.renderizar("lista_01/lista_01.html")
    # ================ LISTA 02 =====================
    def lista_javascript_02(self):
        return self.renderizar("lista_02/lista_02.html")
    
    def lista_02_ex_01(self):
        return self.renderizar("lista_02/ex_01.html")

    def lista_02_ex_02(self):
        return self.renderizar("lista_02/ex_02.html")
    
    def lista_02_ex_03(self):
        return self.renderizar("lista_02/ex_03.html")

    def lista_02_ex_04(self):
        return self.renderizar("lista_02/ex_04.html")

    def lista_02_ex_05(self):
        return self.renderizar("lista_02/ex_05.html")

    def lista_02_ex_06(self):
        return self.renderizar("lista_02/ex_06.html")

    def lista_02_ex_07(self):
        return self.renderizar("lista_02/ex_07.html")

    def lista_02_ex_08(self):
        return self.renderizar("lista_02/ex_08.html")

    # ================ LISTA 03 =====================
    def lista_javascript_03(self):
        return self.renderizar("lista_03/lista_03.html")

    def lista_03_ex_01(self):
        return self.renderizar("lista_03/ex_01.html")

    def lista_03_ex_02(self):
        return self.renderizar("lista_03/ex_02.html")
    
    def lista_03_ex_03(self):
        return self.renderizar("lista_03/ex_03.html")

    def lista_03_ex_04(self):
        return self.renderizar("lista_03/ex_04.html")

    def lista_03_ex_05(self):
        return self.renderizar("lista_03/ex_05.html")

    def lista_03_ex_06(self):
        return self.renderizar("lista_03/ex_06.html")

    def lista_03_ex_07(self):
        return self.renderizar("lista_03/ex_07.html")

    def lista_03_ex_08(self):
        return self.renderizar("lista_03/ex_08.html")
    
    def lista_03_ex_09(self):
        return self.renderizar("lista_03/ex_09.html")

    def lista_03_ex_10(self):
        return self.renderizar("lista_03/ex_10.html")

    def lista_03_ex_11(self):
        return self.renderizar("lista_03/ex_11.html")
    
    def lista_03_ex_12(self):
        return self.renderizar("lista_03/ex_12.html")

    def lista_03_ex_13(self):
        return self.renderizar("lista_03/ex_13.html")

    def lista_03_ex_14(self):
        return self.renderizar("lista_03/ex_14.html")

    def lista_03_ex_15(self):
        return self.renderizar("lista_03/ex_15.html")

    # ================ LISTA 04 =====================
    def lista_javascript_04(self):
        return self.renderizar("lista_04/lista_04.html")

    # ================ LISTA 05 =====================
    def lista_javascript_05(self):
        return self.renderizar("lista_05/lista_05.html")

    def lista_05_ex_01(self):
        return self.renderizar("lista_05/ex_01.html")

    def lista_05_ex_02(self):
        return self.renderizar("lista_05/ex_02.html")

    def lista_05_ex_03(self):
        return self.renderizar("lista_05/ex_03.html")

    def lista_05_ex_04(self):
        return self.renderizar("lista_05/ex_04.html")

    def lista_05_ex_05(self):
        return self.renderizar("lista_05/ex_05.html")

    def lista_05_ex_06(self):
        return self.renderizar("lista_05/ex_06.html")

    def lista_05_ex_07(self):
        return self.renderizar("lista_05/ex_07.html")

    def lista_05_ex_08(self):
        return self.renderizar("lista_05/ex_08.html")

    def lista_05_ex_09(self):
        return self.renderizar("lista_05/ex_09.html")

    def lista_05_ex_10(self):
        return self.renderizar("lista_05/ex_10.html")

    def lista_05_ex_11(self):
        return self.renderizar("lista_05/ex_11.html")

    def lista_05_ex_12(self):
        return self.renderizar("lista_05/ex_12.html")
    
    # ============= METODO PARA RENDERIZAR TEMPLATES =====================
    def renderizar(self,pagina):
        from flask import render_template
        return render_template(f"html_javascript/{pagina}")