import os
import shutil
import re
from datetime import datetime
from pathlib import Path

EXTENSOES_DOCUMENTOS = {
    '.pdf': 'PDF',
    '.epub': 'ePUB',
    '.doc': 'DOC',
    '.docx': 'DOCX',
    '.txt': 'TXT',
    '.html': 'HTML',
    '.mobi': 'MOBI',
}

TIPO_POR_EXTENSAO = {
    '.pdf': 'Artigo',
    '.epub': 'Livro',
    '.doc': 'Documento',
    '.docx': 'Documento',
    '.txt': 'Documento',
    '.html': 'Documento',
    '.mobi': 'Livro',
}

PADRAO_ANO = re.compile(r'(19|20)\d{2}')


def _extrair_ano(nome_arquivo: str) -> str | None:
    match = PADRAO_ANO.search(nome_arquivo)
    return match.group() if match else None


def listar_documentos(diretorio_base: str = "documentos") -> dict:
    caminho = Path(diretorio_base)
    if not caminho.exists():
        return {}

    por_tipo: dict[str, list[dict]] = {}
    por_ano: dict[str, list[dict]] = {}

    for item in caminho.rglob("*"):
        if not item.is_file():
            continue
        ext = item.suffix.lower()
        if ext not in EXTENSOES_DOCUMENTOS:
            continue

        info = {
            "nome": item.name,
            "caminho": str(item.relative_to(caminho)),
            "extensao": ext,
            "tipo_formatado": EXTENSOES_DOCUMENTOS[ext],
            "tipo_documento": TIPO_POR_EXTENSAO.get(ext, "Desconhecido"),
            "tamanho_bytes": item.stat().st_size,
            "modificado_em": datetime.fromtimestamp(item.stat().st_mtime).isoformat(),
        }

        tipo = EXTENSOES_DOCUMENTOS[ext]
        por_tipo.setdefault(tipo, []).append(info)

        ano = _extrair_ano(item.name) or "Sem ano"
        por_ano.setdefault(ano, []).append(info)

    if not any(por_tipo.values()) and not any(por_ano.values()):
        return {}
    return {"por_tipo": por_tipo, "por_ano": por_ano}


def _criar_arquivo_teste(diretorio_base: str = "documentos"):
    exemplos = {
        "artigo_introducao_2023.pdf": "Conteudo do artigo em PDF.",
        "artigo_revisao_2022.pdf": "Conteudo da revisao em PDF.",
        "livro_redes_2024.epub": "Conteudo do livro em ePUB.",
        "tese_doutorado_2023.pdf": "Conteudo da tese em PDF.",
        "manual_estudo_2024.txt": "Conteudo do manual em TXT.",
        "apostila_java_2024.html": "Conteudo da apostila em HTML.",
        "relatorio_2021.pdf": "Conteudo do relatorio em PDF.",
        "livro_algoritmos_2020.epub": "Conteudo do livro de algoritmos.",
        "artigo_pesquisa_2020.pdf": "Conteudo do artigo de pesquisa.",
        "guia_referencia_2022.mobi": "Conteudo do guia em MOBI.",
    }

    caminho = Path(diretorio_base)
    caminho.mkdir(parents=True, exist_ok=True)

    for nome, conteudo in exemplos.items():
        arquivo = caminho / nome
        if not arquivo.exists():
            arquivo.write_text(conteudo, encoding="utf-8")


def adicionar_documento(
    origem: str, diretorio_base: str = "documentos"
) -> dict:
    caminho_origem = Path(origem)
    if not caminho_origem.exists():
        return {"sucesso": False, "erro": f"Arquivo nao encontrado: {origem}"}

    ext = caminho_origem.suffix.lower()
    if ext not in EXTENSOES_DOCUMENTOS:
        return {
            "sucesso": False,
            "erro": f"Extensao '{ext}' nao suportada. "
            f"Suportadas: {', '.join(EXTENSOES_DOCUMENTOS.keys())}",
        }

    destino = Path(diretorio_base) / caminho_origem.name
    if destino.exists():
        return {
            "sucesso": False,
            "erro": f"Documento '{destino.name}' ja existe no acervo.",
        }

    shutil.copy2(str(caminho_origem), str(destino))
    return {"sucesso": True, "mensagem": f"Documento '{caminho_origem.name}' adicionado ao acervo."}


def renomear_documento(
    nome_atual: str, novo_nome: str, diretorio_base: str = "documentos"
) -> dict:
    caminho_base = Path(diretorio_base)
    arquivo_origem = caminho_base / nome_atual
    arquivo_destino = caminho_base / novo_nome

    if not arquivo_origem.exists():
        return {"sucesso": False, "erro": f"Documento '{nome_atual}' nao encontrado no acervo."}

    if arquivo_destino.exists():
        return {"sucesso": False, "erro": f"Documento '{novo_nome}' ja existe no acervo."}

    ext_origem = arquivo_origem.suffix.lower()
    ext_destino = arquivo_destino.suffix.lower()

    if ext_origem != ext_destino:
        return {"sucesso": False, "erro": "A extensao do arquivo nao pode ser alterada ao renomear."}

    arquivo_origem.rename(arquivo_destino)
    return {"sucesso": True, "mensagem": f"Documento renomeado de '{nome_atual}' para '{novo_nome}'."}


def remover_documento(
    nome: str, diretorio_base: str = "documentos"
) -> dict:
    caminho = Path(diretorio_base) / nome
    if not caminho.exists():
        return {"sucesso": False, "erro": f"Documento '{nome}' nao encontrado no acervo."}
    if not caminho.is_file():
        return {"sucesso": False, "erro": f"'{nome}' nao e um arquivo."}

    caminho.unlink()
    return {"sucesso": True, "mensagem": f"Documento '{nome}' removido do acervo."}


def obter_extensoes_suportadas() -> list[str]:
    return sorted(EXTENSOES_DOCUMENTOS.keys())
