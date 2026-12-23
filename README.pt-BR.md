<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="cyberfinancial-resilience-lrblstm: Em dados simulados, a LR-BLSTM completa (D) empata com a LSTM simples no Índice de Resiliência; a hipótese não se confirma." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**Uma lei de filas (a Lei de Little), uma LSTM bayesiana e um controlador, testados em um simulador: a LR-BLSTM completa não sai na frente, e o repositório não guarda nenhum resultado de dados de mercado.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.18275035-0f766e)](https://doi.org/10.5281/zenodo.18275035)
![código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-0f766e)
![texto e figuras: CC BY 4.0](https://img.shields.io/badge/texto-CC--BY--4.0-0f766e)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-0f766e)
![testes: 13](https://img.shields.io/badge/tests-13_passing-0f766e)
![dados da ablação: simulados](https://img.shields.io/badge/dados%20da%20abla%C3%A7%C3%A3o-simulados-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18558/badge)](https://www.bestpractices.dev/projects/18558)

</div>

> [!IMPORTANT]
> **Achado.** No simulador deste repositório, com uma semente, a LR-BLSTM completa (D) tem o mesmo Índice de Resiliência da
> LSTM simples (A): **0,6935**. A variante só com a penalidade de Little (C) marca 0,6938. A hipótese escrita no código, de
> que D tem a menor degradação e o maior índice, **não se confirma**. O índice conta o trabalho atendido, não a resiliência:
> uma fila que nunca é estrangulada marca **0,8990**, acima dos quatro modelos.

> [!WARNING]
> **Dados simulados, uma semente, uma execução.** A ablação roda em um simulador, não em dados de bolsa. A
> Fase 1 (API pública REST da Binance, BTC/USDT) é separada: as saídas dela não são versionadas (`runs/` é ignorado), então o
> repositório não guarda nenhum resultado de dados de mercado. Diferenças na quarta casa decimal do índice não se distinguem de
> ruído com uma só semente, e nada aqui diz algo sobre mercados reais.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="0,0004 de diferença no Índice de Resiliência entre C e os outros três, que empatam; 76.136x de erro quadrático sob choque sobre o calmo em D; LSTM simples (A): 152.021x; 4/4 modelos com 0 passo de recuperação: o critério sempre vale por construção; 0,471 de erro de calibração (ECE) de D sob choque; LSTM simples (A): 0,288" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

A página de pesquisa citada em [`CITATION.cff`](CITATION.cff) está em português (as páginas dos outros idiomas trazem o título traduzido sobre o texto em
português): <https://ulissesflores.com/research/2025-little-law-resilience>. Ela trata da Lei de Little para a previsibilidade de entrega em
operações de ciência de dados; não relata esta ablação nem a coleta de dados de mercado.

Este repositório é software de pesquisa em três partes: um pipeline da **Fase 1** que coleta dados públicos de mercado (OHLCV e negociações) e desenha figuras
exploratórias em pastas de execução com somas de verificação; um simulador da **Fase 2**, quatro variantes de modelo LSTM (A a D), um controlador de
estrangulamento e as métricas que as comparam, executados com um único comando; e o resultado congelado dessa execução, que as imagens e os cinco READMEs
imprimem. Nenhuma análise de propagação de estresse está implementada.

## O que isto contribui

1. **Uma ablação refutável, com a resposta registrada.** Quatro modelos que diferem por duas chaves (inferência "bayesiana" por MC-dropout e uma
   penalidade da Lei de Little na perda) são treinados no regime calmo e avaliados em uma cauda com choques, e pontuados por razão de erro quadrático, erro de calibração e um
   Índice de Resiliência calculado em um replay da fila. A execução está congelada em [`results/ablation-seed42.json`](results/ablation-seed42.json) e o
   `train_lr_blstm.py` imprime `Thesis confirmed: False`.
2. **Métricas que se podem auditar, e duas que não discriminam.** O critério de tempo de recuperação é satisfeito em todo passo por construção (o
   tempo de permanência é definido como L / lambda), então o índice se reduz à vazão mantida. Dizer isso faz parte do resultado.
3. **Um contrato de execução.** Toda pasta de execução tem um `manifest.json`; a coleta, a análise exploratória e a ablação gravam `checksums.sha256` (SHA-256) ao lado dele. Os testes conferem o determinismo do simulador e as
   somas de verificação de uma execução da ablação.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Erro quadrático sob choque sobre o regime calmo, por modelo (menor é melhor): A  LSTM simples 152.021; B  Bayesiana (MC-dropout) 93.441; C  Penalidade de Little 149.850; D  Bayesiana + penalidade de Little 76.136" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## Veja funcionando

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Gravação de terminal: os testes do README e os testes do repositório rodam e passam, com o interpretador do ambiente do projeto" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Em resumo

| | |
|---|---|
| Pergunta | Uma LSTM bayesiana regularizada pela Lei de Little mantém uma fila mais resiliente sob choque do que a LSTM simples? |
| Fase 1 (código) | API pública REST da Binance, BTC/USDT, barras de 1 minuto de OHLCV por 90 dias e, só com `--with_trades`, negociações por 14 dias (para depois do lote que passa de 200.000), coletadas sob demanda em `runs/<RUN_ID>/` |
| Fase 2 (resultado congelado) | simulador de 6.000 passos, quatro modelos (A a D), 12 épocas, janela de 48 passos, 30 amostras de dropout na inferência, peso da penalidade de Little 0,5, semente 42 |
| Dados de mercado no repositório | nenhum |
| Testes | 13 (`pytest -q tests`), mais os testes do README em `tests_readme/` |
| Ambiente | Python 3.12 ou mais novo para o conjunto completo, `requirements.lock.txt` (torch 2.16.0, NumPy 2.1.3) |

## Início rápido

```bash
git clone https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm.git
cd cyberfinancial-resilience-lrblstm
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements.lock.txt
.venv/bin/python scripts/train_lr_blstm.py          # a ablação, de 3 a 4 minutos em CPU de notebook
```

Saída esperada (o identificador da execução é o horário UTC dela):

```text
[OK] Ablation run: runs/<RUN_ID>
[OK] Winner by Resilience Index: C
[OK] Thesis confirmed: False
```

Compare com o resultado congelado e rode os testes:

```bash
RUN_ID="paste-the-run-id"   # o identificador que o treino imprimiu
diff "runs/$RUN_ID/results.json" results/ablation-seed42.json   # lista os erros quadráticos que mudam (veja abaixo)
.venv/bin/python -m pytest -q tests                     # 13 testes
.venv/bin/python -I -m unittest discover -s tests_readme   # os números do README
```

O arquivo congelado foi produzido com Python 3.12, torch 2.12.0 e NumPy 2.1.3 em CPU (macOS, arm64), o ambiente do lock do commit `ce198b1`; duas execuções deram os mesmos bytes.
O `requirements.lock.txt` agora fixa o torch 2.16.0 (commit `96282cb`) e, com ele, a execução não reproduz o arquivo congelado byte a byte: o Índice de Resiliência, os erros de calibração
e os vencedores são os mesmos, e só mudam os erros quadráticos e suas razões, a partir do sexto algarismo significativo (conferido em macOS, arm64). Por isso o `diff` acima lista essas linhas em vez de
não imprimir nada; em outras plataformas, espere esse tipo de diferença também. A coleta da Fase 1 precisa da API ao vivo da bolsa e não faz parte do início rápido; veja [`docs/pt-BR/reproducibility.md`](docs/pt-BR/reproducibility.md).

## Resultados

Execução congelada (semente 42, 6.000 passos, os choques ficam no último terço da série). Razão de erro quadrático = erro quadrático médio na cauda com choques dividido pelo
mesmo erro em um trecho calmo que está dentro das janelas de treino (não é reservado). Os dois são medidos contra o tempo de permanência observado,
que inclui ruído acrescentado de propósito em 500 dos 1.984 passos avaliados da cauda com choques; ECE = erro de calibração esperado sob choque (0 é perfeito); o Índice de Resiliência é a
vazão mantida dividida por um mais o tempo de recuperação sobre um horizonte de referência, e o tempo de recuperação é de 0 passo nos quatro modelos.

| Modelo | Bayesiano (MC-dropout) | Penalidade de Little | Razão de erro quadrático | ECE sob choque | Índice de Resiliência |
|---|---|---|---:|---:|---:|
| A | não | não | 152.021 | 0,288 | 0,6935 |
| B | sim | não | 93.441 | 0,490 | 0,6935 |
| C | não | sim | 149.850 | 0,288 | 0,6938 |
| D | sim | sim | 76.136 | 0,471 | 0,6935 |

As razões são enormes por um motivo que está no simulador, não nos modelos: no regime calmo o tempo de permanência simulado tem pico de 36,18 passos,
enquanto na cauda com choques ele tem média de 4.136 passos e a fila ainda tem 206.022 itens no último passo, porque uma rajada de chegadas
deixa um acúmulo que a taxa de atendimento não consegue esvaziar antes de a série acabar. Cada razão depende também do
erro de treino daquele modelo no trecho calmo, então razão menor não é previsão melhor. Leia a tabela como "A, B e D empatam no índice e C fica 0,0004 acima; D tem a menor razão; os dois braços bayesianos têm ECE maior", neste
simulador e com esta semente.

Em valores absolutos, o erro quadrático na cauda com choques é o menor em A (18.298.804) e o de D é 19.771.478; D só vence na razão.

## Limites conhecidos do experimento

Cada ponto foi conferido executando o código deste repositório; os scripts não são editados aqui.

1. **O trecho calmo do denominador não é reservado.** As janelas de treino são [0, 3.571) e o trecho calmo é [2.678, 3.571) (`calm_eval` e `train_end` em `scripts/train_lr_blstm.py`): 893 janelas são usadas no treino e na avaliação, então cada razão divide um erro de choque por um erro de treino.
2. **A normalização enxerga os choques.** Médias e desvios-padrão das variáveis e do alvo são calculados sobre a série inteira, cauda com choques incluída, antes da divisão (`build_dataset` em `scripts/models.py`); a escala do alvo é centenas de vezes a da parte calma.
3. **A e C usam uma incerteza diferente da de B e D.** Os braços não bayesianos recebem um desvio-padrão preditivo fixo, metade do desvio-padrão do alvo sobre a série inteira; B e D usam MC-dropout. A comparação de ECE compara duas construções, não só "bayesiano ou não".
4. **O controlador é um replay, não uma malha de realimentação.** O estrangulamento é calculado com previsões feitas antes de a fila ser ressimulada; as previsões da cauda com choques referem-se aos passos 4.016 em diante, enquanto o replay começa no passo 4.000, e a fila do replay começa vazia.
5. **O índice não discrimina e premia atender.** No mesmo replay, um fator de estrangulamento constante no piso (0,2) dá 0,6935, o índice de A, B e D; nunca estrangular dá 0,8990, acima de todos os modelos. É trabalho atendido sobre a referência calma, não saúde da fila.
6. **O teste da hipótese é mais frouxo que a hipótese.** `thesis_confirmed` é verdadeiro quando D tem o melhor índice e a menor degradação é de C ou D (`scripts/train_lr_blstm.py`); aqui é falso de qualquer forma.
7. **`--epochs` é registrado, mas não é aplicado.** O treino sempre roda o padrão de 12 épocas; o valor padrão coincide aqui.
8. **Uma inicialização por braço.** A semente de treino de um braço é a semente da execução mais o código da sua letra, então uma execução não separa as duas chaves do ruído de inicialização.
9. **O alvo da avaliação é corrompido de propósito.** Os erros quadráticos e o ECE comparam as previsões com o tempo de permanência observado (`obs_W`). O choque adversarial o multiplica por ruído aleatório em 500 dos 1.984 passos avaliados, então parte de cada erro é ruído que nenhum modelo poderia prever.

## O que é e o que não é afirmado

| Afirmado | Não afirmado |
|---|---|
| Os números de [`results/ablation-seed42.json`](results/ablation-seed42.json) são os que as imagens e os cinco READMEs imprimem; testes conferem a tabela de resultados, as imagens e a paridade dos cinco arquivos | Que valham para outra semente, outro calendário de choques ou mercados reais: uma semente, uma execução |
| O simulador define o tempo de permanência como W = L / lambda em cada passo, então o resíduo dele é zero por construção; o simulador é determinístico para uma semente fixa | Que a Lei de Little valha em mercados cripto reais: as variáveis da Fase 1 são proxies, não medidas de fila |
| Com o ambiente do lock do commit `ce198b1` (torch 2.12.0), a execução reproduziu o arquivo congelado byte a byte (duas execuções) | Igualdade byte a byte com o lock de hoje (torch 2.16.0) ou em outras plataformas: com o torch 2.16.0 os erros quadráticos e suas razões mudam a partir do sexto algarismo significativo, com os mesmos vencedores |
| A hipótese escrita no código (D com a menor degradação e o maior índice) não se confirma nesta execução | Que a ideia da LR-BLSTM falhe: é um simulador pequeno, com uma configuração e um critério de recuperação vazio por construção |
| A coleta da Fase 1 usa por padrão BTC/USDT, barras de 1 minuto, 90 dias de OHLCV e, só com `--with_trades`, 14 dias de negociações (os números são os padrões de `collect_data.py`, repetidos em `configs/data.yaml`) | Qualquer achado de mercado: nenhuma execução da Fase 1 está versionada aqui, e nenhuma foi executada para este README |

## Integridade

Não há selo para o repositório inteiro. O que existe é o contrato de execução: cada pasta de execução traz um `manifest.json` e, quando tem artefatos, um `checksums.sha256`, e o
resultado congelado é um arquivo com hash registrado.

A proveniência aqui é por execução, não por repositório: os checksums abaixo são tudo o que existe. Na Fase 1, rode `data_summary.py`
depois da análise exploratória e antes de conferir: a análise escreve no próprio log depois de calcular o hash dele. Três commits da `main` não são assinados (`fd7cebd`, `ff46411`, `1e7d409`, todos anteriores à reescrita do README); não dá para assiná-los sem reescrever o histórico, então ficam como estão.

```bash
shasum -a 256 results/ablation-seed42.json    # e1da23bcec6cd9c45dec8675a42fa3edf1cac310c4891bac302bf8f30ee9f736
(cd "runs/$RUN_ID" && shasum -a 256 -c checksums.sha256)
```

O DOI arquiva a versão `v0.1.1` (31 arquivos: o pipeline da Fase 1, sem simulador, modelos nem testes). O simulador, os modelos, o controlador e a
ablação entraram na `main` depois dessa versão, então o DOI não os cobre; para citá-los, cite o repositório no commit que você executou.

## Estrutura

```text
configs/       configuração de referência da execução e dos dados (os scripts trazem os mesmos padrões)
schema/        descrição formal do conjunto de dados e do manifesto
scripts/       Fase 1: collect_data, eda_generate_figures, data_summary, make_run; Fase 2: simulate, models, controller, metrics, train_lr_blstm
results/       o resultado congelado da ablação (semente 42)
tests/         13 testes: determinismo, a matemática, o contrato de execução, as figuras
tests_readme/  a arte do README e os cinco READMEs travados ao resultado congelado
assets/        arte do README desenhada por código (brand/) e a gravação de terminal (demo/)
docs/          en, pt-BR, es (reprodutibilidade, justificativa dos dados, modelo de ameaças, ficha do modelo); adr/; community/
```

## Contribuição, segurança, licença

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (relate
vulnerabilidades em privado) · guias traduzidos em [`docs/community/`](docs/community/) · código sob
[Apache-2.0](LICENSES/Apache-2.0.txt); texto e figuras sob [CC BY 4.0](LICENSES/CC-BY-4.0.txt); veja o [`NOTICE`](NOTICE) para a marca do laboratório e os
termos dos dados de mercado.

## Autoria

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/cyberfinancial-resilience-lrblstm)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Como citar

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

O DOI acima é o registro do Zenodo da versão 0.1.1 (só a Fase 1, veja Integridade); o código da Fase 2 na `main` não tem DOI próprio. Metadados legíveis por máquina:
[`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Referências-âncora

- Little, J. D. C. (1961). A proof for the queuing formula: L = λW. *Operations Research, 9*(3), 383-387. <https://doi.org/10.1287/opre.9.3.383>
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation, 9*(8), 1735-1780. <https://doi.org/10.1162/neco.1997.9.8.1735>
- Gal, Y., & Ghahramani, Z. (2016). Dropout as a Bayesian approximation: representing model uncertainty in deep learning. *Proceedings of the 33rd International Conference on Machine Learning, PMLR 48*, 1050-1059. <https://proceedings.mlr.press/v48/gal16.html>
- Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017). On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning, PMLR 70*, 1321-1330. <https://proceedings.mlr.press/v70/guo17a.html>
- Merton, R. C. (1976). Option pricing when underlying stock returns are discontinuous. *Journal of Financial Economics, 3*(1-2), 125-144. <https://doi.org/10.1016/0304-405X(76)90022-2>
