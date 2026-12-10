from flask import render_template, request, send_file, session
from controllers.base_controller import BaseController
from database.connection import BancoMySQL
from repositories.auditoria_repository import AuditoriaRepository
from services.auditoria_service import AuditoriaService

#importar bibliotecas relativas ao Excel
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from datetime import datetime
from io import BytesIO

#Importar as bibliotecas do PDF
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

class AuditoriaController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/auditoria', 'auditoria', self.listar, ['GET'],'administrador'),

            ('/auditoria/excel', 'auditoria_excel', self.exportar_excel, ['GET'], 'administrador'),

            ('/auditoria/pdf', 'auditoria_pdf', self.exportar_pdf, ['GET'], 'administrador' ),
        ]

        super().__init__(app)

        self.db = BancoMySQL()
        self.auditoria_repository = AuditoriaRepository(self.db)
        self.auditoria_service = AuditoriaService(self.auditoria_repository)
 
    def listar(self):
        acao = request.args.get("acao")
        entidade = request.args.get("entidade")
        usuario_id = request.args.get("usuario_id")

        auditorias = self.auditoria_service.listar(acao= acao, entidade = entidade, usuario_id = usuario_id)

        return render_template("html_auditoria/auditoria.html", 
                               auditorias=auditorias, acao=acao, entidade = entidade, usuario_id = usuario_id)

    def exportar_excel(self):
        #acao, entidade e usuario_id São os filtros da auditoria
        acao = request.args.get("acao")
        entidade = request.args.get("entidade")
        usuario_id = request.args.get("usuario_id")

        auditorias = self.auditoria_service.listar_para_relatorio(acao= acao, entidade=entidade, usuario_id= usuario_id )

        #Instancia a classe Workbook
        arquivo_excel = Workbook()

        #Seleciona a primeira folha de trabalho ativa
        planilha = arquivo_excel.active

        #Nomeia o título da planilha (fica no canto inferior esquerdo)
        planilha.title = "Auditoria"

        #Define o texto da célula A1
        planilha["A1"] = "Relatório de Auditoria"

        #Define a fonte como Negrito e o tamanho da letra 16
        planilha["A1"].font = Font(bold=True, size = 16)

        #Estende o tamanho da célula "relatório auditoria" de A1 até I1
        planilha.merge_cells("A1:I1")
        

        #Cria a lista de cabeçalhos das colunas
        nomes_colunas = [
            "ID",
            "Usuário ID",
            "Usuário",
            "Ação",
            "Entidade",
            "E-mail da entidade",
            "Descrição",
            "IP",
            "Data/Hora"
        ]

        #Cria um laço percorrendo os nomes das colunas
        for numero_coluna, nome_coluna in enumerate(nomes_colunas, start=1):
            #Cria uma celula definindo a linha como 3 e o número da coluna dinâmico começando em 1
            celula = planilha.cell(row=3, column=numero_coluna)

            #Escreve o texto dentro do cabeçalho atual -> ID, Usuario ID...
            celula.value = nome_coluna

            #A fonte em negrito e o texto em branco
            celula.font = Font(bold=True, color="FFFFFF")

            #A cor de fundo da célula vira  azul do tipo sólido
            celula.fill = PatternFill(fill_type="solid", fgColor="1F4E78")

            #Aplica o alinhamento horizontal do texto
            celula.alignment = Alignment(horizontal="center")

        #Cria um laço percorrendo os dados da auditoria
        for numero_linha, auditoria in enumerate(auditorias, start=4):
            #Insere o numero das linhas dinamicamente começando na 4. Fixa a coluna em 1 = A. Passa o valor do dic com a chave "id"
            planilha.cell(row = numero_linha, column=1, value=auditoria["id"])

            planilha.cell(row=numero_linha, column=2, value=auditoria["usuario_id"])

            planilha.cell(row = numero_linha, column=3, value=auditoria["usuario"])

            planilha.cell(row = numero_linha, column=4, value= auditoria["acao"])

            planilha.cell(row=numero_linha, column=5, value=auditoria["entidade"])

            #Substitui a chave de entidade_id pelo email da entidade
            dicionario_usuario =self.auditoria_repository.buscar_email_entidade(auditoria["entidade_id"])
            planilha.cell(row=numero_linha, column=6, value= dicionario_usuario.get("usuario", "Não informado"))

            planilha.cell(row=numero_linha, column=7, value=auditoria["descricao"])

            planilha.cell(row=numero_linha, column=8, value=auditoria["ip"])

            #Converte o valor da data em yyyy-mm-dd HH:MM:SS
            data_formatada = auditoria["data_hora"].strftime("%d/%m/%Y %H:%M:%S")
            planilha.cell(row=numero_linha, column=9, value=data_formatada)
        

        larguras_colunas = [
            10,
            12,
            30,
            40,
            40,
            50,
            80,
            18,
            22
        ]

        #Cria um laço para percorrer a lista de larguras, enumerate para adicionar um indice começando por 1 e o valor real da largura
        for numero_coluna, largura in enumerate(larguras_colunas, start=1):
            
            #get_column_letter converte o número da coluna em sua respectiva letra do excel. Como 1 = A, 2 = B...
            letra_coluna = get_column_letter(numero_coluna)

            #planilha.column_dimensions é um dicionario do openpyxl, ele controla as propriedades das colunas
            #.width controla a largura da celular
            planilha.column_dimensions[letra_coluna].width = largura

        #Congela a linha das planilhas para ficarem fixas na tela enquanto o usuario rola pra baixo
        #O A4 CONGELA tudo acima da linha 4
        planilha.freeze_panes = "A4"

        #Cria um arquivo virtual temporário na memória RAM do servidor
        arquivo_memoria = BytesIO()

        #Salva o excel criado dentro do objeto de memória bytesio
        arquivo_excel.save(arquivo_memoria)

        #Volta para o inicio do arquivo, pois ele funciona como uma fita cassete ou alg
        arquivo_memoria.seek(0)


        #Pega a data_hora atualç
        data_hora_atual = datetime.now()

        nome_arquivo = (
            f"relatorio_auditoria_"
            f"{data_hora_atual.strftime('%d-%m-%Y_%H-%M-%S')}"
            f".xlsx"
        )

        try:
            #Buscar id do usuario
            usuario_id = session.get("usuario_id")

            #Envia o registro do excel de auditoria na tabela auditoria
            self.auditoria_service.registrar(usuario_id= usuario_id, acao="RELATORIO_EXCEL_AUDITORIA", entidade="RELATORIO", entidade_id=None, descricao="Relatório sobre a auditoria criado com sucesso", ip= request.remote_addr)
            
        except ValueError as e:
            return render_template("html_auditoria/auditoria.html", erro = str(e))

        #função nativa do flask para pegar um arquivo e envialo como resposta HTTP para o navegador do usuario
        return send_file(
            arquivo_memoria,#qual arquivo ele deve ler e transmitir as informacoes
            mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", #informa o tipo de arquivo que está chegando, nesse caso excel
            as_attachment=True, #diz pro navegador que o arquivo deve ser baixado
            download_name=nome_arquivo #define o nome do arquivo no download
        )
    
    def valor_ou_vazio(self, valor):
        return "" if valor is None else str(valor)
    
    def exportar_pdf(self):
        acao = request.args.get("acao")
        entidade = request.args.get("entidade")
        usuario_id = request.args.get("usuario_id")

        # Buscar os dados da auditoria
        auditorias = self.auditoria_service.listar_para_relatorio(acao=acao, entidade=entidade, usuario_id=usuario_id)

        arquivo = BytesIO()

        #Configura o documento de pdf
        pdf = SimpleDocTemplate(arquivo, pagesize = A4, rightMargin = 56, leftMargin=56, topMargin=56, bottomMargin=56)

        #Cria uma lista com os elementos do pdf
        elementos = []

        #Configuracao de estilos 
        estilos = getSampleStyleSheet()

        #Estilo pro título do relatório
        estilo_titulo = ParagraphStyle(
            'Titulo Relatorio', #texto
            parent= estilos['Heading1'],
            fontName='Helvetica-Bold',
            fontSize= 18,
            leading=22, #espaçamento entre as linhas
            textColor=colors.HexColor("#1F4E78"),
            spaceAfter= 15 #espaço fora do parágrafo
        )

        #Estilo para o cabeçalho da tabela
        estilo_cabecalho = ParagraphStyle(
            'TableHeader',
            fontName='Helvetica-Bold',
            fontSize=8,
            leading= 10, #espaçamento entre as linhas
            textColor= colors.white,
            alignment=1
        )

        #Estilo para os dados da tabela(permite quebra automática de linha)
        estilo_dados = ParagraphStyle(
            'TableData',
            fontName='Helvetica',
            fontSize=8,
            leading=10,
            textColor= colors.black
        )

        #--- Construção do conteúdo---

        #adicionar o título do PDF
        elementos.append(Paragraph("Relatório de Auditoria de Sistema", estilo_titulo))
        elementos.append(Spacer(1, 10))

        #Cria o conteúdo
        dados = []

        #cabeçalho da tabela com o Paragraph
        dados.append([
            Paragraph("Usuário", estilo_cabecalho),
            Paragraph("Ação", estilo_cabecalho),
            Paragraph("Entidade", estilo_cabecalho),
            Paragraph("ID ent.", estilo_cabecalho),
            Paragraph("Descrição", estilo_cabecalho),
            Paragraph("IP", estilo_cabecalho),
            Paragraph("Data/hora", estilo_cabecalho)
        ])

        #Preenche as linhas com os dados mapeados em Paragraph
        for auditoria in auditorias:
            data_formatada = (
                auditoria["data_hora"].strftime("%d/%m/%Y %H:%M%S")
                if auditoria.get("data_hora") is not None else ""
            )

            dados.append([
                        Paragraph(self.valor_ou_vazio(auditoria.get("usuario")), estilo_dados),
                        Paragraph(self.valor_ou_vazio(auditoria.get("acao")), estilo_dados),       # Removido o [:10] pois o Paragraph já quebra a linha sozinho!
                        Paragraph(self.valor_ou_vazio(auditoria.get("entidade")), estilo_dados),   # Removido o [:10]
                        Paragraph(self.valor_ou_vazio(auditoria.get("entidade_id")), estilo_dados),
                        Paragraph(self.valor_ou_vazio(auditoria.get("descricao")), estilo_dados),  # Removido o [:20]
                        Paragraph(self.valor_ou_vazio(auditoria.get("ip")), estilo_dados),
                        Paragraph(data_formatada, estilo_dados)
            ])
        
        #Define a largura das colunas para encaixar na folha A4
        largura_colunas = [90, 65, 65, 40, 110, 55, 55]
        tabela = Table(dados, colWidths=largura_colunas, repeatRows=1)

        tabela.setStyle(
            TableStyle([
                ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#1F4E78")),
                ("GRID", (0,0), (-1,-1), 0.5, colors.HexColor("#D3D3D3")), # Grade cinza claro mais elegante
                ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
                ("TOPPADDING", (0,0), (-1,-1), 6),
                ("BOTTOMPADDING", (0,0), (-1,-1), 6),
            ])
        )

        #Adiciona a tabela ao fluxo do PDF
        elementos.append(tabela)

        # Registrar na auditoria
        self.auditoria_service.registrar(
            usuario_id=session.get("usuario_id"),
            acao="RELATORIO_PDF",
            entidade="RELATORIO_AUDITORIA",
            entidade_id=usuario_id,
            descricao=f"Relatório de auditoria em PDF gerado por {session.get('usuario')}",
            ip=request.remote_addr
        )

        # Constrói o PDF de fato passando a lista 'story'
        pdf.build(elementos)

        arquivo.seek(0)
        nome_arquivo = f"relatorio_auditoria_{datetime.now().strftime('%d-%m-%Y_%H-%M-%S')}.pdf"

        # Se o objetivo for retornar o arquivo para download na rota do Flask:
        return send_file(
            arquivo,
            mimetype="application/pdf",
            as_attachment=True,
            download_name=nome_arquivo
)