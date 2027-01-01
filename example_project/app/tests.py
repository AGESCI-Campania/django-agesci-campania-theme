"""Smoke test del progetto demo: ogni pagina si renderizza, per tutte le branche.

Girano sia col tema Bootstrap 6 sia con CoreUI:
    uv run pytest
    uv run pytest --ds=config.settings_coreui
"""

import re
import runpy
import tempfile
from pathlib import Path

from django.core.management import call_command
from django.test import SimpleTestCase, TestCase, override_settings

from agesci_theme.context_processors import BRANCHE_VALIDE

PAGINE = ["/", "/components/", "/form-demo/", "/form-demo/?invalid=1", "/accounts/login/"]


class PagineDemoTests(TestCase):
    def test_tutte_le_pagine_per_tutte_le_branche(self):
        for branca in sorted(BRANCHE_VALIDE):
            with override_settings(AGESCI_THEME_BRANCA=branca):
                for url in PAGINE:
                    with self.subTest(branca=branca, url=url):
                        r = self.client.get(url)
                        self.assertEqual(r.status_code, 200)
                        self.assertContains(r, f'data-branca="{branca}"')

    def test_form_invalido_mostra_gli_errori(self):
        r = self.client.get("/form-demo/?invalid=1")
        self.assertContains(r, "invalid-feedback")

    def test_login_allauth_invalido_mostra_gli_errori(self):
        r = self.client.post(
            "/accounts/login/", {"login": "x@example.com", "password": "sbagliata"}
        )
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "alert")


class ContrastoBrancheTests(SimpleTestCase):
    """Nei CSS compilati i testi della branca si leggono (WCAG 1.4.3, 4,5:1):
    --ag-on-primary-subtle sul bianco e su --ag-primary-subtle, anche col 12% di
    primario sopra (mouse sulla subnav); --ag-on-primary sui fondi pieni."""

    RADICE = Path(__file__).resolve().parents[2]
    CSS = [
        "agesci_theme/static/agesci_theme/css/agesci.css",
        "agesci_theme/static/agesci_theme/css/agesci.min.css",
        "coreui/agesci_coreui/static/agesci_coreui/css/agesci-coreui.css",
        "coreui/agesci_coreui/static/agesci_coreui/css/agesci-coreui.min.css",
    ]

    @staticmethod
    def _rgb(valore):
        if valore.startswith("#"):
            cifre = valore[1:] if len(valore) == 7 else "".join(c * 2 for c in valore[1:])
            return [int(cifre[i : i + 2], 16) for i in (0, 2, 4)]
        return [float(n) for n in re.fullmatch(r"rgb\((.+)\)", valore)[1].split(",")]

    @staticmethod
    def _contrasto(a, b):
        def luminanza(rgb):
            r, g, b = (
                v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
                for v in (c / 255 for c in rgb)
            )
            return 0.2126 * r + 0.7152 * g + 0.0722 * b

        chiaro, scuro = sorted((luminanza(a), luminanza(b)), reverse=True)
        return (chiaro + 0.05) / (scuro + 0.05)

    def test_testi_della_branca(self):
        for css in self.CSS:
            testo = (self.RADICE / css).read_text(encoding="utf-8")
            for branca in sorted(BRANCHE_VALIDE):
                with self.subTest(css=css, branca=branca):
                    blocco = re.search(rf'\[data-branca="?{branca}"?\]\s*{{([^}}]*)}}', testo)[1]
                    colori = dict(re.findall(r"(--ag-[\w-]+):\s*([^;]+)", blocco))

                    def colore(nome, colori=colori):
                        return self._rgb(colori[f"--ag-{nome}"])

                    primario, sfondo, scritta = (
                        colore("primary"),
                        colore("primary-subtle"),
                        colore("on-primary-subtle"),
                    )
                    mouse = [0.12 * p + 0.88 * s for p, s in zip(primario, sfondo, strict=True)]
                    self.assertGreaterEqual(self._contrasto(scritta, sfondo), 4.5)
                    self.assertGreaterEqual(self._contrasto(scritta, mouse), 4.5)
                    self.assertGreaterEqual(self._contrasto(scritta, [255, 255, 255]), 4.5)
                    self.assertGreaterEqual(self._contrasto(scritta, self._rgb("#d9dbde")), 4.5)
                    scuro = "#323a49" if "coreui" in css else "#2d3136"
                    self.assertGreaterEqual(
                        self._contrasto(colore("primary-chiaro"), self._rgb(scuro)), 4.5
                    )
                    for fondo in ("primary-solid", "primary-hover", "primary-active"):
                        self.assertGreaterEqual(
                            self._contrasto(colore("on-primary"), colore(fondo)), 4.5, fondo
                        )

    def test_testi_di_stato_coreui(self):
        """--ag-<stato>-testo: prima i valori per i fondi chiari, poi per gli scuri."""
        for css in self.CSS[2:]:
            testo = (self.RADICE / css).read_text(encoding="utf-8")
            for stato in ("success", "info", "warning", "danger"):
                with self.subTest(css=css, stato=stato):
                    chiaro, scuro = re.findall(rf"--ag-{stato}-testo:\s*([^;}}]+)", testo)[:2]
                    self.assertGreaterEqual(
                        self._contrasto(self._rgb(chiaro), self._rgb("#f3f4f7")), 4.5
                    )
                    self.assertGreaterEqual(
                        self._contrasto(self._rgb(scuro), self._rgb("#323a49")), 4.5
                    )


