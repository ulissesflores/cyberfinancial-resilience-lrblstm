# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the frozen numbers, and only those.

Purpose
-------
Locks four things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` produces today from ``results/ablation-seed42.json`` and
``configs/data.yaml``; (2) the frozen result agrees with the code where the code can be re-run
without training (the simulator, with NumPy); (3) each of the five README files prints the
headline numbers, formatted for its language, says in its first screen that the data are
simulated, and does not state a hypothesis the run does not confirm; (4) the five files are
structurally equal (same numbers, same link targets, same sections, tables and pictures), so a
translation cannot drift from the English text.

Inputs
------
``results/ablation-seed42.json``, ``configs/data.yaml``, ``assets/brand/``, the five README files.

Outputs
-------
Test results only; nothing is written.

How to run
----------
``python3 -I -m unittest discover -s tests_readme`` from the repository root (standard library
only; the simulator check is skipped when NumPy is not installed).

Status
------
Presentation of a result already frozen; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/cyberfinancial-resilience-lrblstm
"""

from __future__ import annotations

import hashlib
import html
import importlib.util
import json
import re
import sys
import unittest
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRAND = RAIZ / "assets" / "brand"
FROZEN = RAIZ / "results" / "ablation-seed42.json"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
THEMES = ("light", "dark")
KINDS = ("banner", "cards", "chart")
SIMULATED = {
    "en": "simulated data",
    "pt-BR": "dados simulados",
    "es": "datos simulados",
    "it": "dati simulati",
    "he": "נתונים מדומים",
}

_spec = importlib.util.spec_from_file_location("make_brand", BRAND / "make_brand.py")
mb = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mb)

NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _normaliza(tok: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    texto = html.unescape(texto).replace("\u200e", "")
    sem_link = ALVO.sub(" ", texto)
    sem_link = re.sub(r"https?://\S+", " ", sem_link)
    sem_link = re.sub(r"`[^`]*`", " ", sem_link)
    nums = Counter(_normaliza(t) for t in NUM.findall(sem_link))
    alvos = Counter(
        re.sub(r"^docs/(?:en|pt-BR|es)/", "docs/<language>/", a or b)
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
    )
    linhas = texto.split("\n")
    estrutura = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in linhas),
            "table rows": sum(ln.startswith("|") for ln in linhas),
            "pictures": texto.count("<picture>"),
            "code blocks": texto.count("```") // 2,
            "callouts": sum(ln.lstrip("> ").startswith("[!") for ln in linhas),
        }
    )
    return nums, alvos, estrutura


def _expected(lang: str) -> list[str]:
    """Every number a README prints, formatted for ``lang``, read from the frozen file."""
    f = mb.measure()
    out = [mb.fmt(f["ri_gap"], lang, 4)]
    for arm in "ABCD":
        out += [
            mb.fmt(f["ri"][arm], lang, 4),
            mb.fmt(f["deg"][arm], lang, 0),
            mb.fmt(f["ece_shock"][arm], lang, 3),
        ]
    out += [
        mb.fmt(f["n_steps"], lang, 0),
        mb.fmt(f["ohlcv_days"], lang, 0),
        mb.fmt(f["trades_days"], lang, 0),
        mb.fmt(f["max_trades"], lang, 0),
    ]
    return out


def _simulation():
    """Re-run the simulator of the repository with the frozen seed (NumPy only), or ``None``."""
    try:
        import numpy as np
    except ImportError:
        return None
    sys.path.insert(0, str(RAIZ / "scripts"))
    try:
        from simulate import SimConfig, little_residual, simulate
    finally:
        sys.path.pop(0)
    f = mb.measure()
    series = simulate(SimConfig(n_steps=f["n_steps"]), np.random.default_rng(f["seed"]))
    return series, little_residual(series)


RAIZ_NOME = "cyberfinancial-resilience-lrblstm"


