from flask import render_template, request, redirect, url_for, session
from controllers.base_controller import BaseController

from database.connection import BancoMySQL

from repositories.usuario_repository import UsuarioRepository
from repositories.login_repository import LoginRepository
from repositories.auditoria_repository import AuditoriaRepository

from services.usuario_service import UsuarioService
from services.login_service import LoginService
from services.auditoria_service import AuditoriaService

class LoginController(BaseController):
    def __init__(self, app, db=None):
        self.rotas = [
            ('/login','login', self.login),
            ('/entrar', 'entrar', self.entrar, ['POST']),
            ('/cadastro','cadastro', self.cadastro),
            ('/registrar', 'registrar', self.registrar, ['POST']),
            ('/logout', 'logout', self.logout),
        ]

        super().__init__(app)
        #cria o atributo "self.db" que recebe a classe BancoMySQL    
        self.db = db if db is not None else BancoMySQL()
        #Cria  o atributo "self.usuario_repository" que recebe o atributo  "db"
        self.usuario_repository = UsuarioRepository(self.db)
        #Cria o atributo "self.usuario_service" que recebe o atributo "usuario_repository"
        self.usuario_service = UsuarioService(self.usuario_repository)
        #Cria o atributo "self.login_repository" que recebe o atributo "db"
        self.login_repository = LoginRepository(self.db)
        #Cria o atributo "self.login_service" que recebe o atributo "login_repository"
        self.login_service = LoginService(self.login_repository)

        self.auditoria_repository = AuditoriaRepository(self.db)

        self.auditoria_service = AuditoriaService(self.auditoria_repository)

    def login(self):
        if session.get("usuario_logado"):
            return redirect(url_for("home"))
        return render_template("html_login/login.html")

    def entrar(self):
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")
        
        if not usuario or not senha:
            erro = "Preencha usuário e senha"
            return render_template("html_login/login.html", erro=erro)

        usuario_valido = self.usuario_service.autenticar(usuario, senha)

        if usuario_valido:
            session["usuario_logado"] = True
            session["usuario_id"] = usuario_valido["id"]
            session["usuario"] = usuario_valido["usuario"]
            session["perfil_logado"] = usuario_valido["perfil"]

            self.login_service.registrar_login(usuario_valido["id"])

            #adiciona o método registrar da auditoria CASO LOGIN SUCESSO
            #Agora o trigger registra automaticamente o LOGIN feito com sucesso na auditoria, por isso está comentado

            # self.auditoria_service.registrar(usuario_id=usuario_valido['id'], 
            #                                 acao="LOGIN_SUCESSO", entidade= "LOGIN",
            #                                 descricao="Login realizado com sucesso", 
            #                                 ip= request.remote_addr)
            return redirect(url_for("home"))
        else:
            #Adiciona o método registrar da auditoria caso FALHA DE LOGIN
            #Agora o trigger registra automaticamento o login com FALHA na auditoria, por isso está comentado
            # self.auditoria_service.registrar(usuario_id= None, acao="LOGIN_FALHA",
            #                                  entidade="LOGIN", descricao="Usuário ou senha incorretos",
            #                                  ip=request.remote_addr)

            erro = "Usuário ou senha incorretos!"
            return render_template("html_login/login.html", erro=erro)

    def cadastro(self):
        return render_template("html_login/cadastro.html")

    def registrar(self):
        senha = request.form.get("senha")
        email = request.form.get("email")
        nascimento = request.form.get("nascimento")
        
        if not senha or not email or not nascimento:
            erro = "Todos os campos são obrigatórios!"
            return render_template("html_login/cadastro.html", erro=erro)
        
        try:
            usuario_id = self.usuario_service.cadastrar(
                usuario=email,
                senha=senha,
                data_nascimento=nascimento,
                perfil = "usuario"
            )
            
            #adicionar registro de auditoria
            self.auditoria_service.registrar(
                usuario_id=None,
                acao= "CADASTRO",
                entidade="USUARIO",
                entidade_id= usuario_id,
                descricao= "Usuário cadastrado",
                ip = request.remote_addr
            )
        except ValueError as e:
            return render_template("html_login/cadastro.html", erro=str(e))

        sucesso = "Cadastro realizado! Faça login"

        return render_template("html_login/login.html", sucesso=sucesso)
        
    def logout(self):
        usuario_id = session.get("usuario_id")

        #adiciona registro na auditoria de logout
        # self.auditoria_service.registrar(usuario_id=usuario_id, acao="LOGOUT",entidade= "LOGIN", descricao="Logout realizado",ip = request.remote_addr)
        # self.auditoria_repository.registrar(usuario_id = usuario_id, acao = "LOGOUT", entidade = "LOGIN,", descricao = "Logout realizado", ip = request.remote_addr)
        self.auditoria_service.registrar(usuario_id = usuario_id, acao = "LOGOUT", entidade = "LOGIN,", descricao = "Logout realizado", ip = request.remote_addr)

        session.clear()    
        return redirect(url_for("login"))