# Guia de Contribuição

Obrigado por se interessar em contribuir com o Skrema Biblio! Este guia descreve o fluxo de trabalho para colaborar com o projeto.

## Fluxo de trabalho

### 1. Fork e clone

Faça um fork do repositório oficial e clone o seu fork:

```bash
git clone https://github.com/SEU_USUARIO/skrema-biblio.git
cd skrema-biblio
```

Adicione o repositório original como remote:

```bash
git remote add upstream https://github.com/Skrema/skrema-biblio.git
```

### 2. Crie uma branch

As alterações devem ser feitas em uma branch separada:

```bash
git checkout -b minha-feature
```

Nomeie a branch de forma descritiva: `fix/correcao-nomes`, `feat/nova-extensao`, `docs/atualiza-readme`.

### 3. Faça commits claros

Cada commit deve representar uma alteração lógica e coesa.

Use o padrão de mensagens:

```
tipo: descrição concisa

Corpo opcional explicando o motivo da alteração.
```

**Tipos:** `feat` (nova funcionalidade), `fix` (correção), `docs` (documentação), `test` (testes), `refactor` (refatoração), `style` (formatação).

Exemplo:

```
feat: adicionar suporte a arquivos .docx
```

### 4. Mantenha seu fork atualizado

Antes de abrir um pull request, sincronize com o upstream:

```bash
git fetch upstream
git checkout main
git merge upstream/main
git checkout minha-feature
git rebase main
```

### 5. Teste suas alterações

Execute os testes existentes e, se possível, adicione testes para a nova funcionalidade:

```bash
python -m unittest discover -v
```

### 6. Faça push e abra um Pull Request

```bash
git push origin minha-feature
```

Depois, no GitHub, abra um Pull Request da sua branch para a `main` do repositório original.

### 7. Pull Request (PR)

No descritivo do PR, inclua:

- O que a alteração faz
- Por que é necessária
- Como testar
- Screenshots, se aplicável (para mudanças na CLI)

### 8. Code Review

Mantenha-se disponível para responder perguntas e fazer ajustes solicitados durante o review.

## Boas práticas

- Escreva código claro e comentado apenas quando necessário
- Mantenha a compatibilidade com Python 3.10+
- Siga o estilo PEP 8
- Não quebre testes existentes
- Documente novas funcionalidades no README

## Reportando problemas

Abra uma issue no GitHub descrevendo:

- Comportamento esperado
- Comportamento observado
- Passos para reproduzir
- Ambiente (SO, versão do Python)

## Dúvidas

Entre em contato abrindo uma issue ou discussion no repositório.
