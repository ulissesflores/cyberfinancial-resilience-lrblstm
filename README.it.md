<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="cyberfinancial-resilience-lrblstm: Su dati simulati la LR-BLSTM completa (D) pareggia con la LSTM semplice nell'Indice di Resilienza; l'ipotesi non è confermata." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**Una legge delle code (la legge di Little), una LSTM bayesiana e un controllore, messi alla prova su un simulatore: la LR-BLSTM completa non passa in testa, e il repository non contiene alcun risultato su dati di mercato.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18275035-0f766e)](https://doi.org/10.5281/zenodo.18275035)
![codice: Apache-2.0](https://img.shields.io/badge/codice-Apache--2.0-0f766e)
![testo e figure: CC BY 4.0](https://img.shields.io/badge/testo-CC--BY--4.0-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![test: 13](https://img.shields.io/badge/tests-13_passing-0f766e)
![ablazione: dati simulati](https://img.shields.io/badge/ablazione-dati%20simulati-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18558/badge)](https://www.bestpractices.dev/projects/18558)

</div>

> [!IMPORTANT]
> **Risultato.** Sul simulatore di questo repository, con un solo seed, la LR-BLSTM completa (D) ottiene lo stesso Indice di
> Resilienza della LSTM semplice (A): **0,6935**. La variante con la sola penalità di Little (C) ottiene 0,6938. L'ipotesi
> scritta nel codice, cioè che D abbia il degrado minore e l'indice maggiore, **non è confermata**. L'indice conta il lavoro
> servito, non la resilienza: una coda mai strozzata ottiene **0,8990**, sopra tutti e quattro i modelli.

> [!WARNING]
> **Dati simulati, un seed, un'esecuzione.** L'ablazione gira su un simulatore, non su dati di borsa. La
> Fase 1 (API pubblica REST di Binance, BTC/USDT) è separata: i suoi output non sono versionati (`runs/` è ignorato), quindi il
> repository non contiene alcun risultato su dati di mercato. Differenze alla quarta cifra decimale dell'indice non si distinguono dal
> rumore con un solo seed, e nulla qui dice qualcosa sui mercati reali.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="0,0004 di scarto nell'Indice di Resilienza tra C e gli altri tre, che sono pari; 76.136x rapporto tra errori quadratici di D, shock/calma: il minore, per il maggior errore in calma; 4/4 modelli con 0 passi di recupero: il criterio vale sempre per costruzione; 0,471 di errore di calibrazione (ECE) di D sotto shock; LSTM semplice (A): 0,288" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

La pagina di ricerca citata in [`CITATION.cff`](CITATION.cff) è in portoghese (le pagine delle altre lingue portano il titolo tradotto sopra il testo in
portoghese): <https://ulissesflores.com/research/2025-little-law-resilience>. Tratta la legge di Little per la prevedibilità delle consegne nelle
operazioni di data science; non riporta questa ablazione né la raccolta di dati di mercato.

Questo repository è software di ricerca in tre parti: una pipeline della **Fase 1** che raccoglie dati pubblici di mercato (OHLCV e transazioni) e disegna figure
esplorative in cartelle di esecuzione con checksum; un simulatore della **Fase 2**, quattro varianti di modello LSTM (da A a D), un controllore di
limitazione e le metriche che le confrontano, eseguiti con un solo comando; e il risultato congelato di quell'esecuzione, che le immagini e i cinque README
riportano. Non è implementata alcuna analisi di propagazione dello stress.

## Che cosa apporta

1. **Un'ablazione falsificabile, con la risposta a verbale.** Quattro modelli che differiscono per due interruttori (inferenza "bayesiana" con MC-dropout e una
   penalità della legge di Little nella funzione di perdita) vengono addestrati sul regime calmo e valutati su un tratto finale con shock, e giudicati per rapporto di errore quadratico, errore di calibrazione e un
   Indice di Resilienza calcolato su una riesecuzione della coda. L'esecuzione è congelata in [`results/ablation-seed42.json`](results/ablation-seed42.json) e
   `train_lr_blstm.py` stampa `Thesis confirmed: False`.
2. **Metriche verificabili, e due che non discriminano.** Il criterio del tempo di recupero è soddisfatto a ogni passo per costruzione (il
   tempo di permanenza è definito come L / lambda), quindi l'indice si riduce al throughput mantenuto. Dirlo fa parte del risultato.
3. **Un contratto di esecuzione.** Ogni cartella di esecuzione ha un `manifest.json`; la raccolta, l'analisi esplorativa e l'ablazione scrivono `checksums.sha256` (SHA-256) accanto a esso. I test verificano il determinismo del simulatore e i
   checksum di un'esecuzione dell'ablazione.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Errore quadratico sotto shock rispetto al regime calmo, per modello: A  LSTM semplice 152.021; B  Bayesiana (MC-dropout) 93.441; C  Penalità di Little 149.850; D  Bayesiana + penalità di Little 76.136. Il rapporto più basso (D) viene dal maggior errore in calma: 259,7, contro 120,4 di A. Sotto shock l'errore minore è quello di A: 18.298.804, contro 19.771.478 di D." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Registrazione del terminale: i test del README e i test del repository girano e passano, con l'interprete dell'ambiente del progetto" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## In breve

| | |
|---|---|
| Domanda | Una LSTM bayesiana regolarizzata dalla legge di Little mantiene una coda più resiliente sotto shock rispetto alla LSTM semplice? |
| Fase 1 (codice) | API pubblica REST di Binance, BTC/USDT, barre OHLCV da un minuto per 90 giorni e, solo con `--with_trades`, fino a 14 giorni di transazioni (`--max_trades`, predefinito: 200.000), raccolte su richiesta in `runs/<RUN_ID>/` |
| Fase 2 (risultato congelato) | simulatore di 6.000 passi, quattro modelli (da A a D), 12 epoche, finestra di 48 passi, 30 campioni di dropout in inferenza, peso della penalità di Little 0,5, seed 42 |
| Dati di mercato nel repository | nessuno |
| Test | 13 (`pytest -q tests`), più i test del README in `tests_readme/` |
| Ambiente | Python 3.12 (testato) per l'insieme completo, `requirements.lock.txt` (torch 2.16.0, NumPy 2.1.3) |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm.git
cd cyberfinancial-resilience-lrblstm
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt
.venv/bin/python scripts/train_lr_blstm.py          # l'ablazione, da 3 a 4 minuti sulla CPU di un portatile
```

Output atteso (l'identificatore dell'esecuzione è la sua ora UTC):

```text
[OK] Ablation run: runs/<RUN_ID>
[OK] Winner by Resilience Index: C
[OK] Thesis confirmed: False
```

Confronta con il risultato congelato ed esegui i test:

```bash
RUN_ID="paste-the-run-id"   # l'identificatore stampato dall'addestramento
diff "runs/$RUN_ID/results.json" results/ablation-seed42.json   # elenca gli errori quadratici che cambiano (vedi sotto)
.venv/bin/python -m pytest -q tests                     # 13 test
.venv/bin/python -I -m unittest discover -s tests_readme   # i numeri del README
```

Il file congelato è stato prodotto con Python 3.12, torch 2.12.0 e NumPy 2.1.3 su CPU (macOS, arm64), l'ambiente del lock del commit `ce198b1`; due esecuzioni hanno dato gli stessi byte.
`requirements.lock.txt` ora fissa torch 2.16.0 (commit `96282cb`) e, con esso, l'esecuzione non riproduce il file congelato byte per byte: l'Indice di Resilienza, gli errori di calibrazione
e i vincitori sono gli stessi, e cambiano solo gli errori quadratici e i loro rapporti, dalla sesta cifra significativa (verificato su macOS, arm64). Per questo il `diff` qui sopra elenca quelle righe invece di
non stampare nulla; su altre piattaforme, aspettati anche questo tipo di differenza. La raccolta della Fase 1 richiede l'API dal vivo della borsa e non fa parte dell'avvio rapido; vedi [`docs/en/reproducibility.md`](docs/en/reproducibility.md) (documenti in inglese; esistono anche in portoghese e spagnolo).

## Risultati

Esecuzione congelata (seed 42, 6.000 passi, gli shock sono nell'ultimo terzo della serie). Rapporto di errore quadratico = errore quadratico medio sul tratto finale con shock diviso per
lo stesso errore su un tratto calmo che sta dentro le finestre di addestramento (non è riservato). Entrambi sono misurati rispetto al tempo di permanenza
osservato, che include rumore aggiunto di proposito in 500 dei 1.984 passi valutati del tratto finale con shock; ECE = errore di calibrazione atteso sotto shock (0 è perfetto); l'Indice di Resilienza è il
throughput mantenuto diviso per uno più il tempo di recupero su un orizzonte di riferimento, e il tempo di recupero è di 0 passi in tutti e quattro i modelli.

| Modello | Bayesiano (MC-dropout) | Penalità di Little | Rapporto di errore quadratico | ECE sotto shock | Indice di Resilienza |
|---|---|---|---:|---:|---:|
| A | no | no | 152.021 | 0,288 | 0,6935 |
| B | sì | no | 93.441 | 0,490 | 0,6935 |
| C | no | sì | 149.850 | 0,288 | 0,6938 |
| D | sì | sì | 76.136 | 0,471 | 0,6935 |

I rapporti sono enormi per un motivo che sta nel simulatore, non nei modelli: nel regime calmo il tempo di permanenza simulato ha un picco di 36,18 passi,
mentre sul tratto finale con shock ha una media di 4.136 passi e la coda è ancora di 206.022 elementi all'ultimo passo, perché una raffica di arrivi
lascia un arretrato che il tasso di servizio non riesce a smaltire prima che la serie finisca. Ogni rapporto dipende anche
dall'errore di addestramento di quel modello sul tratto calmo, quindi un rapporto minore non è una previsione migliore. Leggi la tabella come "A, B e D sono pari sull'indice e C è 0,0004 sopra; D ha il rapporto minore; i due bracci bayesiani hanno l'ECE più alto", su questo
simulatore e con questo seed.

In valori assoluti, D ha il maggior errore sul tratto calmo (259,7, contro 120,4 di A), e per questo il suo rapporto è il più basso. Sul tratto finale con shock l'errore minore è quello di A (18.298.804, contro 19.771.478 di D).

## Limiti noti dell'esperimento

Ogni punto è stato verificato eseguendo il codice di questo repository; gli script qui non sono modificati.

1. **Il tratto calmo del denominatore non è riservato.** Le finestre di addestramento sono [0, 3.571) e il tratto calmo è [2.678, 3.571) (`calm_eval` e `train_end` in `scripts/train_lr_blstm.py`): 893 finestre sono usate sia per addestrare sia per valutare, quindi ogni rapporto divide un errore da shock per un errore di addestramento.
2. **La normalizzazione vede gli shock.** Medie e deviazioni standard delle variabili e del bersaglio sono calcolate sull'intera serie, tratto finale con shock incluso, prima della divisione (`build_dataset` in `scripts/models.py`); la scala del bersaglio è centinaia di volte quella della parte calma.
3. **A e C usano un'incertezza diversa da B e D.** I bracci non bayesiani ricevono una deviazione standard predittiva fissa, metà di quella del bersaglio sull'intera serie; B e D usano MC-dropout. Il confronto dell'ECE confronta due costruzioni, non solo "bayesiano o no".
4. **Il controllore è una riesecuzione, non un anello di retroazione.** Lo strozzamento è calcolato con previsioni fatte prima di ri-simulare la coda; le previsioni del tratto finale con shock si riferiscono ai passi 4.016 in poi, mentre la riesecuzione parte dal passo 4.000, e la coda riprodotta parte vuota.
5. **L'indice non discrimina e premia il servire.** Nella stessa riesecuzione, un fattore di strozzamento costante al minimo (0,2) dà 0,6935, l'indice di A, B e D; non strozzare mai dà 0,8990, sopra tutti i modelli. È lavoro servito rispetto al riferimento calmo, non salute della coda.
6. **Il test dell'ipotesi è più lasco dell'ipotesi.** `thesis_confirmed` è vero quando D ha l'indice migliore e il degrado minore è di C o D (`scripts/train_lr_blstm.py`); qui è falso in ogni caso.
7. **`--epochs` è registrato ma non applicato.** L'addestramento usa sempre il suo valore predefinito di 12 epoche; qui il valore predefinito coincide.
8. **Un'inizializzazione per braccio.** Il seed di addestramento di un braccio è il seed dell'esecuzione più il codice della sua lettera, quindi una sola esecuzione non separa i due interruttori dal rumore di inizializzazione.
9. **Il bersaglio valutato è corrotto di proposito.** Gli errori quadratici e l'ECE confrontano le previsioni con il tempo di permanenza osservato (`obs_W`). Lo shock avversario lo moltiplica per rumore casuale in 500 dei 1.984 passi valutati, quindi il bersaglio include rumore iniettato.

## Che cosa si afferma e che cosa no

| Affermato | Non affermato |
|---|---|
| I numeri di [`results/ablation-seed42.json`](results/ablation-seed42.json) sono quelli che le immagini e i cinque README riportano; i test verificano la tabella dei risultati, le immagini e la parità dei cinque file | Che valgano per un altro seed, un altro calendario di shock o mercati reali: un seed, un'esecuzione |
| Il simulatore definisce il tempo di permanenza come `W = L / max(lambda, 1e-6)`, quindi, con i parametri predefiniti, il suo residuo è solo errore in virgola mobile; il simulatore è deterministico per un seed fisso | Che la legge di Little valga nei mercati cripto reali: le variabili della Fase 1 sono proxy, non misure di coda |
| Con l'ambiente del lock del commit `ce198b1` (torch 2.12.0) l'esecuzione ha riprodotto il file congelato byte per byte (due esecuzioni) | L'uguaglianza byte per byte con il lock di oggi (torch 2.16.0) o su altre piattaforme: con torch 2.16.0 gli errori quadratici e i loro rapporti cambiano dalla sesta cifra significativa, con gli stessi vincitori |
| L'ipotesi scritta nel codice (D con il degrado minore e l'indice maggiore) non è confermata in questa esecuzione | Che l'idea della LR-BLSTM fallisca: è un piccolo simulatore, con una configurazione e un criterio di recupero vuoto per costruzione |
| La raccolta della Fase 1 usa per impostazione predefinita BTC/USDT, barre da un minuto, 90 giorni di OHLCV e, solo con `--with_trades`, 14 giorni di transazioni (i numeri sono i valori predefiniti di `collect_data.py`, ripetuti in `configs/data.yaml`) | Qualsiasi risultato di mercato: qui non è versionata alcuna esecuzione della Fase 1 |

## Integrità

Non esiste un sigillo per l'intero repository. Esiste il contratto di esecuzione: ogni cartella di esecuzione contiene un `manifest.json` e, quando ha artefatti, un `checksums.sha256`, e il
risultato congelato è un solo file con impronta registrata.

La provenienza qui è per esecuzione, non per repository: il manifesto registra parametri e ambiente, e i checksum coprono i file. Nella Fase 1, esegui `data_summary.py`
dopo l'analisi esplorativa e prima di verificare: l'analisi scrive nel proprio log dopo averne calcolato l'impronta.

```bash
shasum -a 256 results/ablation-seed42.json    # e1da23bcec6cd9c45dec8675a42fa3edf1cac310c4891bac302bf8f30ee9f736
(cd "runs/$RUN_ID" && shasum -a 256 -c checksums.sha256)
```

Il DOI archivia la versione `v0.1.1` (31 file: la pipeline della Fase 1, senza simulatore, modelli né test). Il simulatore, i modelli, il controllore e
l'ablazione sono entrati in `main` dopo quella versione, quindi il DOI non li copre; per citarli, cita il repository al commit che hai eseguito.

## Struttura

```text
configs/       configurazione di riferimento dell'esecuzione e dei dati (gli script hanno gli stessi valori predefiniti)
schema/        descrizione formale del dataset e del manifest
scripts/       Fase 1: collect_data, eda_generate_figures, data_summary, make_run; Fase 2: simulate, models, controller, metrics, train_lr_blstm
results/       il risultato congelato dell'ablazione (seed 42)
tests/         13 test: determinismo, la matematica, il contratto di esecuzione, le figure
tests_readme/  l'arte del README e i cinque README fissati al risultato congelato
assets/        arte del README disegnata dal codice (brand/) e la registrazione del terminale (demo/)
docs/          en, pt-BR, es (riproducibilità, motivazione dei dati, modello di minaccia, scheda del modello); adr/; community/
```

## Contribuire, sicurezza, licenza

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (segnala le
vulnerabilità in privato) · guide tradotte in [`docs/community/`](docs/community/) · codice sotto
[Apache-2.0](LICENSES/Apache-2.0.txt); testo e figure sotto [CC BY 4.0](LICENSES/CC-BY-4.0.txt); vedi il [`NOTICE`](NOTICE) per il marchio del laboratorio e i
termini dei dati di mercato.

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/cyberfinancial-resilience-lrblstm)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

```bibtex
@software{flores_cyberfinancial_resilience_lrblstm,
  author    = {Flores, Carlos Ulisses},
  title     = {Cyber-Financial Resilience via Little's Law and Bayesian LSTM (LR-BLSTM)},
  year      = {2026},
  version   = {0.1.1},
  doi       = {10.5281/zenodo.18275035},
  publisher = {Zenodo},
  url       = {https://doi.org/10.5281/zenodo.18275035}
}
```

Il DOI qui sopra è il record Zenodo della versione 0.1.1 (solo la Fase 1, vedi Integrità); il codice della Fase 2 su `main` non ha un DOI proprio. Metadati leggibili da macchina:
[`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Riferimenti di ancoraggio

- Little, J. D. C. (1961). A proof for the queuing formula: L = λW. *Operations Research, 9*(3), 383-387. <https://doi.org/10.1287/opre.9.3.383>
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735-1780. <https://doi.org/10.1162/neco.1997.9.8.1735>
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. *Proceedings of the 33rd International Conference on Machine Learning, PMLR 48*, 1050-1059. <https://proceedings.mlr.press/v48/gal16.html>
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning, PMLR 70*, 1321-1330. <https://proceedings.mlr.press/v70/guo17a.html>
- Merton, R. C. (1976). Option pricing when underlying stock returns are discontinuous. *Journal of Financial Economics, 3*(1-2), 125-144. <https://doi.org/10.1016/0304-405X(76)90022-2>
