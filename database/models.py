class Usuario:
    def __init__(self, id=None, usuario="",senha="", data_nascimento = None, perfil = "usuario"):
        self.id = id
        self.usuario = usuario
        self.senha = senha
        self.data_nascimento = data_nascimento
        self.perfil = perfil

    def eh_administrador(self):
        return self.perfil == "administrador"

    def eh_usuario(self):
        return self.perfil == "usuario"

    def __repr__(self):
        return(
            f"Usuario("
            f"id='{self.id}', "
            f"usuario='{self.usuario}', "
            f"perfil= '{self.perfil}'"
            f")"
        )