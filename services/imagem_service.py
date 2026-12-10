from PIL import Image
import os
import base64

class ImagemService:

    #Define os tipos de arquivos permitidos
    TIPOS_PERMITIDOS = {
        "image/jpeg": "jpg",
        "image/png":"png",
        "image/webp":"webp"
    }

    #Define o tamanho máximo da imagem em 5mb
    TAMANHO_MAXIMO = 5 * 1024 * 1024

    def validar(self, arquivo):
        if not arquivo:
            raise ValueError("Nenhuma imagem foi enviada")

        if not arquivo.filename:
            raise ValueError("A imagem não possui um nome de arquivo")

        tipo = arquivo.content_type

        print("Nome:", arquivo.filename)
        print("Tipo:", tipo)

        #Validar o tipo de arquivo
        if tipo not in self.TIPOS_PERMITIDOS:
            raise ValueError("Formato de imagem não permitido. "
                             "Use JPG, PNG OU WEBP")

        dados = arquivo.read()

        #Verifica se a imagem possui conteúdo
        if not dados:
            raise ValueError("A imagem está vazia")

        #Pega o tamanho do arquivo
        tamanho = len(dados)

        #verifica se está dentro do tamanho máximo de 5MB
        if tamanho > self.TAMANHO_MAXIMO:
            raise ValueError("A imagem deve ter no máximo 5 MB")

        #Converte para base64 em bytes depois transforma com decode transforma os bytes para o formato de texto
        dados_base64 = base64.b64encode(dados).decode("utf-8")

        #salva o formato da imagem
        formato = self.TIPOS_PERMITIDOS[tipo]

        return {
            "nome":arquivo.filename,
            "tipo":tipo,
            "formato":formato,
            "tamanho_original":tamanho,
            "dados":dados_base64
        }

