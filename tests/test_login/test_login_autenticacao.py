
def test_login_com_credenciais_validas(client, controller, usuario_valido):
    """
    Esse teste valida o caminho de login ao receber usuario e senha corretos
    O login controller autentica o usuário, salva a sessão, registra os logs e redireciona para /home
    Parametros: 
    client -> O navegador falso do FLaks
    controller -> configura a resposta do usuario_service antes do envio e ler a lista dos espioes
    usuario_valido -> serve como retorno simulado quando a autenticação der certo
    """
    #Preparação: configura o serviço falso para devolver os dados da maria
    controller.usuario_service.usuario_autenticado = usuario_valido

    #Simula o envio do formulário de login via POST
    resposta = client.post(
        "/entrar",
        data={
            "usuario":"maria",
            "senha":"Senhasenac123*"
        }
        )

    #Verificar: O redirecionamento HTTP
    assert resposta.status_code == 302 #302 é o código de redirecionamento
    assert resposta.headers["location"].endswith("/home") #Verifica o endereço final

    #Verificar: Os dados salvos no cookie de sessão
    with client.session_transaction() as sessao:
        assert sessao["usuario_logado"] is True
        assert sessao["usuario_id"] == 1
        assert sessao["usuario"] == "maria"
        assert sessao["perfil_logado"] == "usuario"

    #Verificar: histórico de login registrado
    assert controller.login_service.logins_registrados == [1]

    #Como a auditoria de login é feita pelo trigger no Mysql, o controller nao deve chamar
    assert controller.auditoria_service.eventos == []
    
def test_login_com_credenciais_invalidas(client, controller):
    # ARRANGE:
    # 1. Configure o usuario_autenticado do usuario_service como None (simulando senha/usuário incorretos).
    controller.usuario_service.usuario_autenticado = None

    # ACT:
    # 2. Faça um POST para "/entrar" enviando um dicionário 'data' com "usuario" e "senha" errados,
    #    e guarde o retorno na variável 'resposta'.
    resposta = client.post(
        "/entrar",
        data = {"usuario": "maria",
                "senha":"Senhaerrada123*"
                })

    # ASSERT:
    # 3. Verifique se o status_code da resposta é 200 (permaneceu na tela de login sem redirecionar).
    assert resposta.status_code == 200
    # 4. Verifique se a lista 'logins_registrados' do login_service continua vazia ([]).
    assert controller.login_service.logins_registrados == []
    # 5. Verifique se a lista 'eventos' do auditoria_service continua vazia ([]), já que a trigger faz isso no banco.
    assert controller.auditoria_service.eventos == []
    # 6. (Opcional) Verifique se a mensagem "Usuário ou senha incorretos!" está dentro de resposta.data.decode("utf-8").
    assert  "Usuário ou senha incorretos!" in resposta.data.decode("utf-8") 
    
def test_login_sem_usuario_nao_chama_servico(client, controller):
    # ACT:
    # 1. Faça um POST para "/entrar" enviando "usuario" vazio ("") e "senha" preenchida.
    resposta = client.post("/entrar", data = {"usuario":'', "senha":"Senha123*"})

    # ASSERT:
    # 2. Verifique se o status_code da resposta é 200.
    assert resposta.status_code == 200
    # 3. Verifique se a lista 'autenticacoes' do usuario_service está vazia ([])
    # Como if not usuario or not senha é verdadeiro, nem chama o metodo autenticar, logo nao registra a autenticacao
    assert controller.usuario_service.autenticacoes == []
    # 4. Verifique se a lista 'logins_registrados' do login_service está vazia ([]).
    assert controller.login_service.logins_registrados == []
    # 5. (Opcional) Verifique se o texto "Preencha usuário e senha" aparece no HTML retornado.
    assert "Preencha usuário e senha" in resposta.data.decode('utf-8')

def test_login_sem_senha_nao_chama_servico(client, controller):
    # ACT:
    # 1. Faça um POST para "/entrar" enviando "usuario" preenchido e "senha" vazia ("").
    resposta = client.post("/entrar", data = {"usuario": "gabriel", "senha":""})

    # ASSERT:
    # 2. Verifique se o status_code da resposta é 200.
    assert resposta.status_code == 200
    # 3. Verifique se a lista 'autenticacoes' do usuario_service está vazia ([]).
    assert controller.usuario_service.autenticacoes == []
    # 4. Verifique se a lista 'logins_registrados' do login_service está vazia ([]).
    assert controller.login_service.logins_registrados == []

def test_login_sem_campos_nao_chama_servico(client, controller):
    #Fazer a requisição post em /entrar enviando data sem conteúdo
    resposta = client.post("/entrar", data={})

    #Verificando

    #status code
    assert resposta.status_code == 200
    #lista de autenticacoes está vazia
    controller.usuario_service.autenticacoes == []
    #Lista de logins_registrados está vazia
    controller.login_service.logins_registrados == []

def test_login_encaminha_credenciais_ao_servico(client, controller):
    #Requisição POST para '/entrar' com "usuario":"gabriel", "senha":"Senha123*"
    resposta = client.post("/entrar", data={"usuario":"gabriel", "senha":"Senha123*"})

    #Verificar na lista autenticações do usuario_service contém exatamente a tupla [("usuario":"gabriel", "senha":"Senha123*")]
    assert  controller.usuario_service.autenticacoes == [("gabriel","Senha123*" )]

