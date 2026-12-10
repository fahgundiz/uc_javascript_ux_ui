from flask import Flask
import os
from flask_wtf.csrf import CSRFProtect, generate_csrf
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from security.waf import configurar_waf
from database.connection import BancoMySQL
from controllers.login_controller import LoginController
from controllers.html_basico_controller import HTMLBasicoController

def create_app(config=None, db=None):
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    if not app.config["SECRET_KEY"]:
        raise RuntimeError("SECRET_KEY não configurada")
    
    #bloqueia o acesso aos cookies via código JS de terceiros -> código JS nao lê os cookies
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    #Bloqueia os cookies em sites sem  HTTPS -> Somente libera os cookies com sites com criptografia
    app.config["SESSION_COOKIE_SECURE"] = True
    #Proibe requisicoes ocultas de terceiros
    #Como um site malicioso que roda um script por debaixo dos panos tentando acessar minha aplicação
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    if config:
        app.config.update(config)

    #Instancia a classe CSRF com o app 
    csrf = CSRFProtect(app)

    #Adiciona num dicionario global a funcao generate_csrf sem parenteses -> ela gera o token
    app.jinja_env.globals["csrf_token"] = generate_csrf

    #Instancia a classe Limiter -> limiter protege contra multiplas requisicoes na aplicação
    # Como multiplas atualizações na pagina ou tentar adivinhar a senha pela força bruta 
    limiter = Limiter(
        key_func=get_remote_address,#pega o endereço IP de quem está acessando e salva como se fosse um "placar"
        default_limits=["1 per minute"],#regra de acessos -> 1 por minuto
        storage_uri="memory://" #Salva na memória do servidor
    )

    #Limiter inicia o app com as configurações setadas acima
    limiter.init_app(app)

    #Inicia a configuração da LISTA de IPS permitidos
    configurar_waf(app)


    #Cria uma condicional para o banco de dados nao quebrar nos testes
    banco = db if db is not None else BancoMySQL()

    #Inicia os gerenciadores de rotas do app
    LoginController(app, db=banco)
    HTMLBasicoController(app)

    return app

    