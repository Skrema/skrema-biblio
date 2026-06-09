# Skrema Biblio

Sistema de gerenciamento de biblioteca digital desenvolvido em Python para facilitar a gestão de documentos digitais (PDF, ePUB, DOC, TXT, HTML, MOBI) de uma biblioteca universitária.

## Funcionalidades

- **Listar documentos** — organizados por tipo de arquivo e por ano de publicação
- **Adicionar documentos** — copia arquivos para o acervo com validação de formato
- **Renomear documentos** — altera o nome preservando a extensão original
- **Remover documentos** — exclui documentos do acervo
- **Extensões suportadas** — consulta os formatos aceitos pelo sistema

## Estrutura do projeto

```
skrema-biblio/
├── src/
│   ├── __init__.py
│   ├── cli.py                # Interface de linha de comando
│   └── document_manager.py   # Lógica principal de manipulação
├── tests/
│   ├── __init__.py
│   └── test_document_manager.py
├── docs/
│   ├── relatorio-testes.md
│   └── feedback.md
├── documentos/               # Diretório padrão do acervo
├── README.md
├── CONTRIBUTING.md
└── pyproject.toml
```

## Instalação

```bash
# Clone o repositório
git clone https://github.com/Skrema/skrema-biblio.git
cd skrema-biblio

# (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# Execute diretamente (sem instalação)
python -m src.cli --help
```

## Uso

### Criar acervo de demonstração

```bash
python -m src.cli iniciar
```

### Listar documentos

```bash
python -m src.cli listar
```

### Adicionar documento

```bash
python -m src.cli adicionar caminho/do/arquivo.pdf
```

### Renomear documento

```bash
python -m src.cli renomear nome_atual.pdf novo_nome.pdf
```

### Remover documento

```bash
python -m src.cli remover nome_do_arquivo.pdf
```

### Listar extensões suportadas

```bash
python -m src.cli extensoes
```

### Diretório personalizado

```bash
python -m src.cli --diretorio /caminho/para/acervo listar
```

## Extensões suportadas

| Extensão | Tipo        |
|----------|-------------|
| .pdf     | PDF         |
| .epub    | ePUB        |
| .doc     | DOC         |
| .docx    | DOCX        |
| .txt     | TXT         |
| .html    | HTML        |
| .mobi    | MOBI        |

## Testes

```bash
python -m unittest discover -v
```
