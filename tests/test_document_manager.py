import os
import shutil
import tempfile
import unittest
from pathlib import Path

from src.document_manager import (
    listar_documentos,
    adicionar_documento,
    renomear_documento,
    remover_documento,
    obter_extensoes_suportadas,
    _criar_arquivo_teste,
)


class TestDocumentManager(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.acervo = Path(self.temp_dir) / "acervo_teste"
        self.acervo.mkdir()

    def tearDown(self):
        shutil.rmtree(self.temp_dir)

    def _criar_arquivo(self, nome: str, conteudo: str = "conteudo") -> Path:
        arquivo = self.acervo / nome
        arquivo.write_text(conteudo, encoding="utf-8")
        return arquivo

    def test_listar_documentos_pdf_e_epub(self):
        self._criar_arquivo("artigo_2023.pdf")
        self._criar_arquivo("livro_2024.epub")
        resultado = listar_documentos(str(self.acervo))
        self.assertIn("por_tipo", resultado)
        self.assertIn("por_ano", resultado)
        self.assertIn("PDF", resultado["por_tipo"])
        self.assertIn("ePUB", resultado["por_tipo"])
        self.assertEqual(len(resultado["por_tipo"]["PDF"]), 1)
        self.assertEqual(len(resultado["por_tipo"]["ePUB"]), 1)

    def test_listar_organiza_por_ano(self):
        self._criar_arquivo("artigo_2023.pdf")
        self._criar_arquivo("tese_2020.pdf")
        self._criar_arquivo("artigo_2023_2.pdf")
        resultado = listar_documentos(str(self.acervo))
        self.assertIn("2023", resultado["por_ano"])
        self.assertIn("2020", resultado["por_ano"])
        self.assertEqual(len(resultado["por_ano"]["2023"]), 2)

    def test_listar_diretorio_vazio(self):
        resultado = listar_documentos(str(self.acervo))
        self.assertEqual(resultado, {})

    def test_adicionar_documento_com_sucesso(self):
        origem = Path(self.temp_dir) / "fonte.pdf"
        origem.write_text("conteudo pdf", encoding="utf-8")
        resultado = adicionar_documento(str(origem), str(self.acervo))
        self.assertTrue(resultado["sucesso"])
        self.assertTrue((self.acervo / "fonte.pdf").exists())

    def test_adicionar_documento_inexistente(self):
        resultado = adicionar_documento("nao_existe.pdf", str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("nao encontrado", resultado["erro"])

    def test_adicionar_extensao_nao_suportada(self):
        origem = Path(self.temp_dir) / "arquivo.zip"
        origem.write_text("conteudo", encoding="utf-8")
        resultado = adicionar_documento(str(origem), str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("nao suportada", resultado["erro"])

    def test_adicionar_documento_duplicado(self):
        origem = Path(self.temp_dir) / "duplicado.pdf"
        origem.write_text("conteudo", encoding="utf-8")
        adicionar_documento(str(origem), str(self.acervo))
        resultado = adicionar_documento(str(origem), str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("ja existe", resultado["erro"])

    def test_renomear_documento_com_sucesso(self):
        self._criar_arquivo("antigo.pdf")
        resultado = renomear_documento("antigo.pdf", "novo.pdf", str(self.acervo))
        self.assertTrue(resultado["sucesso"])
        self.assertFalse((self.acervo / "antigo.pdf").exists())
        self.assertTrue((self.acervo / "novo.pdf").exists())

    def test_renomear_documento_inexistente(self):
        resultado = renomear_documento("inexistente.pdf", "novo.pdf", str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("nao encontrado", resultado["erro"])

    def test_renomear_mantem_extensao(self):
        self._criar_arquivo("arquivo.pdf")
        resultado = renomear_documento("arquivo.pdf", "arquivo.epub", str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("extensao", resultado["erro"])

    def test_renomear_destino_ja_existe(self):
        self._criar_arquivo("primeiro.pdf")
        self._criar_arquivo("segundo.pdf")
        resultado = renomear_documento("primeiro.pdf", "segundo.pdf", str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("ja existe", resultado["erro"])

    def test_remover_documento_com_sucesso(self):
        self._criar_arquivo("remover.pdf")
        resultado = remover_documento("remover.pdf", str(self.acervo))
        self.assertTrue(resultado["sucesso"])
        self.assertFalse((self.acervo / "remover.pdf").exists())

    def test_remover_documento_inexistente(self):
        resultado = remover_documento("inexistente.pdf", str(self.acervo))
        self.assertFalse(resultado["sucesso"])
        self.assertIn("nao encontrado", resultado["erro"])

    def test_remover_diretorio(self):
        subdir = self.acervo / "subdir"
        subdir.mkdir()
        resultado = remover_documento("subdir", str(self.acervo))
        self.assertFalse(resultado["sucesso"])

    def test_obter_extensoes_suportadas(self):
        exts = obter_extensoes_suportadas()
        self.assertIn(".pdf", exts)
        self.assertIn(".epub", exts)
        self.assertIn(".txt", exts)
        self.assertGreater(len(exts), 3)

    def test_criar_arquivo_teste(self):
        _criar_arquivo_teste(str(self.acervo))
        documentos = listar_documentos(str(self.acervo))
        total = sum(len(v) for v in documentos["por_tipo"].values())
        self.assertGreaterEqual(total, 3)

    def test_documento_sem_ano_no_nome(self):
        self._criar_arquivo("notas_aula.pdf")
        resultado = listar_documentos(str(self.acervo))
        self.assertIn("Sem ano", resultado["por_ano"])

    def test_listar_ignora_arquivos_nao_suportados(self):
        self._criar_arquivo("foto.png", "imagem")
        self._criar_arquivo("dados.csv", "a,b,c")
        self._criar_arquivo("documento_valido.pdf")
        resultado = listar_documentos(str(self.acervo))
        self.assertIn("PDF", resultado["por_tipo"])
        self.assertEqual(len(resultado["por_tipo"]), 1)

    def test_documentos_com_mesmo_nome_tipos_diferentes(self):
        self._criar_arquivo("relatorio.pdf")
        self._criar_arquivo("relatorio.txt")
        resultado = listar_documentos(str(self.acervo))
        self.assertIn("PDF", resultado["por_tipo"])
        self.assertIn("TXT", resultado["por_tipo"])

    def test_extrai_ano_multiplos_no_nome(self):
        self._criar_arquivo("relatorio_2023_final_2024.pdf")
        resultado = listar_documentos(str(self.acervo))
        # deve usar o primeiro ano encontrado
        self.assertIn("2023", resultado["por_ano"])
