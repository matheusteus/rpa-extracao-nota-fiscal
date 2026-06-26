from src.extrator_pdf import extrair_dados

resultado = extrair_dados('testes/test.pdf')
for campo, valor in resultado.items():
    print(f'{campo}: {valor}')