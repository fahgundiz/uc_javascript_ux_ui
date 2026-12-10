#Importar a classe flask
from flask import Flask
#Importar o BaseController
from controllers.base_controller import BaseController
#Importar o pytest
import pytest

#Objetivo é testar a lógica interna de BaseController
#Como: registro de rotas e o bloqueio de acesso

#Cria a classe ControllerTeste para testar as rotas fake
class ControllerTeste(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/publica','publica', self.publica),
            ('/protegida','protegida', self.protegida, ['GET'], 'autenticado'),
            ('/administrador','administrador', self.administrador, ['GET'], "admin"),
        ]
        super().__init__(app)

    def publica(self):
        return "Rota pública"

    def protegida(self):
        return "Rota protegida"

    def administrador(self):
        return "Rota administrador"

#Criar a aplicação de teste
@pytest.fixture
def criar_app():
    #Cria o objeto flask
    app = Flask(__name__)
    #Configura o app
    app.config.update(
        TESTING = True,
        SECRET_KEY = "chave-secreta-teste",
    )

    #instanciando o ControllerTeste
    ControllerTeste(app)

    app.add_url_rule("/login", endpoint="login",view_func= lambda: "Página de login" )

    return app

@pytest.fixture
def client(criar_app):
    client = criar_app.test_client()
    return client

#Criar teste rota publica sem autenticação
def test_rota_publica_sem_autenticacao(client):
    #Requisição GET para "/publica"
    resposta = client.get("/publica")

    #Assert para confirmar o status code 200
    assert resposta.status_code == 200

    #Assert para confirmar o conteúdo da resposta é rota publica
    assert resposta.text == "Rota pública"

def test_rota_protegida_redireciona_sem_login(client):
    #Fazer uma requisição GET para rota protegida
    resposta = client.get("/protegida")

    #Verificar se a rota faz o redirecionamento
    assert resposta.status_code == 302

    #Verificar se o cabeçalho Location termina com /login
    assert resposta.headers["Location"].endswith("/login")

def test_rota_autenticada_permite_usuario_logado(client):
    #Abrir a session_transaction() e definir "usuario_logado" = True e perfil_logado = "usuario"
    with client.session_transaction() as sessao:
        sessao["usuario_logado"] = True
        sessao["perfil_logado"] = "usuario"

    #Fazer a requisicao get para rota protegida
    resposta = client.get("/protegida")

    #Verificar se o status_code é 200
    assert resposta.status_code == 200
    assert resposta.text == "Rota protegida"

def test_rota_admin_bloqueia_usuario_comum(client):
    #Entrar na session_transaction como usuario_logado = True e perfil_logado = "usuario"
    with client.session_transaction() as sessao:
        sessao["usuario_logado"] = True
        sessao["perfil_logado"] = "usuario"

    #faz a requisicção tipo GET para rota administrador
    resposta = client.get("/administrador")

    #Verificar se o status_code é forbidden 403 acesso proibido
    assert resposta.status_code == 403

def test_rota_admin_permite_administrador(client):
    #Fazer session_transaction() com o client e definir usuario_logado = True e perfil_logado = admin
    with client.session_transaction() as sessao:
        sessao["usuario_logado"] = True
        sessao["perfil_logado"] = "admin"

    #Fazer a requisicao get da rota administrador
    resposta = client.get("/administrador")

    #verificar se o status_code é 200
    assert resposta.status_code == 200
    #Vericar se o conteúdo é "Rota administrador" com .text
    assert resposta.text == "Rota administrador"

def test_rota_admin_redireciona_sem_autenticacao(client):
    #Faz a requisição sem configurar o session_transaction
    resposta = client.get("/administrador")

    #Verificar se o status code é 302 redirecionado
    assert resposta.status_code == 302

    #Verificar se o nome da rota é login
    assert resposta.headers["Location"].endswith("/login")
