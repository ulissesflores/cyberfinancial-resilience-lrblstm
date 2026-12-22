<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 1. README art and five-language README drawn from the data; numbers locked by tests

- Status: accepted
- Date: 2026-12-22

## Context

The README said that Phase 2 (the Bayesian LSTM) was "planned", while the ablation (simulator, four LSTM variants, controller,
metrics, `train_lr_blstm.py`) and its tests have been on `main` since 2026-09-30. It did not say that this ablation runs on
simulated data, it carried no result, no art, one language and no recording, and the repository kept no file from which a
number could be read: runs are written to `runs/`, which is ignored. The model card still says "No model training yet".

The ablation does not confirm the hypothesis written in its own code (the full LR-BLSTM, model D, has the lowest degradation and
the highest Resilience Index): on seed 42 the arms do not separate on the index, and the recovery criterion is satisfied at every
step by construction, so the index equals maintained throughput. An adversarial read of the code (a second model family, with
the main points re-run) also found defects in the experimental design, listed in decision 7. A README that states this has to be built on a number that a
test can lock.

## Decision

1. One run of `scripts/train_lr_blstm.py` with the default arguments is frozen as `results/ablation-seed42.json` (the
   `results.json` of the run, unchanged). It was produced in the environment of the lock at commit `ce198b1` (Python 3.12, torch 2.12.0,
   NumPy 2.1.3, CPU, macOS arm64); a second run gave the same bytes. `requirements.lock.txt` now pins torch 2.16.0 (commit
   `96282cb`): with it the index, the calibration errors and the winners are the same, and the squared errors and their ratios
   differ from the sixth significant figure, so a run on today's lock does not reproduce the file byte for byte. The README says so,
   and a test compares the torch version each README cites with the lock. Its SHA-256 is printed in the five READMEs.
2. The banner, the four finding cards and the bar chart are drawn by `assets/brand/make_brand.py`, which reads that file and
   `configs/data.yaml`, in five languages and two themes, and writes `assets/brand/facts.json`. Every card states its unit; nothing
   exploratory is a headline.
3. The README is in English (`README.md`) with Portuguese (Brazil), Spanish, Italian and Hebrew editions. The first screen says
   that the data are simulated, that there is one seed and one run, and that the repository holds no market-data result.
4. The numbers of the five files are locked by `tests_readme/test_brand_numbers.py`: `facts.json`, every picture byte for byte,
   each number formatted for its language, the alt text of each picture, the simulator numbers quoted in the text (re-computed
   with NumPy), and the structural parity of the five files. The training itself is not re-run by the test: the result is a frozen
   file, and re-running it is the documented command in the quick start.
5. The test lives in `tests_readme/` and CI gets one step that runs it. The folder needs only the standard library (NumPy for one
   check, skipped without it), so it does not depend on torch.
6. The research page named in `CITATION.cff` is linked as related reading, with the statement that it does not report this
   ablation; the DOI is described as covering `v0.1.1` (31 files, Phase 1 only), not the code added later.
7. The README lists the limits of the experiment found by reading and running the code (the calm stretch of the denominator lies
   inside the training windows, the normalisation sees the shocked tail, the uncertainty of A and C is a fixed constant, the
   throttle is a replay with a 16-step offset, a constant throttle at the floor gets the index of A, B and D while never
   throttling gets a higher one, the hypothesis test is looser than the hypothesis, `--epochs` is not applied). The numbers among
   them (the overlap of the splits and the two constant-throttle indices) are recomputed by `tests_readme/`. The scripts are not
   edited: correcting the experiment is a separate decision for the author.

## Alternatives considered

- Re-training inside the test: rejected, it takes minutes, and bitwise equality was measured on one platform and one torch
  version only.
- Typing the numbers into the README: rejected, nothing would stop the text and the file from drifting.
- Reporting the hypothesis as confirmed because model D has the lowest squared-error ratio: rejected; the index, the
  calibration and the recovery criterion do not support it.

## Consequences

- A new frozen result, or a change to `configs/data.yaml`, fails `tests_readme/` until the art and the five READMEs are
  regenerated.
- A translation edit that changes a number or a link target fails the parity test; the English file is the reference.
- `CITATION.cff`, `codemeta.json`, `.zenodo.json`, `CHANGELOG.md` and `docs/*/model_card.md` were not touched: the model card
  still describes Phase 1 only, and the code docstrings of `scripts/figures_ablation.py` still state the hypothesis that this run
  does not confirm.
