import bcrypt
from datetime import date, datetime
class UsuarioService:
    def __init__(self, repository):
        self.repository = repository

    #metodo para autenticar o login do usuário
    def autenticar(self, usuario, senha):

        resultado = self.repository.buscar_por_usuario(usuario)

        if not resultado:
            return None

        usuario_id = resultado[0]
        nome_usuario = resultado[1]
        senha_hash = resultado[2]
        data_nascimento = resultado[3]
        perfil = resultado[4]

        senha_valida = bcrypt.checkpw(senha.encode(),senha_hash.encode())

        if not senha_valida:
            return None

        return {
            "id": usuario_id,
            "usuario": nome_usuario,
            "data_nascimento": data_nascimento,
            "perfil":perfil
        }
    
    def validar_senha(self, senha):

        if len(senha) < 8:
            raise ValueError("A senha deve ter no mínimo 8 caracteres.")

        #any retorna verdadeiro se pelo menos 1 item da lista de valores booleanos for verdadeiro, e falso caso contrario
        if not any(caractere.isupper() for caractere in senha):
            #Se nenhum caractere for maiusculo -> dispara o erro
            raise ValueError("A senha deve conter pelo menos uma letra maiúscula")

        #
        if not any (caractere.isdigit() for caractere in senha):
            raise ValueError("A senha deve conter pelo menos um número")
        
        if not any (not caractere.isalnum() for caractere in senha):
            raise ValueError("A senha deve conter pelo menos um caractere especial")

    #método para gerar hash da senha
    def gerar_hash_senha(self, senha):
        self.validar_senha(senha)

        return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()

    def cadastrar(self, usuario, senha,data_nascimento, perfil="usuario"):
        if self.repository.existe(usuario):
            raise ValueError("Usuário já existe")
        
        #Validar a senha
        self.validar_senha(senha)

        #validar a data de nascimento
        self.validar_data_nascimento(data_nascimento)


        senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()

        #retorna o ID do usuário criado
        return self.repository.criar(usuario=usuario, senha_hash=senha_hash, data_nascimento=data_nascimento, perfil=perfil)

    # Adiciona o método listar todos 
    def listar_todos(self):
        return self.repository.listar_todos()

    #método para buscar usuário por ID
    def buscar_por_id(self, usuario_id):
        return self.repository.buscar_por_id(usuario_id)

    #Método para atualizar usuario 
    def atualizar(self, usuario_id, usuario, data_nascimento, perfil, senha=None, imagem = None):
        senha_hash = None

        #Caso exista senha, gera o hash dela
        if senha:
            senha_hash = self.gerar_hash_senha(senha)

        #validar data de nascimento
        self.validar_data_nascimento(data_nascimento)

        self.repository.atualizar(
            usuario_id,
            usuario = usuario,
            data_nascimento = data_nascimento,
            perfil = perfil,
            senha_hash = senha_hash
            )
        
        #Se subir uma imagem, salva no banco (Mas por que não trata o erro dela aqui? afinal é o service)
        if imagem:
            self.repository.salvar_imagem(usuario_id = usuario_id, imagem = imagem)
        
    def excluir (self, usuario_id):
        usuario = self.repository.buscar_por_id(usuario_id)

        if not usuario:
            raise ValueError("Usuário não encontrado")
        
        self.repository.excluir(usuario_id)
    
    #Método para validar a  data de nascimento
    def validar_data_nascimento(self, data_nascimento):
        nascimento = date.fromisoformat(data_nascimento)
        hoje = date.today()
        idade = hoje.year - nascimento.year

        if idade < 18:
            raise ValueError("O usuário deve ter no mínimo 18 anos.")
        elif idade >= 118:
            raise ValueError("A idade informada não pode ser superior a 117 anos")

    #método para atualizar perfil
    def atualizar_perfil(self, usuario_id, usuario, data_nascimento, senha = None, imagem = None):
        #Cria a senha hash
        senha_hash = None

        #Se usuário mudou a senha
        if senha:
            senha_hash = self.gerar_hash_senha(senha)

        #validar a data de nascimento
        self.validar_data_nascimento(data_nascimento)
        
        #Atualizar o perfil
        self.repository.atualizar_perfil(
            usuario_id = usuario_id,
            usuario = usuario,
            data_nascimento = data_nascimento,
            senha_hash = senha_hash
        )

        #Caso o usuário suba uma imagem -> se existir a imagem salva no banco
        if imagem:
            self.repository.salvar_imagem(usuario_id = usuario_id, imagem = imagem)

    def buscar_imagem(self, usuario_id):
        return self.repository.buscar_imagem(usuario_id)

    
    