class MessaggiTests(SimpleTestCase):
    """I livelli di Django diventano classi che il framework conosce (error → danger)."""

    def test_classi_dei_messaggi(self):
        from django.apps import apps
        from django.contrib.messages import constants
        from django.contrib.messages.storage.base import Message
        from django.template.loader import render_to_string

        from agesci_theme.context_processors import agesci_theme

        coreui = apps.is_installed("agesci_coreui")
        template, prefisso = (
            ("agesci_coreui/base.html", "alert-")
            if coreui
            else ("agesci_theme/base.html", "theme-")
        )
        for livello, classe in (
            (constants.DEBUG, "secondary"),
            (constants.INFO, "info"),
            (constants.SUCCESS, "success"),
            (constants.WARNING, "warning"),
            (constants.ERROR, "danger"),
        ):
            with self.subTest(classe=classe):
                messaggio = Message(livello, "Prova", extra_tags="mia-classe")
                html = render_to_string(template, {**agesci_theme(None), "messages": [messaggio]})
                self.assertIn(f'class="alert {prefisso}{classe} mia-classe', html)


class AvvisoBrowserTests(TestCase):
    """Solo tema Bootstrap 6: il base.html di CoreUI non ha l'avviso."""

    def _html(self, valore):
        from django.template.loader import render_to_string

        from agesci_theme.context_processors import agesci_theme

        with override_settings(AGESCI_THEME_AVVISO_BROWSER=valore):
            return render_to_string("agesci_theme/base.html", agesci_theme(None))

    def test_attivo_testo_proprio_e_spento(self):
        self.assertIn("browser-check.js", self._html(True))
        self.assertNotIn("data-testo", self._html(True))
        self.assertIn('data-testo="Aggiorna &lt;ora&gt;"', self._html("Aggiorna <ora>"))
        self.assertNotIn("browser-check.js", self._html(False))


class SottotitoloTests(SimpleTestCase):
    """AGESCI_THEME_SOTTOTITOLO (issue #15)."""

    def _brand(self, template, sottotitolo, selettore, **contesto):
        from django.template.loader import render_to_string

        from agesci_theme.context_processors import agesci_theme

        with override_settings(AGESCI_THEME_SOTTOTITOLO=sottotitolo):
            html = render_to_string(template, {**agesci_theme(None), **contesto})
        trovato = re.search(rf'<a [^>]*class="{selettore}.*?</a>', html, re.DOTALL)
        assert trovato is not None
        return trovato[0]

    def test_vuoto_lascia_la_testata_com_era(self):
        html = self._brand("agesci_theme/base.html", "", "ag-header-brand")
        self.assertIn(
            '\n        <span class="d-none sm:d-inline">Demo AGESCI Campania</span>\n', html
        )
        self.assertEqual(html.count("<span"), 1)

    def test_partial_uguale_a_base(self):
        for testo in ("", "Prova <b>"):
            with self.subTest(testo=testo):
                selettore = "ag-header-brand"
                base = self._brand("agesci_theme/base.html", testo, selettore)
                partial = self._brand(
                    "agesci_theme/partials/brand.html", testo, selettore, classe="my-3 lg:my-0"
                )
                self.assertHTMLEqual(base, partial)
                self.assertEqual("Prova &lt;b&gt;" in base, bool(testo))

    def test_partial_con_parametri(self):
        html = self._brand(
            "agesci_theme/partials/brand.html",
            "Prova",
            "ag-header-brand",
            url="/casa/",
            nome_sempre=True,
        )
        self.assertIn('href="/casa/"', html)
        self.assertIn("<span>Demo AGESCI Campania</span>", html)

    def test_coreui(self):
        with override_settings(
            INSTALLED_APPS=["agesci_coreui", "agesci_theme", "django.contrib.staticfiles"]
        ):
            for testo in ("", "Prova"):
                html = self._brand("agesci_coreui/base.html", testo, "sidebar-brand")
                self.assertEqual("ag-sidebar-brand-sottotitolo" in html, bool(testo))


