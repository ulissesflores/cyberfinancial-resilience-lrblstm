<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="cyberfinancial-resilience-lrblstm: En datos simulados, la LR-BLSTM completa (D) empata con la LSTM simple en el Índice de Resiliencia; la hipótesis no se confirma." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**Una ley de colas (la Ley de Little), una LSTM bayesiana y un controlador, probados en un simulador: la LR-BLSTM completa no sale por delante, y el repositorio no guarda ningún resultado de datos de mercado.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18275035-0f766e)](https://doi.org/10.5281/zenodo.18275035)
![código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-0f766e)
![texto y figuras: CC BY 4.0](https://img.shields.io/badge/texto-CC--BY--4.0-0f766e)
![Python 3.12](https://img.shields.io/badge/python-3.12-0f766e)
![pruebas: 13](https://img.shields.io/badge/tests-13_passing-0f766e)
![datos de la ablación: simulados](https://img.shields.io/badge/datos%20de%20la%20ablaci%C3%B3n-simulados-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18558/badge)](https://www.bestpractices.dev/projects/18558)

</div>

> [!IMPORTANT]
> **Hallazgo.** En el simulador de este repositorio, con una semilla, la LR-BLSTM completa (D) obtiene el mismo Índice de
> Resiliencia que la LSTM simple (A): **0,6935**. La variante con solo la penalización de Little (C) obtiene 0,6938. La
> hipótesis escrita en el código, que D tiene la menor degradación y el mayor índice, **no se confirma**. El índice cuenta el
> trabajo atendido, no la resiliencia: una cola que nunca se estrangula obtiene **0,8990**, por encima de los cuatro modelos.

> [!WARNING]
> **Datos simulados, una semilla, una ejecución.** La ablación corre en un simulador, no en datos de bolsa. La
> Fase 1 (API pública REST de Binance, BTC/USDT) es aparte: sus salidas no se versionan (`runs/` se ignora), así que el
> repositorio no guarda ningún resultado de datos de mercado. Las diferencias en la cuarta cifra decimal del índice no se distinguen del
> ruido con una sola semilla, y nada de lo que hay aquí dice algo sobre mercados reales.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="0,0004 de diferencia en el Índice de Resiliencia entre C y los otros tres, que empatan; 76.136x razón de error cuadrático de D, choque/calma: la menor, por el mayor error en calma; 4/4 modelos con 0 pasos de recuperación: el criterio se cumple por construcción; 0,471 de error de calibración (ECE) de D bajo choque; LSTM simple (A): 0,288" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

La página de investigación citada en [`CITATION.cff`](CITATION.cff) está en portugués (las páginas de los otros idiomas llevan el título traducido sobre el texto en
portugués): <https://ulissesflores.com/research/2025-little-law-resilience>. Trata la Ley de Little para la previsibilidad de entrega en
operaciones de ciencia de datos; no informa de esta ablación ni de la recopilación de datos de mercado.

Este repositorio es software de investigación en tres partes: un pipeline de la **Fase 1** que recopila datos públicos de mercado (OHLCV y operaciones) y dibuja figuras
exploratorias en carpetas de ejecución con sumas de verificación; un simulador de la **Fase 2**, cuatro variantes de modelo LSTM (A a D), un controlador de
estrangulamiento y las métricas que las comparan, ejecutados con un solo comando; y el resultado congelado de esa ejecución, que las imágenes y los cinco README
imprimen. No hay ningún análisis de propagación de estrés implementado.

## Qué aporta

1. **Una ablación refutable, con su respuesta registrada.** Cuatro modelos que difieren en dos interruptores (inferencia "bayesiana" por MC-dropout y una
   penalización de la Ley de Little en la pérdida) se entrenan en el régimen calmo y se evalúan en un tramo final con choques, y se puntúan por razón de error cuadrático, error de calibración y un
   Índice de Resiliencia calculado en una repetición de la cola. La ejecución está congelada en [`results/ablation-seed42.json`](results/ablation-seed42.json) y
   `train_lr_blstm.py` imprime `Thesis confirmed: False`.
2. **Métricas que se pueden auditar, y dos que no discriminan.** El criterio de tiempo de recuperación se cumple en cada paso por construcción (el
   tiempo de permanencia se define como L / lambda), así que el índice se reduce al caudal mantenido. Decirlo forma parte del resultado.
3. **Un contrato de ejecución.** Cada carpeta de ejecución tiene un `manifest.json`; la recopilación, el análisis exploratorio y la ablación escriben `checksums.sha256` (SHA-256) a su lado. Las pruebas comprueban el determinismo del simulador y las
   sumas de verificación de una ejecución de la ablación.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Error cuadrático bajo choque sobre el régimen calmo, por modelo: A  LSTM simple 152.021; B  Bayesiana (MC-dropout) 93.441; C  Penalización de Little 149.850; D  Bayesiana + penalización de Little 76.136. La razón más baja (D) viene del mayor error en calma: 259,7, frente a 120,4 de A. Bajo choque, el menor error es el de A: 18.298.804, frente a 19.771.478 de D." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Grabación de terminal: las pruebas del README y las pruebas del repositorio se ejecutan y pasan, con el intérprete del entorno del proyecto" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## De un vistazo

| | |
|---|---|
| Pregunta | ¿Una LSTM bayesiana regularizada por la Ley de Little mantiene una cola más resiliente bajo choque que la LSTM simple? |
| Fase 1 (código) | API pública REST de Binance, BTC/USDT, barras OHLCV de un minuto durante 90 días y, solo con `--with_trades`, hasta 14 días de operaciones (`--max_trades`, por defecto: 200.000), recopiladas bajo demanda en `runs/<RUN_ID>/` |
| Fase 2 (resultado congelado) | simulador de 6.000 pasos, cuatro modelos (A a D), 12 épocas, ventana de 48 pasos, 30 muestras de dropout en la inferencia, peso de la penalización de Little 0,5, semilla 42 |
| Datos de mercado en el repositorio | ninguno |
| Pruebas | 13 (`pytest -q tests`), más las pruebas del README en `tests_readme/` |
| Entorno | Python 3.12 (probado) para el conjunto completo, `requirements.lock.txt` (torch 2.16.0, NumPy 2.1.3) |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm.git
cd cyberfinancial-resilience-lrblstm
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt
.venv/bin/python scripts/train_lr_blstm.py          # la ablación, de 3 a 4 minutos en la CPU de un portátil
```

Salida esperada (el identificador de la ejecución es su hora UTC):

```text
[OK] Ablation run: runs/<RUN_ID>
[OK] Winner by Resilience Index: C
[OK] Thesis confirmed: False
```

Compare con el resultado congelado y ejecute las pruebas:

```bash
RUN_ID="paste-the-run-id"   # el identificador que imprimió el entrenamiento
diff "runs/$RUN_ID/results.json" results/ablation-seed42.json   # lista los errores cuadráticos que cambian (véase abajo)
.venv/bin/python -m pytest -q tests                     # 13 pruebas
.venv/bin/python -I -m unittest discover -s tests_readme   # los números del README
```

El archivo congelado se produjo con Python 3.12, torch 2.12.0 y NumPy 2.1.3 en CPU (macOS, arm64), el entorno del lock del commit `ce198b1`; dos ejecuciones dieron los mismos bytes.
`requirements.lock.txt` ahora fija torch 2.16.0 (commit `96282cb`) y, con él, la ejecución no reproduce el archivo congelado byte a byte: el Índice de Resiliencia, los errores de calibración
y los ganadores son los mismos, y solo cambian los errores cuadráticos y sus razones, a partir de la sexta cifra significativa (comprobado en macOS, arm64). Por eso el `diff` de arriba lista esas líneas en lugar de
no imprimir nada; en otras plataformas, espere también ese tipo de diferencia. La recopilación de la Fase 1 necesita la API en vivo de la bolsa y no forma parte del inicio rápido; vea [`docs/es/reproducibility.md`](docs/es/reproducibility.md).

## Resultados

Ejecución congelada (semilla 42, 6.000 pasos, los choques están en el último tercio de la serie). Razón de error cuadrático = error cuadrático medio en el tramo final con choques dividido por
el mismo error en un tramo calmo que está dentro de las ventanas de entrenamiento (no está reservado). Ambos se miden contra el tiempo de permanencia
observado, que incluye ruido añadido a propósito en 500 de los 1.984 pasos evaluados del tramo final con choques; ECE = error de calibración esperado bajo choque (0 es perfecto); el Índice de Resiliencia es el
caudal mantenido dividido por uno más el tiempo de recuperación sobre un horizonte de referencia, y el tiempo de recuperación es de 0 pasos en los cuatro modelos.

| Modelo | Bayesiano (MC-dropout) | Penalización de Little | Razón de error cuadrático | ECE bajo choque | Índice de Resiliencia |
|---|---|---|---:|---:|---:|
| A | no | no | 152.021 | 0,288 | 0,6935 |
| B | sí | no | 93.441 | 0,490 | 0,6935 |
| C | no | sí | 149.850 | 0,288 | 0,6938 |
| D | sí | sí | 76.136 | 0,471 | 0,6935 |

Las razones son enormes por un motivo que está en el simulador, no en los modelos: en el régimen calmo el tiempo de permanencia simulado tiene un pico de 36,18 pasos,
mientras que en el tramo final con choques promedia 4.136 pasos y la cola de espera aún tiene 206.022 elementos en el último paso, porque una ráfaga de llegadas
deja un atraso que la tasa de servicio no consigue vaciar antes de que acabe la serie. Cada razón depende también del
error de entrenamiento de ese modelo en el tramo calmo, así que una razón menor no es un pronóstico mejor. Lea la tabla como "A, B y D empatan en el índice y C queda 0,0004 por encima; D tiene la menor razón; los dos brazos bayesianos tienen el ECE más alto", en este
simulador y con esta semilla.

En valores absolutos, D tiene el mayor error en el tramo calmo (259,7, frente a 120,4 de A), y por eso su razón es la más baja. En el tramo final con choques, el menor error es el de A (18.298.804, frente a 19.771.478 de D).

## Límites conocidos del experimento

Cada punto se comprobó ejecutando el código de este repositorio; los scripts no se editan aquí.

1. **El tramo calmo del denominador no está reservado.** Las ventanas de entrenamiento son [0, 3.571) y el tramo calmo es [2.678, 3.571) (`calm_eval` y `train_end` en `scripts/train_lr_blstm.py`): 893 ventanas se usan para entrenar y para evaluar, así que cada razón divide un error de choque por un error de entrenamiento.
2. **La normalización ve los choques.** Las medias y desviaciones típicas de las variables y del objetivo se calculan sobre toda la serie, tramo final con choques incluido, antes de la división (`build_dataset` en `scripts/models.py`); la escala del objetivo es cientos de veces la de la parte calma.
3. **A y C usan una incertidumbre distinta de la de B y D.** Los brazos no bayesianos reciben una desviación típica predictiva fija, la mitad de la del objetivo sobre toda la serie; B y D usan MC-dropout. La comparación de ECE compara dos construcciones, no solo "bayesiano o no".
4. **El controlador es una repetición, no un lazo de realimentación.** El estrangulamiento se calcula con predicciones hechas antes de resimular la cola; las predicciones del tramo final con choques se refieren a los pasos 4.016 en adelante, mientras que la repetición empieza en el paso 4.000, y la cola repetida empieza vacía.
5. **El índice no discrimina y premia atender.** En la misma repetición, un factor de estrangulamiento constante en el piso (0,2) da 0,6935, el índice de A, B y D; no estrangular nunca da 0,8990, por encima de todos los modelos. Es trabajo atendido sobre la referencia calma, no salud de la cola.
6. **La prueba de la hipótesis es más laxa que la hipótesis.** `thesis_confirmed` es verdadero cuando D tiene el mejor índice y la menor degradación es de C o D (`scripts/train_lr_blstm.py`); aquí es falso de cualquier modo.
7. **`--epochs` se registra, pero no se aplica.** El entrenamiento siempre usa su valor por defecto de 12 épocas; aquí el valor por defecto coincide.
8. **Una inicialización por brazo.** La semilla de entrenamiento de un brazo es la semilla de la ejecución más el código de su letra, así que una ejecución no separa los dos interruptores del ruido de inicialización.
9. **El objetivo evaluado se corrompe a propósito.** Los errores cuadráticos y el ECE comparan las predicciones con el tiempo de permanencia observado (`obs_W`). El choque adversarial lo multiplica por ruido aleatorio en 500 de los 1.984 pasos evaluados, así que el objetivo incluye ruido inyectado.

## Qué se afirma y qué no

| Afirmado | No afirmado |
|---|---|
| Los números de [`results/ablation-seed42.json`](results/ablation-seed42.json) son los que imprimen las imágenes y los cinco README; las pruebas comprueban la tabla de resultados, las imágenes y la paridad de los cinco archivos | Que valgan para otra semilla, otro calendario de choques o mercados reales: una semilla, una ejecución |
| El simulador define el tiempo de permanencia como `W = L / max(lambda, 1e-6)`, así que, con los parámetros por defecto, su residuo es solo error de coma flotante; el simulador es determinista para una semilla fija | Que la Ley de Little valga en mercados cripto reales: las variables de la Fase 1 son proxies, no medidas de cola |
| Con el entorno del lock del commit `ce198b1` (torch 2.12.0), la ejecución reprodujo el archivo congelado byte a byte (dos ejecuciones) | Igualdad byte a byte con el lock de hoy (torch 2.16.0) o en otras plataformas: con torch 2.16.0 los errores cuadráticos y sus razones cambian a partir de la sexta cifra significativa, con los mismos ganadores |
| La hipótesis escrita en el código (D con la menor degradación y el mayor índice) no se confirma en esta ejecución | Que la idea de la LR-BLSTM falle: es un simulador pequeño, con una configuración y un criterio de recuperación vacío por construcción |
| La recopilación de la Fase 1 usa por defecto BTC/USDT, barras de un minuto, 90 días de OHLCV y, solo con `--with_trades`, 14 días de operaciones (los números son los valores por defecto de `collect_data.py`, repetidos en `configs/data.yaml`) | Cualquier hallazgo de mercado: aquí no hay ninguna ejecución de la Fase 1 versionada |

## Integridad

No hay un sello para todo el repositorio. Lo que existe es el contrato de ejecución: cada carpeta de ejecución lleva un `manifest.json` y, cuando tiene artefactos, un `checksums.sha256`, y el
resultado congelado es un archivo con hash registrado.

La procedencia aquí es por ejecución, no por repositorio: el manifiesto registra parámetros y entorno, y las sumas de verificación cubren los archivos. En la Fase 1, ejecute
`data_summary.py` después del análisis exploratorio y antes de comprobar: el análisis escribe en su registro después de calcular el hash.

```bash
shasum -a 256 results/ablation-seed42.json    # e1da23bcec6cd9c45dec8675a42fa3edf1cac310c4891bac302bf8f30ee9f736
(cd "runs/$RUN_ID" && shasum -a 256 -c checksums.sha256)
```

El DOI archiva la versión `v0.1.1` (31 archivos: el pipeline de la Fase 1, sin simulador, modelos ni pruebas). El simulador, los modelos, el controlador y la
ablación entraron en `main` después de esa versión, así que el DOI no los cubre; para citarlos, cite el repositorio en el commit que ejecutó.

## Estructura

```text
configs/       configuración de referencia de la ejecución y los datos (los scripts traen los mismos valores por defecto)
schema/        descripción formal del conjunto de datos y del manifiesto
scripts/       Fase 1: collect_data, eda_generate_figures, data_summary, make_run; Fase 2: simulate, models, controller, metrics, train_lr_blstm
results/       el resultado congelado de la ablación (semilla 42)
tests/         13 pruebas: determinismo, las matemáticas, el contrato de ejecución, las figuras
tests_readme/  el arte del README y los cinco README fijados al resultado congelado
assets/        arte del README dibujado por código (brand/) y la grabación de terminal (demo/)
docs/          en, pt-BR, es (reproducibilidad, justificación de los datos, modelo de amenazas, ficha del modelo); adr/; community/
```

## Contribuir, seguridad, licencia

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (informe
las vulnerabilidades en privado) · guías traducidas en [`docs/community/`](docs/community/) · código bajo
[Apache-2.0](LICENSES/Apache-2.0.txt); texto y figuras bajo [CC BY 4.0](LICENSES/CC-BY-4.0.txt); vea el [`NOTICE`](NOTICE) para la marca del laboratorio y los
términos de los datos de mercado.

## Autoría

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/cyberfinancial-resilience-lrblstm)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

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

El DOI de arriba es el registro de Zenodo de la versión 0.1.1 (solo la Fase 1, vea Integridad); el código de la Fase 2 en `main` no tiene DOI propio. Metadatos legibles por máquina:
[`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).

## Referencias ancla

- Little, J. D. C. (1961). A proof for the queuing formula: L = λW. *Operations Research, 9*(3), 383-387. <https://doi.org/10.1287/opre.9.3.383>
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735-1780. <https://doi.org/10.1162/neco.1997.9.8.1735>
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. *Proceedings of the 33rd International Conference on Machine Learning, PMLR 48*, 1050-1059. <https://proceedings.mlr.press/v48/gal16.html>
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning, PMLR 70*, 1321-1330. <https://proceedings.mlr.press/v70/guo17a.html>
- Merton, R. C. (1976). Option pricing when underlying stock returns are discontinuous. *Journal of Financial Economics, 3*(1-2), 125-144. <https://doi.org/10.1016/0304-405X(76)90022-2>
