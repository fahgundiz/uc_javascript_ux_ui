from flask import render_template, request, redirect, url_for, session, send_file, Response


from controllers.base_controller import BaseController
from database.connection import BancoMySQL
from repositories.usuario_repository import UsuarioRepository
from repositories.auditoria_repository import AuditoriaRepository

from services.auditoria_service import AuditoriaService
from services.usuario_service import UsuarioService

#importa a classe Workbook do módulo openpyxl
from openpyxl import Workbook
#Importa a classe Font do módulo openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
#Importa a conversao de numero para letra
from openpyxl.utils import get_column_letter
from io import BytesIO

#Importa as bibliotecas do PDF
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

#Importa o tratamento das imagens
from services.imagem_service import ImagemService
import base64

from datetime import datetime

class UsuarioController(BaseController):
    def __init__(self, app):
        #Cria as rotas 
        self.rotas = [
            #rota do usuarios
            ('/usuarios','usuarios',self.listar,['GET'],'administrador'),

            ('/usuarios/cadastrar','cadastrar_usuario',self.cadastrar, ['GET','POST'], 'administrador'),

            ('/usuarios/editar/<int:usuario_id>','editar_usuario',self.editar,['GET', 'POST'],'administrador' ),

            ('/usuarios/excluir/<int:usuario_id>','excluir_usuario', self.excluir, ['POST'],'administrador'),

            ('/usuarios/excluir/<int:usuario_id>','confirmar_exclusao_usuario',self.confirmar_exclusao, ['GET'],'administrador'),
            
            ('/perfil', 'perfil', self.editar_perfil, ['GET', 'POST'], 'autenticado'),
            
            ('/usuarios/excel', 'usuarios_excel', self.exportar_excel_usuarios, ['GET'], 'administrador'),

            ('/usuarios/pdf', 'usuarios_pdf', self.exportar_pdf_usuarios, ['GET'], 'administrador'),

            ('/perfil/imagem', 'imagem_perfil', self.proteger_rota(self.imagem_perfil), ['GET'], 'autenticado'),
        ]
        super().__init__(app)

        #cria o atributo do banco
        self.db = BancoMySQL()

        #Cria o atributo imagem_service para tratar a imagem
        self.imagem_service = ImagemService()
        #Cria o atributo do usuario repositorio -> que recebe o banco como herança
        self.usuario_repository = UsuarioRepository(self.db)

        #cria o atributo do usuario serviços -> que recebe o usuario repositorio como herança
        self.usuario_service = UsuarioService(self.usuario_repository)

        #cria o atributo auditoria repositorio -> recebe o banco como herança
        self.auditoria_repository = AuditoriaRepository(self.db)

        #Cria o atributo auditoria service -> recebe o repositorio como herança
        self.auditoria_service = AuditoriaService(self.auditoria_repository)
    
    #Cria o método listar -> lista todos os usuários do banco
    def listar(self):
        usuarios = self.usuario_service.listar_todos()

        for usuario in usuarios:
            usuario_id = usuario[0]
        
        print("Arrrumar o listar usuarios para incluir a imagem correspondente de cada usuário")

        return render_template(
            "html_usuarios/usuarios.html",
            usuarios = usuarios
        )
    
    #Método cadastrar usuários
    def cadastrar(self):
        #Caso o método seja POST
        if request.method == 'POST':
            #Pede os dados do formulário através de request.form.get("dado")
            nome_usuario = request.form.get("usuario")
            senha = request.form.get("senha")
            confirmar_senha = request.form.get("confirmar_senha")
            data_nascimento = request.form.get("nascimento")
            perfil = request.form.get("perfil")

            #Caso pelo menos 1 campo não tenha sido preenchido
            if (not nome_usuario or not senha or not confirmar_senha or not data_nascimento or not perfil):
                return render_template(
                    "html_usuarios/cadastrar_usuario.html",
                    erro = "Preencha todos os campos.",
                    dados = request.form
                )
            #Caso as senhas sejam diferentes
            if senha != confirmar_senha:
                return render_template(
                    "html_usuarios/cadastrar_usuario.html",
                    erro = "As senhas não coincidem.",
                    dados = request.form
                    )
           
            try:
                #Tenta cadastrar o usuário pelo método cadastrar de usuario service
                usuario_id =  self.usuario_service.cadastrar(
                    usuario=nome_usuario,
                    senha = senha,
                    data_nascimento= data_nascimento,
                    perfil = perfil
                )

                #Registra na auditoria
                self.auditoria_service.registrar(
                    usuario_id= session.get("usuario_id"),
                    acao= "CADASTRO",
                    entidade= "USUARIO",
                    entidade_id= usuario_id,
                    descricao="Usuário cadastrado pelo administrador",
                    ip= request.remote_addr
                    
                )

            except ValueError as e:
                return render_template(
                    "html_usuarios/cadastrar_usuario.html",
                    erro = str(e),
                    dados = request.form
                )
            
            return redirect(url_for("usuarios"))

        #Se o método for GET apenas carrega a pagina de cadastrar_usuario
        return render_template("html_usuarios/cadastrar_usuario.html")

    #Método para editar um usuário
    def editar(self, usuario_id):
        #Primeiro busca o usuário pelo ID
        usuario = self.usuario_service.buscar_por_id(usuario_id)

        #Caso não exista retorna o erro, e o 404
        if not usuario:
            return "Usuário não encontrado", 404

        
        if request.method == 'POST':
            #Pega todos os dados atraves de request.form.get("campo")
            nome_usuario = request.form.get("usuario")
            data_nascimento = request.form.get("nascimento")
            perfil = request.form.get("perfil")
            senha = request.form.get("senha")
            confirmar_senha = request.form.get("confirmar_senha")

            #Se não tiver preenchido nome, data ou perfil
            if (not nome_usuario or not data_nascimento or not perfil):
                return render_template(
                    "html_usuarios/editar.html",
                    usuario = usuario,
                    erro = "preencha todos os campos"
                )

            #Se preencher senha ou confirmar senha
            if senha or confirmar_senha:
                #Caso elas sejam diferentes, carrega o template editar com os erros
                if senha != confirmar_senha:
                    return render_template(
                        "html_usuarios/editar.html",
                        usuario = usuario,
                        erro = "As senhas não coincidem"
                    )
                
            #BUsca a imagem
            imagem = request.files.get("imagem")

            #Se tudo estiver correto chega no try
            try:
                dados_imagem = None

                #Se existe imagem e o arquivo dela
                if imagem and imagem.filename:
                    dados_imagem = self.imagem_service.validar(imagem)

                #Tenta atualizar o usuário
                self.usuario_service.atualizar(
                    usuario_id = usuario_id,
                    usuario = nome_usuario,
                    data_nascimento = data_nascimento,
                    perfil = perfil,
                    senha = senha,
                    imagem=dados_imagem
                )

                #Cria uma lista com as alterações
                alteracoes = []

                #Caso o nome de usuário seja alterado
                if usuario[1] != nome_usuario:
                    alteracoes.append(
                        f"Usuário alterado de "
                        f"'{usuario[1]}' para"
                        f"'{nome_usuario}'"
                        )

                #Caso a data de nascimento seja alterada
                if str(usuario[2]) != str(data_nascimento):
                    alteracoes.append(
                        f"Data de nascimento alterada de"
                        f"'{usuario[2]}' para "
                        f"'{data_nascimento}'"
                    )

                #Caso o perfil de usuário tenha sido alterado como usuario para administrador
                if usuario[3] != perfil:
                    alteracoes.append(
                        f"Perfil alterado de "
                        f"'{usuario[3]}' para "
                        f"'{perfil}'"
                    )

                if dados_imagem:
                    alteracoes.append(f"Imagem alterada para '{dados_imagem['nome']}'")
                
                #Caso a senha tenha sido preenchida, significa que foi alterada
                if senha:
                    alteracoes.append("Senha alterada")

                #Caso existam alterações, transforma numa string chamada descricao
                if alteracoes:
                    descricao = "; ".join(alteracoes)

                    #registra na auditoria as alterações do usuario
                    self.auditoria_service.registrar(
                        usuario_id=session.get("usuario_id"),
                        acao= "ALTERACAO",
                        entidade= "USUARIO",
                        entidade_id=usuario_id,
                        descricao= descricao,
                        ip = request.remote_addr
                    )
            except ValueError as e:
                #Caso dê erro, leva para a mesma página informa o erro
                return render_template(
                    "html_usuarios/editar.html",
                    usuario=usuario,
                    erro = str(e)
                )

            return redirect(url_for("usuarios"))

        #Se não for uma requisição tipo POST
        #Por exemplo, acessando a página pela primeira vez ou clicando em editar na lista de usuários
        return render_template(
            "html_usuarios/editar.html",
            usuario = usuario
        )
    
    def excluir(self, usuario_id):
        #Tenta excluir o usuario pelo seu ID
        try:
            self.usuario_service.excluir(usuario_id)

            self.auditoria_service.registrar(
                usuario_id= session.get("usuario_id"),
                acao= "EXCLUSAO",
                entidade= "USUARIO",
                entidade_id= usuario_id,
                descricao="Usuário excluído pelo administrador",
                ip = request.remote_addr
            )
        
        #retorna o erro em formato de  string e o número do erro: 404 que nao encontrou o usuário
        except ValueError as e:
            return str(e), 404
        
        return redirect(url_for("usuarios"))
    
    def confirmar_exclusao(self, usuario_id):
        #Busca o usuário pelo ID
        usuario = self.usuario_service.buscar_por_id(usuario_id)

        #Se não existe , retorna o erro e o número do erro
        if not usuario:
            return "Usuário não encontrado", 404
        
        #recebe o ID do usuario logado
        usuario_logado_id = session.get("usuario_id")

        #Caso o ID do usuário logado seja o mesmo do que foi tentado excluir
        if usuario_id == usuario_logado_id:
            #Retorna para 
            return render_template(
                "html_usuarios/confirmar_exclusao_usuario.html",
                usuario = usuario,
                erro = "Você não pode excluir o próprio usuário"
                )
        return render_template(
            "html_usuarios/confirmar_exclusao_usuario.html",
            usuario = usuario
        )
    
    def editar_perfil(self):
        #Busca o id do usuario na session
        usuario_id = session.get("usuario_id")

        #Busca os dados do usuario pelo seu ID
        usuario = self.usuario_service.buscar_por_id(usuario_id)

        if not usuario:
            return "Usuário não encontrado", 404
        
        #Se o método for POST
        if request.method == "POST":    
            #Busca os dados do formulário
            nome_usuario = request.form.get("usuario")
            data_nascimento = request.form.get("nascimento")
            senha = request.form.get("senha")
            confirmar_senha = request.form.get("confirmar_senha")

            #Se nao preencher o nome de usuario ou data de nascimento
            if not nome_usuario or not data_nascimento:
                return render_template("html_usuarios/editar_perfil.html",
                                       usuario = usuario,
                                       erro = "preencha todos os campos")

            #Caso ele tenha inserido senha ou confirmar senha
            if  senha or confirmar_senha:
                if senha != confirmar_senha:
                    return render_template("html_usuarios/editar_perfil.html", usuario = usuario, erro = "As senhas não coincidem")

            #BUsca a imagem
            imagem = request.files.get("imagem")


            try:
                dados_imagem = None

                #Se existe imagem e o arquivo dela
                if imagem and imagem.filename:
                    dados_imagem = self.imagem_service.validar(imagem)

                

                #Chama método atualizar perfil
                self.usuario_service.atualizar_perfil(
                    usuario_id= usuario_id,
                    usuario= nome_usuario,
                    data_nascimento = data_nascimento,
                    senha= senha,
                    imagem = dados_imagem
                )

                #cria lista de alterações para auditoria
                alteracoes = []

                if usuario[1] != nome_usuario:
                    alteracoes.append(
                        f"Usuário de "
                        f"'{usuario[1]}' para "
                        f"'{nome_usuario}'"
                    )
                
                if str(usuario[2]) != str(data_nascimento):
                    alteracoes.append(
                        f"Data de nascimento alterada de "
                        f"'{usuario[2]}' para "
                        f"'{data_nascimento}'"
                    )
                if senha:
                    alteracoes.append(
                        "Senha alterada"
                    )

                if dados_imagem:
                    alteracoes.append(f"Imagem alterada para '{dados_imagem['nome']}'")

                if alteracoes:
                    descricao = "; ".join(
                        alteracoes
                    )

                    self.auditoria_service.registrar(
                        usuario_id = session.get("usuario_id"),
                        acao= "ALTERACAO",
                        entidade= "USUARIO",
                        entidade_id= usuario_id,
                        descricao= descricao,
                        ip = request.remote_addr
                    )
                
            except ValueError as e:
                return render_template("html_usuarios/editar_perfil.html", usuario = usuario, erro = str(e))

            return redirect("/")
        
        #Caso o método seja GET
        usuario = list(usuario)
        usuario[2] = usuario[2].strftime("%Y-%m-%d")
        return render_template("html_usuarios/editar_perfil.html", usuario = usuario)

    #Método para exportar os dados dos usuários para excel
    def exportar_excel_usuarios(self):
        #Buscar os dados dos usuarios   
        usuarios = self.usuario_service.listar_todos()

        #Criar a instancia da classe Workbook
        arquivo_excel = Workbook()

        #Selecionar a aba ativa -> A planilha propriamente dita
        planilha = arquivo_excel.active

        #Nomeia o título da  planilha
        planilha.title = "Relatórios de usuários"

        #Coloca o texto na célula A1 da planilha
        planilha["A1"] = "Relatórios de usuários"
        
        #Coloca Estilização no texto
        planilha["A1"].font = Font(size=16, bold=True, color='FF0000')

        #Extende o tamanho da célula A1
        planilha.merge_cells("A1:I1")


        #Nomear as colunas do Excel
        nomes_colunas = [
            "E-mail",
            "Data de Nascimento",
            "Perfil"
        ]

        #Preencher o cabeçalho da coluna
        for numero_coluna, nome_coluna in enumerate(nomes_colunas, start=1):
            #Preenche a celula
            celula = planilha.cell(row=3, column=numero_coluna, value= nome_coluna)

            #A fonte em negrito e o texto em branco
            celula.font = Font(bold=True, color="FFFFFF")

            #A cor de fundo da célula vira  azul do tipo sólido
            celula.fill = PatternFill(fill_type="solid", fgColor="00674F")

            #Aplica o alinhamento horizontal do texto
            celula.alignment = Alignment(horizontal="center")

        #Preencher as colunas com os dados dos usuarios
        for numero_linha, usuario in enumerate(usuarios, start=4):

            #E-mail do usuário
            celula = planilha.cell(row=numero_linha, column=1, value=usuario[1])

            celula.font = Font(bold=True, color="FFFFFF")

            celula.fill = PatternFill(fill_type="solid", fgColor="B7d5e5")

            celula.alignment = Alignment(horizontal="center")

            #Data de nascimento do usuário
            #converter a data para o formato brasileiro
            data_formatada = usuario[2].strftime("%d/%m/%Y")
            celula = planilha.cell(row=numero_linha, column=2, value=data_formatada)

            celula.font = Font(bold=True, color="FFFFFF")

            celula.fill = PatternFill(fill_type="solid", fgColor="B7d5e5")

            celula.alignment = Alignment(horizontal="center")

            #Tipo de perfil do usuário
            celula = planilha.cell(row=numero_linha, column= 3, value=usuario[3])

            #Adiciona estilização para as celulas
            celula.font = Font(bold=True, color="FFFFFF")

            celula.fill = PatternFill(fill_type="solid", fgColor="B7d5e5")

            celula.alignment = Alignment(horizontal="center")

        #Tamanho das colunas
        larguras_colunas = [
            40,
            20,
            20
        ]

        #Atualizar o tamanho das colunas
        for numero_coluna, largura_coluna in enumerate(larguras_colunas, start=1):
            letra_coluna = get_column_letter(numero_coluna)

            planilha.column_dimensions[letra_coluna].width = largura_coluna


        #Criar o arquivo virtual temporário
        arquivo_memoria = BytesIO()

        #Salva o excel criado dentro do objeto de memória bytesio
        arquivo_excel.save(arquivo_memoria)

        #Volta pro início do arquivo
        arquivo_memoria.seek(0)


        #Registrar Excel na auditoria
        try:
            #Buscar id do usuario
            usuario_id = session.get("usuario_id")
            #Envia o registro do excel de usuarios na auditoria
            self.auditoria_service.registrar(usuario_id= usuario_id, acao="RELATORIO_EXCEL_USUARIOS", entidade="RELATORIO", entidade_id=None, descricao="Relatório sobre os usuários criado com sucesso", ip= request.remote_addr)
        except ValueError as e:
            return render_template("html_usuarios/usuarios", erro = str(e))

        return send_file(
                        arquivo_memoria,
                        download_name="Relatório de usuários.xlsx",
                        as_attachment=True, #Força o navegador a baixar o arquivo ao invés de exibir na tela do usuário
                        mimetype= "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

            )
    
    #Método para exportar os dados dos usuários para pdf
    def exportar_pdf_usuarios(self):
        #Buscar os dados dos usuários
        usuarios = self.usuario_service.listar_todos()

        #Cria o arquivo em bytes
        arquivo = BytesIO()

        pdf = SimpleDocTemplate(arquivo, pagesize = (A4))

        #Cria o conteudo do cabeçalho de pdf
        dados = []

        dados.append(["Usuário", "Data de nascimento", "Perfil"])

        for usuario in usuarios:
            #Converter a data pro formato padrão
            data_objeto = usuario[2].strftime("%d/%m/%Y")

            dados.append([
                self.valor_ou_vazio(usuario[1]),
                data_objeto,
                self.valor_ou_vazio(usuario[3])
            ])
        
        #Cria a tabela
        tabela = Table(dados, colWidths=[150, 80, 80])

        #Cria o estilo
        estilo = TableStyle([
                ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1F4E78")),#(0, 0) primeira linha e primeira coluna, (-1, 0) ultima linha primeira coluna
                ("TEXTCOLOR", (0,0),(-1,0), colors.white),
                ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
                ("FONTSIZE",(0,0),(-1,0),7),
                ("GRID",(0,0),(-1,-1),0.5,colors.grey),
                ("ALIGN",(0,0),(-1,0),"CENTER"),
                ("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ])

        #Aplica o estilo na tabela
        tabela.setStyle(estilo)

        #Registrar na auditoria
        self.auditoria_service.registrar(
            usuario_id= session.get("usuario_id"),
            acao = "RELATORIO_PDF_USUARIOS",
            entidade= "RELATORIO_USUARIOS",
            entidade_id= None, #adicionario id do usuário depois
            descricao= (
                f"Relátorio de usuários em PDF gerado por "
                f"{session.get('usuario')}"
            ),
            ip = request.remote_addr
        )

        pdf.build([tabela])
        arquivo.seek(0)
        nome_arquivo = (f"relatorio_usuarios_"f"{datetime.now().strftime('%d-%m-%Y_%H-%M-%S')}"f".pdf")

        return send_file(arquivo, as_attachment=True, download_name=nome_arquivo, mimetype="application/pdf")

    def valor_ou_vazio(self, valor):
        return "" if valor is None else str(valor)

    def imagem_perfil(self):
        usuario_id = session.get("usuario_id")

        if not usuario_id:
            return "Usuário não autenticado", 401

        #Busca a imagem do banco
        imagem = self.usuario_service.buscar_imagem(usuario_id)
        

        if not imagem:
            return "Imagem não encontrada", 404

        nome = imagem[0]
        tipo = imagem[1]
        dados_base64 = imagem[2]

        try:
            #Converte o texto da imagem em bytes
            dados = base64.b64decode(dados_base64)

        except Exception:
            return "Imagem inválido", 500

        return Response(
            dados, #Pega os dados em bytes da imagem
            mimetype=tipo, #Pega o tipo da imagem
            #Comportamento do conteudo -> inline e nome do arquivo
            headers={
                "Content-Disposition":
                f'inline; filename="{nome}"'
            }
        )

