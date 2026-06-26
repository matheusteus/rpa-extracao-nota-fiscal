pasta_entrada = 'entrada'
pasta_saida = 'saida'
saida_excel = 'saida/resultado.xlsx'

# Padrões de extração
padrao_chave_de_acesso = r'\d{4} \d{4} \d{4} \d{4} \d{4} \d{4} \d{4} \d{4} \d{4} \d{4} \d{4}'
padrao_cnpj = r'\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}'
padrao_data_emissao = r'\d{2}/\d{2}/\d{4}'
padrao_numero_nota_fiscal = r'Nº\.\s*(\d{3}\.\d{3}\.\d{3})'
padrao_serie = r'Série\s+(\d{1,3})'
padrao_razao_social = r'NOME / RAZ.O SOCIAL.*\n([A-Z ]+)'
padrao_valor_total = r'VALOR TOTAL DA NOTA\s*\n([\d\.,\s]+)'

#Número da Nota Fiscal (f)
#Série  (f)
#Data de Emissão (f)
#CNPJ do Emitente (f) 
#Razão Social (f)
#Valor Total (f)
#Chave de Acesso (f)