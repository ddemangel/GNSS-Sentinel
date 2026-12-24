"""Tester les liens de partage sans publier de site ni contacter GitHub."""

import csv
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "docs" / "index.html"
URL = "https://example.test/un-sous-dossier/"
REFERENCE = Path(__file__).with_name("reference.csv")


def test_pages():
    errors = []

    def serve(route):
        if route.request.url.split("#", 1)[0].split("?", 1)[0] == URL:
            route.fulfill(path=HTML, content_type="text/html; charset=utf-8")
        else:
            errors.append(route.request.url)
            route.abort()

    with REFERENCE.open(encoding="utf-8", newline="") as stream:
        variants = [
            row for row in csv.DictReader(stream) if row["largeur_px"] == "1320"
        ]
    assert len(variants) == 24
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_BIN"))
        page = browser.new_page(offline=True)
        page.set_default_timeout(5000)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("**/*", serve)
        for row in variants:
            family, scenario, variant = (
                row["exercice"],
                row["scenario"],
                row["variante"],
            )
            fragment = f"#{family}/{scenario}/{variant}"
            page.goto("about:blank")
            page.goto(URL + "?discard=this" + fragment)
            link = page.locator("#scenarioLink")
            assert link.is_visible() and link.get_attribute("href") == URL + fragment
            if family == "hebergement":
                assert page.locator("#shelter").is_visible()
                assert page.locator("#crisis").input_value() == scenario
                assert (
                    page.locator("#variants [aria-pressed=true]").get_attribute(
                        "data-order"
                    )
                    == variant
                )
                total = row["places_du_tour"]
                assert page.locator("#roundCount").inner_text() == (
                    "Incomplet" if total == "incomplet" else f"{total} places"
                )
            else:
                assert page.locator("#cases").is_visible()
                assert page.locator("#scenario").input_value() == scenario
                assert (
                    page.locator("#levels [aria-pressed=true]").get_attribute("data-p")
                    == variant
                )
                number = int(row["dossiers_erreurs"]) or int(row["dossiers_corrects"])
                assert page.locator("#kpi").inner_text().startswith(str(number))
        for bad in [
            "#aide/normal/12",
            "#aide/__proto__/80",
            "#hebergement/shift/other",
            "#other/a/b",
            "#aide/shared/100/extra",
        ]:
            page.goto(URL + bad)
            page.wait_for_url(URL + "#hebergement/jump/plain")
            assert page.locator("#shelter").is_visible()
            assert page.locator("#crisis").input_value() == "jump"
        page.locator("#crisis").select_option("conflict")
        page.locator('[data-order="repeat"]').click()
        assert page.url == URL + "#hebergement/conflict/repeat"
        page.locator("#caseTab").click()
        page.locator("#scenario").select_option("faulty")
        page.locator('[data-p="100"]').click()
        assert page.url == URL + "#aide/faulty/100"
        page.reload()
        assert page.locator("#kpi").inner_text() == "55"
        assert not errors, errors
        browser.close()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les assertions doivent être activées.")
    test_pages()
    print(
        "24 liens de partage, 5 liens invalides et le changement de scénario sont vérifiés."
    )
