<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per aver dato un'occhiata. Questo è un repository di ricerca, quindi alcune regole differiscono da quelle di un progetto comune.

## Preparazione

```bash
uv venv --python 3.11 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt   # the full environment; requirements.txt has only the 7 top-level pins
pip install ruff interrogate   # only for the lint step of the gate
```

## Controlli obbligatori

Ogni modifica deve superare tutti i seguenti controlli (gli stessi eseguiti dalla CI):

```bash
python -m pytest -q && \
ruff format --check scripts && ruff check scripts && \
interrogate -vv -f 100 scripts && \
python -m compileall scripts
```

## Regole

1. **Aggiungi o aggiorna un test per ogni comportamento che modifichi.** Una modifica senza un test che fallisce prima e passa dopo non è pronta.
2. **Non modificare mai un file congelato.** Congelati: `runs/<RUN_ID>/`, `the published release v0.1.1`. Una correzione entra in una nuova versione o in una nuova esecuzione, mai sul posto.
3. **Nessun dato privato.** Nessun percorso personale, token o indirizzo e-mail privato; l'unica eccezione sono i metadati pubblici dell'autore.

## Contributi graditi

Un comando della documentazione che fallisce; un controllo di integrità che fallisce su una copia non modificata; un numero pubblicato che non corrisponde al suo output; un problema di dipendenze; un disaccordo scientifico o editoriale, come issue pubblica.

## Pull request

Descrivi in poche righe che cosa è cambiato e perché. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza Apache-2.0 per il codice e CC-BY-4.0 per testo e dati, come indicato in `NOTICE`.

## Sicurezza

Segnala le vulnerabilità in privato; vedi `SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