class TestFatosDaArte(unittest.TestCase):
    """The pictures are generated from the frozen files, never typed."""

    def test_facts_json_e_o_que_o_gerador_mede_hoje(self) -> None:
        """``facts.json`` is what the generator measures from the frozen files today."""
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_arquivo_congelado_tem_o_resumo_registrado(self) -> None:
        """The frozen file has the SHA-256 digest the facts and the READMEs record."""
        digest = hashlib.sha256(FROZEN.read_bytes()).hexdigest()
        self.assertEqual(digest, mb.measure()["results_sha256"])
        for nome in LANGS.values():
            self.assertIn(digest, (RAIZ / nome).read_text(encoding="utf-8"), nome)

    def test_manchetes_batem_com_o_arquivo_congelado(self) -> None:
        """The headline findings are what the frozen file says."""
        res = json.loads(FROZEN.read_text(encoding="utf-8"))
        m = res["models"]
        f = mb.measure()
        self.assertEqual(res["winner"]["by_resilience_index"], "C")
        self.assertFalse(res["winner"]["thesis_confirmed"])
        self.assertEqual(f["ri_best"], "C")
        self.assertEqual(f["deg_lo_arm"], "D")
        self.assertEqual({a: m[a]["recovery_time"] for a in "ABCD"}, dict.fromkeys("ABCD", 0))
        # With a recovery time of 0 the index is the maintained throughput.
        for arm in "ABCD":
            self.assertAlmostEqual(
                m[arm]["resilience_index"], m[arm]["throughput_maintained"], places=12
            )
        self.assertAlmostEqual(
            f["ri_gap"], m["C"]["resilience_index"] - m["A"]["resilience_index"], 6
        )
        self.assertEqual(m["A"]["resilience_index"], m["B"]["resilience_index"])
        self.assertEqual(m["A"]["resilience_index"], m["D"]["resilience_index"])
        # The two Bayesian models are worse calibrated under shock than the two others.
        self.assertGreater(
            min(m["B"]["ece_shock"], m["D"]["ece_shock"]),
            max(m["A"]["ece_shock"], m["C"]["ece_shock"]),
        )

    def test_simulador_reproduz_o_que_o_arquivo_registra(self) -> None:
        """The simulator, re-run with the frozen seed, gives the values the file records."""
        feito = _simulation()
        if feito is None:
            self.skipTest("NumPy is not installed")
        series, residual = feito
        res = json.loads(FROZEN.read_text(encoding="utf-8"))
        n = res["parameters"]["n_steps"]
        cut = (2 * n) // 3
        self.assertAlmostEqual(
            float(series["W"][:cut].mean()) * 1.5, res["parameters"]["w_safe"], 9
        )
        self.assertAlmostEqual(
            float(series["lambda_t"][:cut].mean()), res["parameters"]["baseline_served"], 9
        )
        self.assertAlmostEqual(residual, res["sanity"]["little_residual_calm"], 12)
        self.assertLess(residual, 1e-9)

    def test_numeros_de_simulacao_citados_no_texto(self) -> None:
        """The simulator numbers quoted in the text are the ones the simulator produces."""
        feito = _simulation()
        if feito is None:
            self.skipTest("NumPy is not installed")
        series, _ = feito
        n = len(series["W"])
        cut = (2 * n) // 3
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for valor, casas in (
                (float(series["W"][:cut].max()), 2),
                (float(series["W"][cut:].mean()), 0),
                (float(series["L"][-1]), 0),
            ):
                self.assertIn(mb.fmt(valor, lang, casas), texto, f"{nome}: {valor}")

    def test_limites_do_experimento_citados_no_texto(self) -> None:
        """The split overlap and the two constant-throttle indices are what the code gives."""
        feito = _simulation()
        if feito is None:
            self.skipTest("NumPy is not installed")
        import numpy as np

        series, _ = feito
        f = mb.measure()
        n_win = f["n_steps"] - f["seq_len"]
        train_end, calm_start = int(n_win * 0.60), int(n_win * 0.45)
        cut = (2 * f["n_steps"]) // 3
        shock_len = n_win - int(n_win * 2 / 3)
        sys.path.insert(0, str(RAIZ / "scripts"))
        try:
            from controller import closed_loop_resilience
        finally:
            sys.path.pop(0)

        def replay(nivel: float) -> float:
            """Throughput kept by the shocked-tail replay under a constant throttle."""
            r = closed_loop_resilience(
                series["lambda_t"][cut:][:shock_len],
                series["mu_t"][cut:][:shock_len],
                np.full(shock_len, nivel),
                float(np.mean(series["lambda_t"][:cut])),
                np.random.default_rng(f["seed"] + 777),
            )
            return float(r["throughput_maintained"])

        piso, aberto = replay(0.2), replay(1.0)
        self.assertAlmostEqual(piso, f["ri"]["A"], 9)
        self.assertGreater(aberto, max(f["ri"].values()))
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for valor, casas in (
                (train_end, 0),
                (calm_start, 0),
                (train_end - calm_start, 0),
                (n_win - shock_len + f["seq_len"], 0),
                (piso, 4),
                (aberto, 4),
            ):
                self.assertIn(mb.fmt(valor, lang, casas), texto, f"{nome}: {valor}")

    def test_toda_figura_existe_nos_cinco_idiomas_e_dois_temas(self) -> None:
        """Every picture exists in five languages and two themes."""
        for lang in LANGS:
            for tema in THEMES:
                for tipo in KINDS:
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))
        for nome in ("lab-lockup-light.png", "lab-lockup-dark.png"):
            self.assertTrue((BRAND / nome).is_file(), nome)

    def test_rotulos_dos_cartoes_cabem_em_tres_linhas(self) -> None:
        """No card label needs more than three lines."""
        f = mb.measure()
        for lang in LANGS:
            largura = 26 if mb.MARKS[lang]["rtl"] else 30
            variaveis = mb.SPEC["vars"](f, lang)
            for rotulo in mb.SPEC["text"][lang]["cards"]:
                linhas = mb.wrap(rotulo.format(**variaveis), largura)
                self.assertLessEqual(len(linhas), 3, f"{lang}: {rotulo}")

    def test_figuras_sao_as_que_o_gerador_escreveria(self) -> None:
        """Every picture is byte for byte what the generator writes today."""
        f = mb.measure()
        for lang in LANGS:
            for tema in THEMES:
                esperado = {
                    "banner": mb.banner(mb.SPEC, lang, tema, f),
                    "cards": mb.cards(mb.SPEC, lang, tema, f),
                    "chart": mb.chart(mb.SPEC, lang, tema, f),
                }
                for tipo, fonte in esperado.items():
                    gravado = (BRAND / f"{tipo}-{lang}-{tema}.svg").read_text(encoding="utf-8")
                    self.assertEqual(gravado, fonte, f"{tipo} {lang} {tema}")


