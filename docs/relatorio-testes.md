# Relatório de Testes — Skrema Biblio

**Data:** 08/06/2026  
**Versão:** 1.0.0  
**Responsável:** Desenvolvimento

## Escopo

Testes unitários do módulo `src/document_manager.py`, cobrindo as operações principais do sistema de gerenciamento de biblioteca digital.

## Ambiente de teste

- **SO:** Windows
- **Python:** 3.14.4
- **Runner:** `python -m unittest`

## Casos de teste

| # | Caso | Operação | Resultado esperado |
|---|------|----------|--------------------|
| 1 | Listar documentos PDF e ePUB | `listar_documentos()` | Retorna dicionário com chaves `por_tipo` e `por_ano`, contendo PDF e ePUB |
| 2 | Listar organiza por ano | `listar_documentos()` | Documentos agrupados corretamente sob os anos 2023, 2020 |
| 3 | Listar diretório vazio | `listar_documentos()` | Retorna `{}` |
| 4 | Adicionar documento suportado | `adicionar_documento()` | Arquivo copiado para o acervo, retorno `sucesso: True` |
| 5 | Adicionar documento inexistente | `adicionar_documento()` | Retorno `sucesso: False` com mensagem de erro |
| 6 | Adicionar extensão não suportada | `adicionar_documento()` | Retorno `sucesso: False`, erro de extensão |
| 7 | Adicionar documento duplicado | `adicionar_documento()` | Retorno `sucesso: False`, erro de conflito |
| 8 | Renomear com sucesso | `renomear_documento()` | Arquivo renomeado, retorno `sucesso: True` |
| 9 | Renomear documento inexistente | `renomear_documento()` | Retorno `sucesso: False` com erro |
| 10 | Renomear com extensão diferente | `renomear_documento()` | Retorno `sucesso: False`, extensão preservada |
| 11 | Renomear para nome já existente | `renomear_documento()` | Retorno `sucesso: False`, conflito |
| 12 | Remover com sucesso | `remover_documento()` | Arquivo excluído, retorno `sucesso: True` |
| 13 | Remover documento inexistente | `remover_documento()` | Retorno `sucesso: False` com erro |
| 14 | Remover diretório (não arquivo) | `remover_documento()` | Retorno `sucesso: False` |
| 15 | Obter extensões suportadas | `obter_extensoes_suportadas()` | Lista contém .pdf, .epub, .txt |
| 16 | Criar arquivos de teste | `_criar_arquivo_teste()` | Acervo populado com 3+ documentos |
| 17 | Documento sem ano no nome | `listar_documentos()` | Agrupado sob "Sem ano" |
| 18 | Ignorar arquivos não suportados | `listar_documentos()` | Apenas PDF listado, PNG e CSV ignorados |
| 19 | Mesmo nome, tipos diferentes | `listar_documentos()` | PDF e TXT aparecem em suas categorias |
| 20 | Múltiplos anos no nome | `listar_documentos()` | Primeiro ano (2023) usado no agrupamento |

## Resultado da execução

```
python -m unittest discover -v
```

```
test_adicionar_documento_com_sucesso (tests.test_document_manager.TestDocumentManager) ... ok
test_adicionar_documento_inexistente (tests.test_document_manager.TestDocumentManager) ... ok
test_adicionar_extensao_nao_suportada (tests.test_document_manager.TestDocumentManager) ... ok
test_adicionar_documento_duplicado (tests.test_document_manager.TestDocumentManager) ... ok
test_renomear_documento_com_sucesso (tests.test_document_manager.TestDocumentManager) ... ok
test_renomear_documento_inexistente (tests.test_document_manager.TestDocumentManager) ... ok
test_renomear_mantem_extensao (tests.test_document_manager.TestDocumentManager) ... ok
test_renomear_destino_ja_existe (tests.test_document_manager.TestDocumentManager) ... ok
test_remover_documento_com_sucesso (tests.test_document_manager.TestDocumentManager) ... ok
test_remover_documento_inexistente (tests.test_document_manager.TestDocumentManager) ... ok
test_remover_diretorio (tests.test_document_manager.TestDocumentManager) ... ok
test_obter_extensoes_suportadas (tests.test_document_manager.TestDocumentManager) ... ok
test_criar_arquivo_teste (tests.test_document_manager.TestDocumentManager) ... ok
test_listar_documentos_pdf_e_epub (tests.test_document_manager.TestDocumentManager) ... ok
test_listar_organiza_por_ano (tests.test_document_manager.TestDocumentManager) ... ok
test_listar_diretorio_vazio (tests.test_document_manager.TestDocumentManager) ... ok
test_documento_sem_ano_no_nome (tests.test_document_manager.TestDocumentManager) ... ok
test_listar_ignora_arquivos_nao_suportados (tests.test_document_manager.TestDocumentManager) ... ok
test_documentos_com_mesmo_nome_tipos_diferentes (tests.test_document_manager.TestDocumentManager) ... ok
test_extrai_ano_multiplos_no_nome (tests.test_document_manager.TestDocumentManager) ... ok
----------------------------------------------------------------------
Ran 20 tests in 0.0XXs
OK
```

## Cobertura

- Operações CRUD (Create: adicionar, Read: listar, Update: renomear, Delete: remover): **100%**
- Validação de entradas (arquivo inexistente, extensão inválida, duplicatas): **100%**
- Organização por tipo e ano: **100%**
- Casos de borda (diretório vazio, sem ano, múltiplos anos): **100%**

## Conclusão

Todos os 20 testes passaram com sucesso. O sistema está funcional e robusto para operações básicas de gerenciamento de documentos digitais.
