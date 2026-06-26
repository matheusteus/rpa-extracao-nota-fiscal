# RPA — Extração de DANFE para Excel

Automação em Python que lê PDFs de Nota Fiscal Eletrônica (DANFE), extrai os campos principais de cada nota e consolida tudo em uma planilha Excel com uma linha por nota fiscal.

---

## Sobre o projeto

Projeto de portfólio desenvolvido para demonstrar habilidades em RPA (Robotic Process Automation) com Python puro, sem uso de ferramentas como UiPath ou Automation Anywhere.

O script varre uma pasta de entrada com múltiplos PDFs de DANFE, extrai os dados via expressões regulares e gera um único arquivo `.xlsx` consolidado com todas as informações.

---

## Tecnologias utilizadas

| Biblioteca | Função |
|---|---|
| `pdfplumber` | Extração de texto de PDFs |
| `openpyxl` | Geração da planilha Excel |
| `re` | Expressões regulares para extração dos campos |
| `pathlib` | Varredura da pasta de entrada |

---

## Estrutura do projeto

```
rpa-extracao-nota-fiscal/
├── entrada/          # Coloque os PDFs de DANFE aqui
├── saida/            # O Excel consolidado será gerado aqui
├── src/
│   ├── config.py         # Padrões regex e caminhos das pastas
│   ├── extrator_pdf.py   # Funções de extração de dados do PDF
│   └── gerador_excel.py  # Geração da planilha Excel
├── testes/
│   └── teste.py      # Script de teste isolado por campo
├── main.py           # Ponto de entrada — execute este arquivo
└── requirements.txt
```

---

## Campos extraídos

Cada PDF gera uma linha no Excel com os seguintes campos:

- Número da Nota Fiscal
- Série
- Data de Emissão
- CNPJ do Emitente
- Razão Social
- Valor Total
- Chave de Acesso

---

## Como usar

**1. Clone o repositório**
```bash
git clone https://github.com/matheusteus/rpa-extracao-nota-fiscal.git
cd rpa-extracao-nota-fiscal
```

**2. Instale as dependências**
```bash
pip install -r requirements.txt
```

**3. Adicione os PDFs na pasta `entrada/`**

**4. Execute o script**
```bash
python main.py
```

**5. Acesse o resultado**

O arquivo `resultado.xlsx` será gerado automaticamente na pasta `saida/`.

---

## Autor

**Matheus Menezes** — [@matheusteus](https://github.com/matheusteus)
