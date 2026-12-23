<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="cyberfinancial-resilience-lrblstm: On simulated data the full LR-BLSTM (D) ties with the plain LSTM on the Resilience Index; the hypothesis is not confirmed." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**A queueing law (Little's Law), a Bayesian LSTM and a controller, tested on a simulator: the full LR-BLSTM does not come out ahead, and the repository holds no market-data result.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18275035-0f766e)](https://doi.org/10.5281/zenodo.18275035)
![code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-0f766e)
![text and figures: CC BY 4.0](https://img.shields.io/badge/text-CC--BY--4.0-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![tests: 13](https://img.shields.io/badge/tests-13_passing-0f766e)
![ablation data: simulated](https://img.shields.io/badge/ablation%20data-simulated-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18558/badge)](https://www.bestpractices.dev/projects/18558)

</div>

> [!IMPORTANT]
> **Finding.** On the simulator of this repository, with one seed, the full LR-BLSTM (D) scores the same Resilience Index as
> the plain LSTM (A): **0.6935**. The variant with the Little penalty alone (C) scores 0.6938. The hypothesis written in the
> code, that D has the lowest degradation and the highest index, is **not confirmed**. The index counts the work served, not
> resilience: a queue that is never throttled scores **0.8990**, above all four models.

> [!WARNING]
> **Simulated data, one seed, one run.** The ablation runs on a simulator, not on exchange data. The
> Phase 1 pipeline (Binance public REST, BTC/USDT) is separate: its outputs are not versioned (`runs/` is ignored), so the
> repository holds no market-data result. Differences in the fourth decimal of the index cannot be told from noise with one
> seed, and nothing here says anything about real markets.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="0.0004 gap in Resilience Index between C and the other three, which tie; 76,136x squared-error ratio of D, shock over calm: the lowest, from the highest calm error; 4/4 models with 0 recovery steps: the criterion always holds by construction; 0.471 calibration error (ECE) of D under shock; plain LSTM (A): 0.288" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

The research page cited by [`CITATION.cff`](CITATION.cff) is in Portuguese (the pages in the other languages carry a translated title over the
Portuguese text): <https://ulissesflores.com/research/2025-little-law-resilience>. It treats Little's Law for delivery predictability in
data science operations; it does not report this ablation or the market-data collection.

This repository is research software in three parts: a **Phase 1** pipeline that collects public market data (OHLCV and trades) and draws exploratory
figures into run directories with checksums; a **Phase 2** simulator, four LSTM model variants (A to D), a throttling controller and the
metrics that compare them, run as one command; and the frozen result of that run, which the pictures and the five READMEs print.
No stress-propagation analysis is implemented.

## What this contributes

1. **A falsifiable ablation, with its answer on the record.** Four models that differ by two switches (MC-dropout "Bayesian" inference, a
   Little's Law penalty in the loss) are trained on the calm regime and evaluated on a shocked tail, scored by squared-error ratio, calibration error and a Resilience Index computed on a replay of the queue. The run is frozen in [`results/ablation-seed42.json`](results/ablation-seed42.json) and `train_lr_blstm.py` prints
   `Thesis confirmed: False`.
2. **Metrics that can be audited, and two that cannot discriminate.** The recovery-time criterion is satisfied at every step by construction (the
   lead time is defined as L / lambda), so the index reduces to maintained throughput. Saying so is part of the result.
3. **A run contract.** Every run directory has a `manifest.json`; the collection, the exploratory analysis and the ablation write `checksums.sha256` (SHA-256) beside it. The tests check the determinism of the simulator and the
   checksums of an ablation run.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Squared error under shock over calm regime, by model: A  plain LSTM 152,021; B  Bayesian (MC-dropout) 93,441; C  Little penalty 149,850; D  Bayesian + Little penalty 76,136. The lowest ratio (D) comes from the highest error in the calm stretch: 259.7, against 120.4 for A. Under shock the lowest error is A's: 18,298,804, against 19,771,478 for D." src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal recording: the README tests and the repository tests run and pass, with the interpreter of the project environment" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## At a glance

| | |
|---|---|
| Question | Does a Bayesian LSTM regularised by Little's Law keep a queue more resilient under shock than the plain LSTM? |
| Phase 1 (code) | Binance public REST, BTC/USDT, one-minute OHLCV for 90 days and, only with `--with_trades`, up to 14 days of trades (`--max_trades`, default: 200,000), collected on demand into `runs/<RUN_ID>/` |
| Phase 2 (frozen result) | simulator of 6,000 steps, four models (A to D), 12 epochs, window of 48 steps, 30 dropout samples at inference, Little penalty weight 0.5, seed 42 |
| Market data in the repository | none |
| Tests | 13 (`pytest -q tests`), plus the README tests in `tests_readme/` |
| Environment | Python 3.12 (tested) for the full set, `requirements.lock.txt` (torch 2.16.0, NumPy 2.1.3) |

## Quick start

```bash
git clone https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm.git
cd cyberfinancial-resilience-lrblstm
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt
.venv/bin/python scripts/train_lr_blstm.py          # the ablation, about 3 to 4 minutes on a laptop CPU
```

Expected output (the run identifier is the UTC time of the run):

```text
[OK] Ablation run: runs/<RUN_ID>
[OK] Winner by Resilience Index: C
[OK] Thesis confirmed: False
```

Compare with the frozen result, and run the tests:

```bash
RUN_ID="paste-the-run-id"   # the identifier printed by the trainer
diff "runs/$RUN_ID/results.json" results/ablation-seed42.json   # lists the squared-error numbers that move (see below)
.venv/bin/python -m pytest -q tests                     # 13 tests
.venv/bin/python -I -m unittest discover -s tests_readme   # the README numbers
```

The frozen file was produced with Python 3.12, torch 2.12.0 and NumPy 2.1.3 on CPU (macOS, arm64), the environment of the lock at commit `ce198b1`; two runs gave the same bytes.
`requirements.lock.txt` now pins torch 2.16.0 (commit `96282cb`), and with it the run does not reproduce the frozen file byte for byte: the Resilience Index, the calibration errors
and the winners are the same, and only the squared errors and their ratios change, from the sixth significant figure (checked on macOS, arm64). So the `diff` above lists those lines instead of
printing nothing; on other platforms, expect that kind of difference as well. The Phase 1 collection needs the live exchange API and is not part of the quick start; see [`docs/en/reproducibility.md`](docs/en/reproducibility.md).

## Results

Frozen run (seed 42, 6,000 steps, the shocks sit in the last third of the series). Squared-error ratio = mean squared error on the shocked tail divided by
the same error on a calm stretch that lies inside the training windows (it is not held out). Both are measured against the observed lead time, which
includes noise added on purpose in 500 of the 1,984 scored steps of the shocked tail; ECE = expected calibration error under shock (0 is perfect); the Resilience Index is
maintained throughput divided by one plus the recovery time over a reference horizon, and the recovery time is 0 steps in all four models.

| Model | Bayesian (MC-dropout) | Little penalty | Squared-error ratio | ECE under shock | Resilience Index |
|---|---|---|---:|---:|---:|
| A | no | no | 152,021 | 0.288 | 0.6935 |
| B | yes | no | 93,441 | 0.490 | 0.6935 |
| C | no | yes | 149,850 | 0.288 | 0.6938 |
| D | yes | yes | 76,136 | 0.471 | 0.6935 |

The ratios are enormous for a reason that lives in the simulator, not in the models: in the calm regime the simulated lead time peaks at 36.18 steps,
while in the shocked tail it averages 4,136 steps and the queue is still 206,022 items long at the last step, because a burst of arrivals
leaves a backlog that the service rate cannot clear before the series ends. Each ratio also depends on
that model's training error on the calm stretch, so a lower ratio is not a better forecast. Read the table as "A, B and D tie on the index and C is 0.0004 above; D has the lowest ratio; the two Bayesian arms have the higher ECE", on this
simulator and this seed.

In absolute terms D has the highest error on the calm stretch (259.7, against 120.4 for A), and its ratio is the lowest for that reason. On the shocked tail the lowest error is A's (18,298,804, against 19,771,478 for D).

## Known limits of the experiment

Each point was checked by running the code of this repository; the scripts are not edited here.

1. **The calm stretch in the denominator is not held out.** The training windows are [0, 3,571) and the calm stretch is [2,678, 3,571) (`calm_eval` and `train_end` in `scripts/train_lr_blstm.py`): 893 windows are both trained on and scored, so each ratio divides a shock error by a training error.
2. **The normalisation sees the shocks.** Means and standard deviations of the features and of the target are computed over the whole series, shocked tail included, before the split (`build_dataset` in `scripts/models.py`); the target scale is hundreds of times that of the calm part.
3. **A and C use a different uncertainty than B and D.** The non-Bayesian arms get a fixed predictive standard deviation of half the target standard deviation over the whole series; B and D use MC-dropout. The ECE comparison compares two constructions, not only "Bayesian or not".
4. **The controller is a replay, not a feedback loop.** The throttle is computed from predictions made before the queue is re-simulated; the predictions for the shocked tail refer to steps 4,016 onward while the replay starts at step 4,000, and the replayed queue starts empty.
5. **The index does not discriminate and rewards serving.** On the same replay, a constant throttle at the floor (0.2) gives 0.6935, the index of A, B and D; never throttling gives 0.8990, above every model. It is served work over the calm reference, not queue health.
6. **The hypothesis test is looser than the hypothesis.** `thesis_confirmed` is true when D has the best index and the lowest degradation belongs to C or D (`scripts/train_lr_blstm.py`); it is false here either way.
7. **`--epochs` is recorded but not applied.** The trainer always runs its default of 12 epochs; the default value matches here.
8. **One initialisation per arm.** The training seed of an arm is the run seed plus the code of its letter, so one run cannot separate the two switches from initialisation noise.
9. **The scored target is corrupted on purpose.** The squared errors and the ECE compare predictions with the observed lead time (`obs_W`). The adversarial shock multiplies it by random noise in 500 of the 1,984 scored steps, so the target includes injected noise.

## What is and is not claimed

| Claimed | Not claimed |
|---|---|
| The numbers of [`results/ablation-seed42.json`](results/ablation-seed42.json) are the ones the pictures and the five READMEs print; tests check the results table, the pictures and the parity of the five files | That they hold for another seed, another shock schedule or real markets: one seed, one run |
| The simulator defines the lead time as `W = L / max(lambda, 1e-6)`, so with the default parameters its residual is only floating-point error; the simulator is deterministic for a fixed seed | That Little's Law holds in real crypto markets: the Phase 1 variables are proxies, not queue measurements |
| With the environment of the lock at commit `ce198b1` (torch 2.12.0) the run reproduced the frozen file byte for byte (two runs) | Byte equality with today's lock (torch 2.16.0) or on other platforms: with torch 2.16.0 the squared errors and their ratios change from the sixth significant figure, with the same winners |
| The hypothesis written in the code (D lowest degradation and highest index) is not confirmed on this run | That the LR-BLSTM idea fails: this is a small simulator with one configuration and a recovery criterion that is vacuous by construction |
| The Phase 1 collection defaults to BTC/USDT, one-minute bars, 90 days of OHLCV and, only with `--with_trades`, 14 days of trades (the numbers are the defaults of `collect_data.py`, repeated in `configs/data.yaml`) | Any market finding: no Phase 1 run is versioned here |

## Integrity

There is no repository-wide seal. What exists is the run contract: each run directory carries a `manifest.json` and, once it holds artifacts, a `checksums.sha256`, and the
frozen result is one file with a recorded digest.

Provenance here is by run, not by repository: the manifest records parameters and environment, and the checksums cover the files. In Phase 1, run `data_summary.py` after the
exploratory analysis and before checking: the analysis writes to its log after hashing it.

```bash
shasum -a 256 results/ablation-seed42.json    # e1da23bcec6cd9c45dec8675a42fa3edf1cac310c4891bac302bf8f30ee9f736
(cd "runs/$RUN_ID" && shasum -a 256 -c checksums.sha256)
```

The DOI archives the release `v0.1.1` (31 files: the Phase 1 pipeline, with no simulator, models or tests). The simulator, the models, the controller and the
ablation were added to `main` after that release, so the DOI does not cover them; to cite them, cite the repository at the commit you ran.

## Layout

```text
configs/       reference configuration of the run and the data (the scripts carry the same defaults)
schema/        formal description of the dataset and the manifest
scripts/       Phase 1: collect_data, eda_generate_figures, data_summary, make_run; Phase 2: simulate, models, controller, metrics, train_lr_blstm
results/       the frozen result of the ablation (seed 42)
tests/         13 tests: determinism, the mathematics, the run contract, the figures
tests_readme/  the README art and the five READMEs locked to the frozen result
assets/        README art drawn by code (brand/) and the terminal recording (demo/)
docs/          en, pt-BR, es (reproducibility, data rationale, threat model, model card); adr/; community/
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report
vulnerabilities privately) · translated guides in [`docs/community/`](docs/community/) · code under
[Apache-2.0](LICENSES/Apache-2.0.txt); text and figures under [CC BY 4.0](LICENSES/CC-BY-4.0.txt); see [`NOTICE`](NOTICE) for the laboratory mark and the
market-data terms.

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Page of this repository](https://ulissesflores.com/en/repositorios/cyberfinancial-resilience-lrblstm)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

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

The DOI above is the Zenodo record of version 0.1.1 (Phase 1 only, see Integrity); the Phase 2 code on `main` has no DOI of its own. Machine-readable metadata:
[`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

## Anchor references

- Little, J. D. C. (1961). A proof for the queuing formula: L = λW. *Operations Research, 9*(3), 383-387. <https://doi.org/10.1287/opre.9.3.383>
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735-1780. <https://doi.org/10.1162/neco.1997.9.8.1735>
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. *Proceedings of the 33rd International Conference on Machine Learning, PMLR 48*, 1050-1059. <https://proceedings.mlr.press/v48/gal16.html>
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning, PMLR 70*, 1321-1330. <https://proceedings.mlr.press/v70/guo17a.html>
- Merton, R. C. (1976). Option pricing when underlying stock returns are discontinuous. *Journal of Financial Economics, 3*(1-2), 125-144. <https://doi.org/10.1016/0304-405X(76)90022-2>
