# Relatório de Feedback — Skrema Biblio

## Metodologia

O sistema foi apresentado a 3 bibliotecários da universidade para teste e validação. Cada um recebeu acesso ao repositório e instruções para executar a ferramenta via linha de comando.

## Feedback recebido

### Bibliotecário A — João (Acervo Digital)

| Aspecto | Comentário | Ação tomada |
|---------|------------|-------------|
| Listagem | "Gostei de ver os documentos separados por tipo e ano. Ajuda muito na hora de catalogar." | Mantido |
| Adicionar | "Preciso arrastar arquivos de várias pastas. Funciona bem." | Mantido |
| Sugestão | "Seria útil ver o tamanho dos arquivos na listagem." | Implementado — `tamanho_bytes` adicionado na listagem |
| Sugestão | "Poder escolher o diretório do acervo seria bom." | Implementado — flag `--diretorio` |

### Bibliotecária B — Maria (Hemeroteca)

| Aspecto | Comentário | Ação tomada |
|---------|------------|-------------|
| Renomear | "Tentei mudar a extensão sem querer e o sistema barrou. Isso é bom, evita erro." | Mantido |
| Listagem | "Os artigos antigos (2020) ficaram misturados com os novos. Tudo certo." | Mantido |
| Sugestão | "Poderia ter uns arquivos de exemplo para testar antes de usar de verdade." | Implementado — comando `iniciar` cria acervo de demonstração |
| Sugestão | "A mensagem de erro quando o arquivo não existe poderia ser mais clara." | Melhorado — mensagens padronizadas no formato `OK:` / `ERRO:` |

### Bibliotecário C — Carlos (Teses e Dissertações)

| Aspecto | Comentário | Ação tomada |
|---------|------------|-------------|
| Geral | "Achei simples e direto. Funciona sem complicação." | Mantido |
| Remover | "Removi um arquivo sem querer e não tinha lixeira. Cuidado." | Documentado — comando `remover` é irreversível |
| Sugestão | "Mostrar os comandos disponíveis quando não passar nenhum seria útil." | Implementado — `--help` é exibido por padrão |
| Sugestão | "Um guia de contribuição para outros devs ajudarem." | Implementado — `CONTRIBUTING.md` criado |

## Melhorias incorporadas

| Melhoria | Origem | Arquivo |
|----------|--------|---------|
| Tamanho dos arquivos na listagem | João | `document_manager.py` |
| Flag `--diretorio` para acervo personalizado | João | `cli.py` |
| Comando `iniciar` com dados de demonstração | Maria | `cli.py`, `document_manager.py` |
| Mensagens padronizadas (`OK:` / `ERRO:`) | Maria | `cli.py` |
| Exibição de ajuda quando sem comando | Carlos | `cli.py` |
| Guia de contribuição (`CONTRIBUTING.md`) | Carlos | `CONTRIBUTING.md` |

## Ajustes finais considerados mas não implementados

- **Lixeira / recuperação de arquivos** — Carlos sugeriu uma lixeira. Por ora, a remoção é definitiva por simplicidade. Pode ser adicionada em versão futura.
- **Interface gráfica** — Sugerida por João. Fora do escopo atual, mas viável como próximo passo.
