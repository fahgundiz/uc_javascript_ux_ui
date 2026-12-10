#python -m pytest -v inicializar
#pip install pytest   
from flask import Flask, session, render_template, request
from controllers.html_basico_controller import HTMLBasicoController
from controllers.login_controller import LoginController
from controllers.usuario_controller import UsuarioController
from controllers.javascript_controller import JavaScriptController

from repositories.ratelimit_repository import RateLimitRepository
from services.ratelimit_service import RateLimitService

from repositories.auditoria_repository import AuditoriaRepository
from controllers.auditoria_controller import AuditoriaController

from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from dotenv import load_dotenv
import os

from database.connection import BancoMySQL
from database.tables import BancoTabelas

from flask_wtf.csrf import CSRFProtect, generate_csrf
#Cross-Site Request Forgery CSRF
#Forjamento de requisição entre sites
#Todos os arquivos HTML que contêm o método POST devem conter:
#<input type = "hidden" name = "csrf_token" value = "{{csrf_token()}}

from security.waf import configurar_waf

load_dotenv()
 
app = Flask(__name__)

#adiciona verificação por IP(permite somente IPs brasileiros)
configurar_waf(app)

secret_key = os.getenv("SECRET_KEY")
if not secret_key:
    raise RuntimeError("SECRET_KEY não configurada")

app.secret_key = secret_key
#Impede que o cookie de sessão seja acessado por scripts no navegador -> Evita ataques XSS -> Cross Site Script
app.config["SESSION_COOKIE_HTTPONLY"] = True
#O cookie só pode ser transmitido se a conexão for segura
app.config["SESSION_COOKIE_SECURE"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

#Cria o objeto csrf que recebe o app como parametro
csrf = CSRFProtect(app)
#dentro do app, dentro do ambiente do jinja adiciona no globals um dicionario, com chave e valor "csrf_token": generate_csrf
app.jinja_env.globals["csrf_token"] = generate_csrf

#Header de segurança
@app.after_request
def adicionar_headers_seguranca(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = ("geolocation=(), microphone=(), camera=()")

    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self' https://fonts.googleapis.com https://cdnjs.cloudflare.com; "
        "img-src 'self' data:; "
        "font-src 'self' https://fonts.gstatic.com https://cdnjs.cloudflare.com; "
        "object-src 'none'; "
        "base-uri 'self'; "
        "form-action 'self'; "
        "frame-ancestors 'self';"
)
    return response

quantida_requisicoes = 100

periodo = "minute"

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[f"{quantida_requisicoes} per {periodo}"],
    storage_uri="memory://"
)

limiter.init_app(app)

db = BancoMySQL()
tabelas = BancoTabelas(db)
tabelas.criar_tabelas()

ratelimit_repository = RateLimitRepository(db)
ratelimit_service = RateLimitService(ratelimit_repository)

@app.errorhandler(429)
def limite_excedido(e):
    ratelimit_service.registrar_bloqueio(
        usuario_id = session.get("usuario_id"),
        ip = request.remote_addr,
        rota = request.path,
        metodo= request.method,
        limite=str(e.description),
        motivo="Limite de tentativas de login excedido"
    )
    return render_template("html_login/login.html", erro="Muitas tentativas. Aguarde um momento e tente novamente"), 429

LoginController(app)
HTMLBasicoController(app)
UsuarioController(app)
AuditoriaController(app)
JavaScriptController(app)

if __name__ == "__main__":
    app.run(debug=os.getenv( "DEBUG", "False").lower() == "true" )
