from openpyxl import Workbook
from src.extrator_pdf import extrair_dados
from pathlib import Path
from src import config

def gerar_excel():
    wb = Workbook()
    ws = wb.active
    ws.append(['Número da Nota Fiscal', 'Série', 'Data de Emissão', 'CNPJ do Emitente', 'Razão Social', 'Valor Total', 'Chave de Acesso'])
    pasta = Path('entrada')

    for arquivo in pasta.glob('*.pdf'):
        texto_extraido = extrair_dados(arquivo)
        ws.append([
            texto_extraido['numero_nota'],
            texto_extraido['serie'],
            texto_extraido['data_emissao'],
            texto_extraido['cnpj'],
            texto_extraido['razao_social'],
            texto_extraido['valor_total'],
            texto_extraido['chave_de_acesso']
        ])

    wb.save(config.saida_excel)
