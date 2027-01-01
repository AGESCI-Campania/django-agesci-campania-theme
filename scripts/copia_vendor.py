"""Copia nei due pacchetti le librerie di terze parti, servite dal sito e non da un CDN.

Uso: npm ci && npm run build:vendor

Le versioni sono quelle fissate in package.json. I file finiscono in ``static/<app>/vendor/``
e vanno committati, come il CSS compilato. Dai file si toglie solo il commento
``sourceMappingURL``: la mappa non è inclusa e ManifestStaticFilesStorage farebbe fallire
``collectstatic``.
"""

import json
import re
import shutil
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
MODULI = RADICE / "node_modules"
TEMA = RADICE / "agesci_theme/static/agesci_theme/vendor"
COREUI = RADICE / "coreui/agesci_coreui/static/agesci_coreui/vendor"

# cartella di destinazione -> (file da copiare, pacchetti di cui riportare la licenza:
# comprende le librerie che i bundle contengono al loro interno)
LIBRERIE: dict[Path, tuple[list[str], list[str]]] = {
    TEMA / "bootstrap": (
        ["bootstrap/dist/css/bootstrap.min.css", "bootstrap/dist/js/bootstrap.bundle.min.js"],
        [
            "bootstrap",
            "@floating-ui/dom",
            "@floating-ui/core",
            "@floating-ui/utils",
            "vanilla-calendar-pro",
        ],
    ),
    TEMA / "masonry": (["masonry-layout/dist/masonry.pkgd.min.js"], ["masonry-layout"]),
    COREUI / "coreui": (
        [
            "@coreui/coreui/dist/css/coreui.min.css",
            "@coreui/coreui/dist/js/coreui.bundle.min.js",
        ],
        ["@coreui/coreui", "@popperjs/core"],
    ),
}

# Gli stessi pesi che il tema chiedeva a Google Fonts.
FONT = {"montserrat": [600, 700], "open-sans": [400, 600]}
ALFABETI = ["latin-ext", "latin"]


def licenza(pacchetto: str) -> str:
    cartella = MODULI / pacchetto
    dati = json.loads((cartella / "package.json").read_text(encoding="utf-8"))
    titolo = f"{dati['name']} {dati['version']} ({dati['license']})"
    testi = sorted(p for p in cartella.iterdir() if p.name.lower().startswith("licen"))
    if testi:
        testo = testi[0].read_text(encoding="utf-8").strip()
    else:
        # Masonry non ha un file di licenza: la dichiara nel README e in testa al JS.
        testo = (
            f"Autore: {dati['author']}. Licenza {dati['license']}: "
            "http://desandro.mit-license.org e intestazione del file."
        )
    return f"{titolo}\n{'=' * len(titolo)}\n\n{testo}\n"


def scrivi_licenze(cartella: Path, pacchetti: list[str]) -> None:
    testo = "\n\n".join(licenza(p) for p in pacchetti)
    (cartella / "LICENZE.txt").write_text(testo, encoding="utf-8")


def copia_librerie() -> None:
    for cartella, (file, pacchetti) in LIBRERIE.items():
        cartella.mkdir(parents=True)
        for percorso in file:
            testo = (MODULI / percorso).read_text(encoding="utf-8")
            testo = re.sub(r"\n?(/\*|//)# sourceMappingURL=\S+( ?\*/)?\s*$", "\n", testo)
            (cartella / Path(percorso).name).write_text(testo, encoding="utf-8")
        scrivi_licenze(cartella, pacchetti)


def copia_font() -> None:
    cartella = TEMA / "font"
    cartella.mkdir(parents=True)
    css = ["/* Generato da scripts/copia_vendor.py: font del Manuale Immagine Coordinata. */"]
    for font, pesi in FONT.items():
        origine = MODULI / "@fontsource" / font
        for peso in pesi:
            sorgente = (origine / f"{peso}.css").read_text(encoding="utf-8")
            for alfabeto in ALFABETI:
                nome = f"{font}-{alfabeto}-{peso}-normal"
                blocchi = re.findall(r"@font-face \{.*?\}", sorgente, re.DOTALL)
                blocco = next((b for b in blocchi if f"/{nome}.woff2" in b), None)
                if blocco is None:
                    raise SystemExit(f"{nome}: @font-face non trovato, controllare @fontsource")
                css.append(
                    re.sub(r"src: [^;]+;", f'src: url("{nome}.woff2") format("woff2");', blocco)
                )
                shutil.copyfile(origine / "files" / f"{nome}.woff2", cartella / f"{nome}.woff2")
    (cartella / "font.css").write_text("\n".join(css) + "\n", encoding="utf-8")
    scrivi_licenze(cartella, [f"@fontsource/{font}" for font in FONT])


if __name__ == "__main__":
    for base in (TEMA, COREUI):
        shutil.rmtree(base, ignore_errors=True)
    copia_librerie()
    copia_font()
    for base in (TEMA, COREUI):
        for file in sorted(p for p in base.rglob("*") if p.is_file()):
            print(f"{file.stat().st_size:>8}  {file.relative_to(RADICE)}")
