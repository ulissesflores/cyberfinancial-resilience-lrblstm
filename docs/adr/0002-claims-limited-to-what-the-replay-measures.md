<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 2. Claims limited to what the replay measures

- Status: accepted
- Date: 2026-12-23

## Context

A second reading of the five READMEs against the code found statements that the code does not support: the index was called
closed-loop, although the predictions are fixed before the queue is replayed; the ratios were read as a distance from the
training range, although each one also depends on the training error of its model; the zero residual of Little's Law was
presented as a property of the calm regime, although the simulator
defines the lead time as `L / max(lambda, 1e-6)` at every step. The
text did not say that the squared errors are measured against the observed lead time, which carries noise added on purpose in
500 of the 1,984 scored steps. The contributor setup and the badge said Python 3.11, while the lock was
generated with 3.12, and the quick start compared a run through a path with angle brackets, which a shell interprets as redirections.

## Decision

1. The opening gives three numbers (0.6935, 0.6938 and 0.8990). The ratios and the calibration errors stay in Results.
2. The index is described as computed on a replay. A ninth limit states the noise in the scored target, and a test recounts it.
3. A test checks the three reported metrics of each model in the results table, in five languages.
4. The run test requires every artifact of a run to be listed in `checksums.sha256`; an empty list used to pass.
5. Card labels take at most three lines and the banner sentence at most two; longer text raises
   an error instead of being cut.
6. The scripts of the experiment and the frozen result are not edited.

## Consequences

- No published number changes.
- `REGENERAR.md`, which described an older environment (Python 3.11, torch 2.12), is removed; `CONTRIBUTING.md` has the steps.