class WidgetBootstrap6Tests(TestCase):
    """Logica lato server dei widget dei componenti form di Bootstrap 6
    (agesci_theme.forms); il comportamento nel browser è del JS di Bootstrap."""

    def _form(self, **campi):
        from django import forms

        return type("F", (forms.Form,), campi)

    def test_selettore_data_accetta_il_formato_italiano(self):
        from django import forms

        from agesci_theme.forms import SelettoreData

        F = self._form(data=forms.DateField(widget=SelettoreData()))
        for valore in ("26/10/2026", "2026-10-26", "5/1/2026"):
            with self.subTest(valore=valore):
                form = F({"data": valore})
                self.assertTrue(form.is_valid(), form.errors)
        # Ridisegnato in ISO: il datepicker lo legge all'avvio e lo mostra come GG/MM/AAAA.
        html = str(F({"data": "26/10/2026"})["data"])
        self.assertIn('value="2026-10-26"', html)

    def test_combobox_multiplo_legge_un_campo_per_valore(self):
        from django import forms
        from django.http import QueryDict

        from agesci_theme.forms import ComboboxMultiplo

        F = self._form(
            b=forms.MultipleChoiceField(
                choices=[("lc", "L/C"), ("eg", "E/G")], widget=ComboboxMultiplo()
            )
        )
        form = F(QueryDict("b=lc&b=eg"))
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data["b"], ["lc", "eg"])

    def test_campo_chip(self):
        from django.http import QueryDict

        from agesci_theme.forms import CampoChip

        F = self._form(tag=CampoChip(max_chip=2))
        self.assertEqual(F({"tag": " a, b ,"}).is_valid(), True)
        self.assertFalse(F({"tag": "a,b,c"}).is_valid())
        # Un campo per chip (Bootstrap 6 alpha.2); senza chip non arriva nulla.
        form = F(QueryDict("tag=a&tag=b"))
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data["tag"], ["a", "b"])
        self.assertFalse(F(QueryDict("")).is_valid())
        html = str(form["tag"])
        self.assertIn('data-bs-max-items="2"', html)
        self.assertIn('class="menu-item selected" type="button" data-bs-value="a"', html)

    def test_errori_su_contenitore(self):
        from django import forms

        from agesci_theme.forms import CodiceOTP, InputConAdorno

        F = self._form(
            codice=forms.CharField(widget=CodiceOTP()),
            quota=forms.CharField(widget=InputConAdorno(prefisso="€")),
        )
        form = F({})
        form.is_valid()
        self.assertIn('class="otp otp-connected is-invalid"', str(form["codice"]))
        self.assertIn("form-adorn is-invalid", str(form["quota"]))


class RisorseLocaliTests(TestCase):
    """Le pagine non caricano nulla da servizi esterni (CDN, Google Fonts): issue #12."""

    RADICE = Path(__file__).resolve().parents[2]
    VENDOR = [
        "agesci_theme/static/agesci_theme/vendor",
        "coreui/agesci_coreui/static/agesci_coreui/vendor",
    ]

    def test_script_stili_e_immagini_dal_sito(self):
        for url in PAGINE:
            html = self.client.get(url).content.decode()
            risorse = re.findall(r"<(?:link|script|img|source|iframe)\b[^>]*>", html)
            self.assertTrue(risorse)
            for tag in risorse:
                with self.subTest(url=url, tag=tag):
                    self.assertNotRegex(tag, r"""(?:href|src|srcset)=["'](?:https?:)?//""")

    def test_css_senza_indirizzi_esterni(self):
        file = [p for v in self.VENDOR for p in (self.RADICE / v).rglob("*.css")]
        self.assertEqual(len(file), 3)
        for css in file:
            with self.subTest(css=css.name):
                testo = css.read_text(encoding="utf-8")
                self.assertNotRegex(testo, r"""url\(["']?(?:https?:)?//|@import""")

    def test_collectstatic_con_manifest(self):
        """Fallisce se un file rimanda a un altro che non c'è (es. sourceMappingURL)."""
        archivio = "django.contrib.staticfiles.storage.ManifestStaticFilesStorage"
        with (
            tempfile.TemporaryDirectory() as cartella,
            override_settings(
                STATIC_ROOT=cartella, STORAGES={"staticfiles": {"BACKEND": archivio}}
            ),
        ):
            call_command("collectstatic", interactive=False, verbosity=0)
            self.assertTrue(list(Path(cartella).glob("agesci_theme/vendor/font/font.*.css")))


class PacchettoNpmTests(SimpleTestCase):
    def test_versione_e_contenuto(self):
        radice = Path(__file__).resolve().parents[2]
        modulo = runpy.run_path(str(radice / "scripts/build_npm.py"))
        for pypi, npm in {
            "3.0.0a11": "3.0.0-alpha.11",
            "3.0.0b1": "3.0.0-beta.1",
            "3.0.0rc2": "3.0.0-rc.2",
            "3.1.0": "3.1.0",
        }.items():
            self.assertEqual(modulo["versione_npm"](pypi), npm)
        with tempfile.TemporaryDirectory() as cartella:
            uscita = Path(cartella) / "npm"
            dati = modulo["costruisci"](uscita)
            self.assertIn("bootstrap", dati["peerDependencies"])
            origine = radice / "agesci_theme/static/agesci_theme"
            for sorgente in (origine / "scss").glob("*.scss"):
                copia = uscita / "scss" / sorgente.name
                self.assertEqual(copia.read_bytes(), sorgente.read_bytes())
            self.assertTrue((uscita / "js/browser-check.js").is_file())
            self.assertTrue((uscita / "img/EMBLEMA_CAMPANIA_WHITE.svg").is_file())
