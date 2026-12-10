import pytest
import controllers.login_controller as login_module
from flask import Flask
from flask_wtf.csrf import generate_csrf

# ======= Classe do BANCO FALSO =======
class FakeBancoMySQL:
    """
    Substitui a classe BancoMySQL real durante os testes unitários.
    O objeto não faz nada ao ser instanciado, ele impede que o teste 
    tente abrir uma conexão real com o banco de dados.
    """
    pass

# ======= Classe dos Repositorios falsos ==========
class FakeUsuarioRepository:
    """
    Imita o repositórios de usuários, guardando a referência do banco Falso
    """
    def __init__(self, db):
        self.db = db

class FakeLoginRepository:
    """Imita o repositório de logins"""
    def __init__(self, db):
        self.db = db

class FakeAuditoriaRepository:
    """Imita o repositório de auditoria"""
    def __init__(self, db):
        self.db = db
    
# ======= Classe dos Services falsos ==========
class FakeLoginService:
    """
    Imita o servicço que registra quando um usuário entrou no sistema.
    Em vez de salvar no banco, guarda os IDs na lista 'logins_registrados'
    """
    def __init__(self, repository):
        self.repository = repository
        #Espião: registra os IDs que fizeram login
        self.logins_registrados = []

    def registrar_login(self, usuario_id):
        #Controller chama este método e salva o ID na lista
        self.logins_registrados.append(usuario_id)

class FakeAuditoriaService:
    """
    Imita o serviço de auditoria.
    Guarda todos os eventos registrados na lista 'eventos'
    """
    def __init__(self, repository):
        self.repository = repository
        #Espião guarda dicionarios com os dados de cada evento na lista
        self.eventos = []

    def registrar(self, **kwargs):
        #**kwargs captura qualquer argumento nomeado como (acao=.., usuario_id=...)
        #E transforma em um dicionário para guardarmos na lista
        self.eventos.append(kwargs)

class FakeUsuarioService:
    """
    Imita as regras de negócio de usuário (autenticação e cadastro)
    Permite simular respostas de sucesso ou de falha nos testes
    """
    def __init__(self, repository):
        self.repository = repository

        #==== CONTROLES DO TESTE -> É alterado antes de rodar cada teste
        self.usuario_autenticado = None #Se None, simula login inválido, se dict simula sucesso
        self.usuario_cadastrado_id = 10 #ID falso retornado ao cadastrar alguém
        self.erro_cadastro = None #Se definir uma Exception, simula erro no cadastro

        #==== ESPIÕES DO TESTE (É lido depois para validar o que o controller enviou)
        self.autenticacoes = [] #Guarda tuplas (usuario, senha)
        self.cadastros = [] #guarda dicionários com dados de cadastro recebidos

    def autenticar(self, usuario, senha):
        #Anota exatamente o que o controller passou para este metodo
        self.autenticacoes.append((usuario, senha))
        #Devolve a resposta simulada
        return self.usuario_autenticado

    def cadastrar(self, usuario, senha, data_nascimento, perfil="usuario"):
        #Cria os dados do usuário num dicionario
        dados = {
            "usuario": usuario,
            "senha": senha,
            "data_nascimento":data_nascimento,
            "perfil":perfil
        }

        #Salva os dados recebidos na lista de cadastros
        self.cadastros.append(dados)

        #Caso o teste simule um Erro, simula exceção
        if self.erro_cadastro is not None:
            raise self.erro_cadastro

        #Caso contrário (None), retorna o ID falso
        return self.usuario_cadastrado_id

@pytest.fixture
def app(monkeypatch):
    """
    Cria uma aplicação Flask para os testes unitários.
    O LoginController é real, mas banco, repo e services são substituídos
    para que nenhum dado real seja acessado
    """
    #monkeypatch.setattr(alvo, "nome_do_atributo", novo_valor_falso)
    #Dentro de login_module, onde estiver 'BancoMySQL' substitua por FakeBancoMySQL
    monkeypatch.setattr(login_module, "BancoMySQL", FakeBancoMySQL)
    monkeypatch.setattr(login_module, "UsuarioRepository", FakeUsuarioRepository)
    monkeypatch.setattr(login_module, "LoginRepository", FakeLoginRepository)
    monkeypatch.setattr(login_module, "AuditoriaRepository", FakeAuditoriaRepository)
    monkeypatch.setattr(login_module, "UsuarioService", FakeUsuarioService)
    monkeypatch.setattr(login_module, "LoginService", FakeLoginService)
    monkeypatch.setattr(login_module, "AuditoriaService", FakeAuditoriaService)

    #Cria um app Flask isolando para a pasta templates (2 niveis acima)
    #.. sobe de test_login para tests o segundo .. sobe de tests para o projeto
    flask_app = Flask(__name__, template_folder="../../templates")

    flask_app.config.update(
        TESTING = True, #Flask consegue lançar exceçoes reais nos testes
        SECRET_KEY = "chave-exclusiva-de-testes",
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SECURE = False,
        SESSION_COOKIE_SAMESITE="Lax"
    )

    #Permite que o HTML renderize {{"csrf_token"}}
    flask_app.jinja_env.globals["csrf_token"] = generate_csrf

    #Quando o login funciona, o LoginController chama redirect(url_for('home))
    #Cria uma rota home falsa
    flask_app.add_url_rule(
        '/home',
        endpoint="home",
        view_func=lambda: "Página inicial de teste"
    )

    #Instancia o LoginController real, pois o monkeypatch já fez as substituições
    login_module.LoginController(flask_app)

    return flask_app

#Criando as fixtures auxiliares -> client e controller

#client recebe a fixture criada pela funcao app
@pytest.fixture
def client(app):
    """
    Cria um cliente de teste do flask (um navegador invisível)
    Permite fazer cliente.get('/entrar') simulando requisições
    """
    return app.test_client()

#Controller recebe o app pela fixture
@pytest.fixture
def controller(app):
    #esse retorno é a instancia do LoginController
    return app.view_functions["login"].__self__

@pytest.fixture
def usuario_valido():
    """
    Retorna o dicionário padrão que o UsuarioService real devolveria ao autenticar
    """
    return {
        "id":1,
        "usuario":"maria",
        "perfil":"usuario"
    }

@pytest.fixture
def sessao_autenticada(client):
    """
    Usa session_transaction do Flask para escrever direto no cookie de sessão
    antes da requisição acontecer, simulando um usuário que já estava logado
    """
    
    with client.session_transaction() as sessao:
        sessao["usuario_logado"] = True
        sessao["usuario_id"] = 1
        sessao["usuario"] = "maria"
        sessao["perfil_logado"] = "usuario"
    
    return client

