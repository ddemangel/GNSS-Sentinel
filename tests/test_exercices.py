"""Contrôles du démonstrateur civil sur des données synthétiques, navigateur hors ligne."""

import csv
import json
import os
from collections import Counter
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BROWSER_BINARY = os.environ.get("CHROMIUM_BIN")
HTML = ROOT / "docs" / "index.html"
# Les séries courtes répartissent les téléchargements sur des pages séparées.
SERIES = {
    "shared": ["jump", "shift"],
    "faulty": ["lie", "conflict"],
    "missing": ["absent"],
    "normal": ["stable"],
}
matrix = []


def expect_aid_counts(mode, level):
    """Calcul indépendant par énumération des secondes compatibles avec les pièces."""
    second = Counter()
    for s in range(-500, 500):
        if not level or level == 80 and s % 5 == 4:
            second["unknown"] += 1
            continue
        mid = s + (60 if mode == "faulty" else 0)
        outcomes = {t < 0 for t in range(mid - 5, mid + 6)}
        if len(outcomes) != 1:
            second["unknown"] += 1
        elif (s < 0) in outcomes:
            second["correct"] += 1
        else:
            second["wrong"] += 1
    return second


def verify_sheet(pg, docs):
    pg.evaluate("window.print=()=>{}")
    pg.locator("#printPlace").click()
    pg.emulate_media(media="print")
    assert pg.locator("#worksheet").is_visible()
    assert not pg.locator("main").is_visible()
    assert pg.locator("#paperRows tr").count() == len(docs)
    for i, d in enumerate(docs):
        row = pg.locator("#paperRows tr").nth(i).locator("td").all_text_contents()
        assert row == [
            str(i + 1),
            d["centre"],
            str(d["tour"]),
            d["heure_affichee"],
            str(d["places"]),
        ]
    pg.evaluate("window.dispatchEvent(new Event('afterprint'))")
    pg.emulate_media(media="screen")
    assert pg.locator("main").is_visible()


def run(browser, width, mode):
    pg = browser.new_page(viewport={"width": width, "height": 920}, offline=True)
    pg.set_default_timeout(15000)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.on(
        "request",
        lambda req: errs.append(req.url) if not req.url.startswith("file:") else None,
    )
    pg.goto(HTML.as_uri())
    assert pg.locator("#scenarioLink").is_hidden()

    for event in SERIES[mode]:
        pg.locator("#crisis").select_option(event)
        for order in ["plain", "repeat"]:
            pg.locator(f'button[data-order="{order}"]').click()
            assert pg.evaluate("document.documentElement.scrollWidth") <= width
            with pg.expect_download() as save:
                pg.locator("#downloadPlaces").click()
            rep = json.loads(Path(save.value.path()).read_text(encoding="utf-8"))
            assert rep["scenario"] == event and rep["ordre"] == order
            assert rep["tri_horaire"]["total"] == (
                12 if event in ("shift", "stable") else 52
            )
            expected = (
                52
                if event == "lie"
                else None
                if event in ("conflict", "absent")
                else 12
            )
            assert rep["bilan_du_tour"]["total"] == expected
            assert rep["bilan_du_tour"]["centres"][1]["places"] == 12
            assert len(rep["bulletins"]) == 4 + (event == "conflict") - (
                event == "absent"
            ) + (order == "repeat")
            assert rep["conclusion"] == (
                "incomplet"
                if expected is None
                else "erreur"
                if expected == 52
                else "conforme_au_corrige"
            )
            assert pg.locator("#roundCount").inner_text() == (
                "Incomplet" if expected is None else f"{expected} places"
            )
            assert len(pg.locator("#placeRows tr").all()) == len(rep["bulletins"])
            matrix.append(
                [
                    width,
                    "hebergement",
                    event,
                    order,
                    rep["tri_horaire"]["total"],
                    "incomplet" if expected is None else expected,
                    "",
                    "",
                    "",
                    "OK",
                ]
            )
            if width == 1320:
                verify_sheet(pg, rep["bulletins"])
    pg.locator("#caseTab").click()
    assert pg.locator("#kpi").inner_text().startswith("792"), errs

    pg.locator("#scenario").select_option(mode)
    for level in (0, 80, 100):
        pg.locator(f'button[data-p="{level}"]').click()
        assert pg.evaluate("document.documentElement.scrollWidth") <= width
        with pg.expect_download() as save:
            pg.locator("#download").click()
        data = json.loads(Path(save.value.path()).read_text(encoding="utf-8"))
        assert (
            data["presentations"] == 1050
            and data["repetitions"] == 50
            and data["dossiers"] == 1000
        )
        assert data["pourcentage_pieces"] == level and data["scenario"] == mode
        expected = (
            (0, 0, 1000)
            if mode == "missing"
            else (1000, 0, 0)
            if mode == "normal"
            else (880, 120, 0)
        )
        assert (
            tuple(data["tri_initial"][k] for k in ("correct", "wrong", "unknown"))
            == expected
        )
        second = expect_aid_counts(mode, level)
        assert all(
            data["apres_examen"][k] == second[k]
            for k in ("correct", "wrong", "unknown")
        )
        assert data["intervalle_ambigu"] + data["sans_piece"] == second["unknown"]
        matrix.append(
            [
                width,
                "aide",
                mode,
                level,
                "",
                "",
                second["correct"],
                second["wrong"],
                second["unknown"],
                "OK",
            ]
        )
    pg.locator("#filter").select_option("all")
    pg.locator("#next").click()
    assert pg.locator("#counter").inner_text().startswith("11 à 20")
    pg.locator("#prev").click()
    assert pg.locator("#prev").is_disabled()
    pg.locator("#filter").select_option("wrongB")
    assert pg.locator("#counter").inner_text() == (
        "1 à 10 sur 55" if mode == "faulty" else "0 dossier"
    )
    pg.locator("#housingTab").click()
    assert pg.locator("#shelter").is_visible() and pg.locator("#cases").is_hidden()
    assert not errs, errs
    print(width, mode, "OK")
    pg.close()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les assertions doivent être activées.")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=BROWSER_BINARY)
        for w in [1320, 850, 390, 320]:
            for mode in SERIES:
                run(browser, w, mode)
        browser.close()

    assert len(matrix) == 96
    assert len({tuple(row[:4]) for row in matrix}) == 96
    print("96 vérifications de scénarios réussies. 12 fiches sans corrigé contrôlées.")
    output = os.environ.get("GNSS_EXERCISE_REPORT")
    if output:
        with Path(output).open("x", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(
                [
                    "largeur_px",
                    "exercice",
                    "scenario",
                    "variante",
                    "places_tri_horaire",
                    "places_du_tour",
                    "dossiers_corrects",
                    "dossiers_erreurs",
                    "dossiers_attente",
                    "conformite_au_corrige_du_test",
                ]
            )
            writer.writerows(matrix)
