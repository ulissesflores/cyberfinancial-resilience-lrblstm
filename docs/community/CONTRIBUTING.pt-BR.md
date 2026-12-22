<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Como contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Obrigado pelo interesse. Este é um repositório de pesquisa, então algumas regras diferem das de um projeto comum.

## Preparação

```bash
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt   # the full environment; requirements.txt has only the 7 top-level pins
pip install ruff interrogate   # only for the lint step of the gate
```

## Verificações obrigatórias

Após cada alteração, todas as verificações a seguir devem passar (são as mesmas que o CI executa):

```bash
python -m pytest -q && \
ruff format --check scripts && ruff check scripts && \
interrogate -vv -f 100 scripts && \
python -m compileall scripts
```

## Regras

1. **Adicione ou atualize um teste para cada comportamento que você mudar.** Uma mudança sem um teste que falhe antes e passe depois não está pronta.
2. **Nunca edite um arquivo congelado.** Congelados: `runs/<RUN_ID>/`, `the published release v0.1.1`. Uma correção entra em uma nova versão ou em uma nova execução, nunca no lugar.
3. **Nenhum dado privado.** Nenhum caminho pessoal, token ou e-mail privado; a exceção são só os metadados públicos do autor.

## Contribuições bem-vindas

Um comando da documentação que falha; uma verificação de integridade que falha numa cópia sem alterações; um número publicado que não confere com a saída; um problema de dependência; uma divergência científica ou editorial, como issue pública.

## Pull requests

Descreva o que mudou e por quê em poucas linhas. Mantenha os commits pequenos; as mensagens de commit são em inglês, no imperativo, com título de no máximo 50 caracteres. As mudanças chegam ao `main` só por um pull request que passe nas verificações do CI.

Ao contribuir, você concorda que sua contribuição é licenciada sob Apache-2.0 para o código e CC-BY-4.0 para texto e dados, como indicado em `NOTICE`.

## Segurança

Relate vulnerabilidades em particular; veja `SECURITY.md`.

A participação segue o [Código de Conduta](../../CODE_OF_CONDUCT.md).
