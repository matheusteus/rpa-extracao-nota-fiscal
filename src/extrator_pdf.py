import pdfplumber
from src import config
import re

def extrair_pdf(caminho_pdf):
    with pdfplumber.open(caminho_pdf) as pdf:
        texto = ""
        for pagina in pdf.pages:
            texto += pagina.extract_text() + "\n"
            
    return texto

def extrair_chave_de_acesso(texto):
    resultado = re.search(config.padrao_chave_de_acesso, texto)
    if resultado:
        return resultado.group(0)
    return None

def extrair_cnpj(texto):
    resultado = re.search(config.padrao_cnpj, texto)
    if resultado:
        return resultado.group(0)
    return None

def extrair_data_emissao(texto):
    resultado = re.search(config.padrao_data_emissao, texto)
    if resultado:
        return resultado.group(0)
    return None

def extrair_numero_nota_fiscal(texto):
    resultado = re.search(config.padrao_numero_nota_fiscal, texto)
    if resultado:
        return resultado.group(1)
    return None

def extrair_serie(texto):
    resultado = re.search(config.padrao_serie, texto)
    if resultado:
        return resultado.group(1)
    return None

def extrair_razao_social(texto):
    resultado = re.search(config.padrao_razao_social, texto)
    if resultado:
        return resultado.group(1)
    return None

def extrair_valor_total(texto):
    resultado = re.search(config.padrao_valor_total, texto)
    if resultado:
        numeros = re.findall(r'[\d\.]+,\d{2}', resultado.group(1))
        if numeros:
            return numeros[-1]
    return None

def extrair_dados(caminho_pdf):
    texto = extrair_pdf(caminho_pdf)
    chave_de_acesso = extrair_chave_de_acesso(texto)
    cnpj = extrair_cnpj(texto)
    data_emissao = extrair_data_emissao(texto)
    numero_nota = extrair_numero_nota_fiscal(texto)
    serie = extrair_serie(texto)
    razao = extrair_razao_social(texto)
    valor_total = extrair_valor_total(texto)

    return {
        'chave_de_acesso' : chave_de_acesso,
        'cnpj' : cnpj,
        'data_emissao' : data_emissao,
        'numero_nota' : numero_nota,
        'serie' : serie,
        'razao_social' : razao,
        'valor_total' : valor_total
    }