class TestReadmes(unittest.TestCase):
    """The five README files print the same frozen numbers."""

    def test_numeros_em_cada_idioma(self) -> None:
        """Each README prints the headline numbers formatted for its language."""
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for s in _expected(lang):
                self.assertIn(s, texto, f"{nome} lacks {s}")

    def test_a_menor_razao_vem_do_maior_erro_na_calmaria(self) -> None:
        """The chart legend and the text give the errors behind the lowest ratio, from the JSON."""
        m = json.loads(FROZEN.read_text(encoding="utf-8"))["models"]
        calm = {a: m[a]["mse_calm"] for a in "ABCD"}
        shock = {a: m[a]["mse_shock"] for a in "ABCD"}
        self.assertEqual(max(calm, key=calm.get), "D")
        self.assertEqual(min(shock, key=shock.get), "A")
        self.assertEqual({row["tone"] for row in mb.SPEC["chart"]["rows"]}, {"flat"})
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for v, casas in ((calm["A"], 1), (calm["D"], 1), (shock["A"], 0), (shock["D"], 0)):
                n = mb.fmt(v, lang, casas)
                self.assertEqual(texto.count(n), 2, f"{nome}: {n} in the text and the chart alt")

    def test_tabela_de_resultados_tem_cada_numero_no_seu_modelo(self) -> None:
        """Each row of the results table carries the numbers of its own model, in order."""
        f = mb.measure()
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8").replace("\u200e", "")
            linhas = {ln[2]: ln for ln in texto.split("\n") if re.match(r"\| [ABCD] \|", ln)}
            for arm in "ABCD":
                celulas = [c.strip() for c in linhas[arm].strip("|").split("|")]
                esperado = [
                    mb.fmt(f["deg"][arm], lang, 0),
                    mb.fmt(f["ece_shock"][arm], lang, 3),
                    mb.fmt(f["ri"][arm], lang, 4),
                ]
                self.assertEqual(
                    celulas[3:], [x.replace("\u200e", "") for x in esperado], f"{nome} {arm}"
                )

    def test_alvo_corrompido_e_o_que_o_texto_diz(self) -> None:
        """The count of scored steps with injected noise is the one every README gives."""
        feito = _simulation()
        if feito is None:
            self.skipTest("NumPy is not installed")
        series, _ = feito
        f = mb.measure()
        n_win = f["n_steps"] - f["seq_len"]
        inicio = int(n_win * 2 / 3) + f["seq_len"]
        ruido = int((series["obs_W"][inicio:] != series["W"][inicio:]).sum())
        self.assertEqual(ruido, 500)
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for valor in (ruido, f["n_steps"] - inicio):
                self.assertGreaterEqual(texto.count(mb.fmt(valor, lang, 0)), 2, nome)

    def test_contagem_de_testes_do_selo_do_readme(self) -> None:
        """The tests badge of each README matches the number of tests in ``tests/``."""
        n = sum(
            p.read_text(encoding="utf-8").count("\ndef test_")
            for p in (RAIZ / "tests").glob("test_*.py")
        )
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertIn(f"-{n}_passing-", texto, nome)

    def test_versao_do_torch_citada_e_a_do_lock(self) -> None:
        """Each README cites the lock's torch; an older torch only next to its commit."""
        lock = (RAIZ / "requirements.lock.txt").read_text(encoding="utf-8")
        versao = re.search(r"^torch==(\S+)$", lock, re.M)
        self.assertIsNotNone(versao, "requirements.lock.txt pins no torch")
        atual = versao.group(1)
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertNotIn("echo identical", texto, nome)
            self.assertIn(f"`requirements.lock.txt` (torch {atual},", texto, nome)
            for linha in texto.splitlines():
                for citada in re.findall(r"torch (\d+\.\d+\.\d+)", linha):
                    if citada != atual:
                        self.assertIn(
                            "ce198b1", linha, f"{nome}: torch {citada} without its commit"
                        )

    def test_alt_das_figuras_e_o_titulo_do_svg(self) -> None:
        """The alt text of each picture is the title of its SVG."""
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            alts = [html.unescape(a) for a in re.findall(r'<img[^>]*?alt="([^"]*)"', texto)]
            for tipo in KINDS:
                svg = (BRAND / f"{tipo}-{lang}-light.svg").read_text(encoding="utf-8")
                titulo = html.unescape(re.search(r"<title>(.*?)</title>", svg, flags=re.S).group(1))
                self.assertIn(titulo, alts, f"{nome}: alt of the {tipo}")

    def test_dados_simulados_na_primeira_tela_e_sem_tese_confirmada(self) -> None:
        """The first screen says the data are simulated, and no README claims the thesis holds."""
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            primeira = texto.split("\n## ")[0]
            self.assertIn(SIMULATED[lang], primeira.lower() if lang != "he" else primeira, nome)
            self.assertGreaterEqual(primeira.count("> [!"), 2, nome)
            self.assertIn("[!WARNING]", primeira, nome)
            self.assertNotIn("Thesis confirmed: True", texto, nome)

    def test_seletor_de_idiomas_e_destaque_do_corrente(self) -> None:
        """The language selector links the four other files and leaves the current one plain."""
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            topo = texto.split("\n## ")[0]
            for outro, arq in LANGS.items():
                if outro == lang:
                    self.assertNotIn(f"]({arq})", topo, nome)
                else:
                    self.assertIn(f"]({arq})", topo, nome)

    def test_paridade_com_o_ingles(self) -> None:
        """The translations have the numbers, link targets and structure of the English file."""
        site = "https://ulissesflores.com/"
        prefixo = {"en": "en/", "pt-BR": "", "es": "es/", "it": "it/", "he": "he/"}

        def ler(lang: str) -> str:
            """Return the text with the site page of its own language in a common form."""
            texto = (RAIZ / LANGS[lang]).read_text(encoding="utf-8")
            pagina = f"({site}{prefixo[lang]}repositorios/{RAIZ_NOME})"
            self.assertEqual(texto.count(pagina), 1, f"{lang}: page of the site")
            return texto.replace(pagina, f"({site}page)")

        n_en, a_en, e_en = _perfil(ler("en"))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil(ler(lang))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_todo_arquivo_local_citado_existe(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for a, b in ALVO.findall(texto):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue(
                    (RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist"
                )


if __name__ == "__main__":
    unittest.main()
