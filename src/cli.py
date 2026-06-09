import argparse
import sys
from pathlib import Path

from src.document_manager import (
    listar_documentos,
    adicionar_documento,
    renomear_documento,
    remover_documento,
    obter_extensoes_suportadas,
)


def formatar_listagem(resultado: dict) -> str:
    linhas = []

    if "por_tipo" in resultado:
        linhas.append("=" * 60)
        linhas.append("DOCUMENTOS ORGANIZADOS POR TIPO DE ARQUIVO")
        linhas.append("=" * 60)
        for tipo, docs in sorted(resultado["por_tipo"].items()):
            linhas.append(f"\n--- {tipo} ({len(docs)} documento(s)) ---")
            for doc in sorted(docs, key=lambda d: d["nome"]):
                linhas.append(f"  - {doc['nome']} ({doc['tamanho_bytes']} bytes)")

    if "por_ano" in resultado:
        linhas.append("\n" + "=" * 60)
        linhas.append("DOCUMENTOS ORGANIZADOS POR ANO DE PUBLICACAO")
        linhas.append("=" * 60)
        for ano, docs in sorted(resultado["por_ano"].items(), reverse=True):
            linhas.append(f"\n--- {ano} ({len(docs)} documento(s)) ---")
            for doc in sorted(docs, key=lambda d: d["nome"]):
                linhas.append(f"  - {doc['nome']} [{doc['tipo_formatado']}]")

    return "\n".join(linhas)


def cmd_listar(args):
    resultado = listar_documentos(args.diretorio)
    if not resultado:
        saida = "Nenhum documento encontrado."
    else:
        saida = formatar_listagem(resultado)
    print(saida)


def cmd_adicionar(args):
    resultado = adicionar_documento(args.arquivo, args.diretorio)
    if resultado["sucesso"]:
        print(f"OK: {resultado['mensagem']}")
    else:
        print(f"ERRO: {resultado['erro']}")
        sys.exit(1)


def cmd_renomear(args):
    resultado = renomear_documento(args.nome_atual, args.novo_nome, args.diretorio)
    if resultado["sucesso"]:
        print(f"OK: {resultado['mensagem']}")
    else:
        print(f"ERRO: {resultado['erro']}")
        sys.exit(1)


def cmd_remover(args):
    resultado = remover_documento(args.nome, args.diretorio)
    if resultado["sucesso"]:
        print(f"OK: {resultado['mensagem']}")
    else:
        print(f"ERRO: {resultado['erro']}")
        sys.exit(1)


def cmd_extensoes(args):
    exts = obter_extensoes_suportadas()
    print("Extensoes suportadas:")
    for ext in exts:
        print(f"  - {ext}")


def cmd_iniciar(args):
    from src.document_manager import _criar_arquivo_teste

    _criar_arquivo_teste(args.diretorio)
    caminho = Path(args.diretorio).resolve()
    print(f"Acervo de demonstracao criado em: {caminho}")


def main():
    parser = argparse.ArgumentParser(
        description="Skrema Biblio - Sistema de Gerenciamento de Biblioteca Digital"
    )
    parser.add_argument(
        "--diretorio", "-d",
        default="documentos",
        help="Diretorio do acervo (padrao: documentos)",
    )

    subparsers = parser.add_subparsers(dest="comando", help="Comandos disponiveis")

    p_listar = subparsers.add_parser("listar", help="Lista todos os documentos organizados por tipo e ano")

    p_adicionar = subparsers.add_parser("adicionar", help="Adiciona um documento ao acervo")
    p_adicionar.add_argument("arquivo", help="Caminho do arquivo a ser adicionado")

    p_renomear = subparsers.add_parser("renomear", help="Renomeia um documento no acervo")
    p_renomear.add_argument("nome_atual", help="Nome atual do documento")
    p_renomear.add_argument("novo_nome", help="Novo nome do documento")

    p_remover = subparsers.add_parser("remover", help="Remove um documento do acervo")
    p_remover.add_argument("nome", help="Nome do documento a ser removido")

    subparsers.add_parser("extensoes", help="Lista as extensoes de arquivo suportadas")

    p_iniciar = subparsers.add_parser(
        "iniciar", help="Cria um acervo de demonstracao com documentos de exemplo"
    )

    args = parser.parse_args()

    if not args.comando:
        parser.print_help()
        return

    comandos = {
        "listar": cmd_listar,
        "adicionar": cmd_adicionar,
        "renomear": cmd_renomear,
        "remover": cmd_remover,
        "extensoes": cmd_extensoes,
        "iniciar": cmd_iniciar,
    }

    comandos[args.comando](args)


if __name__ == "__main__":
    main()
