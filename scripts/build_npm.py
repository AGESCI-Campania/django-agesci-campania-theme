"""Prepara il pacchetto npm @agesci-campania/theme in build/npm/.

Uso: npm run build:npm

I file vengono da ``agesci_theme/static/agesci_theme/``: nel repo non c'è una seconda copia. La
versione è quella di ``pyproject.toml``, scritta come vuole npm (3.0.0a11 -> 3.0.0-alpha.11); quella
di Bootstrap è quella fissata in ``package.json``.
"""

import json
import re
import shutil
import tomllib
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
STATICI = RADICE / "agesci_theme/static/agesci_theme"
USCITA = RADICE / "build/npm"

FASI = {"a": "alpha", "b": "beta", "rc": "rc"}


def versione_npm(versione: str) -> str:
    """Da PEP 440 a semver. Il punto prima del numero serve: alpha.10 viene dopo alpha.9."""
    m = re.fullmatch(r"(\d+\.\d+\.\d+)(?:(a|b|rc)(\d+))?", versione)
    if m is None:
        raise SystemExit(f"Versione {versione!r} senza un equivalente su npm")
    base, fase, numero = m.groups()
    return f"{base}-{FASI[fase]}.{numero}" if fase else base


def costruisci(uscita: Path = USCITA) -> dict:
    progetto = tomllib.loads((RADICE / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    strumenti = json.loads((RADICE / "package.json").read_text(encoding="utf-8"))
    dati = json.loads((RADICE / "npm/package.json").read_text(encoding="utf-8"))
    dati["version"] = versione_npm(progetto["version"])
    dati["peerDependencies"] = {"bootstrap": strumenti["devDependencies"]["bootstrap"]}

    shutil.rmtree(uscita, ignore_errors=True)
    shutil.copytree(STATICI / "scss", uscita / "scss")
    shutil.copytree(STATICI / "img", uscita / "img")
    (uscita / "js").mkdir()
    shutil.copyfile(STATICI / "js/browser-check.js", uscita / "js/browser-check.js")
    shutil.copyfile(RADICE / "LICENSE", uscita / "LICENSE")
    shutil.copyfile(RADICE / "npm/README.md", uscita / "README.md")
    testo = json.dumps(dati, indent=2, ensure_ascii=False) + "\n"
    (uscita / "package.json").write_text(testo, encoding="utf-8")
    return dati


if __name__ == "__main__":
    pacchetto = costruisci()
    print(f"{pacchetto['name']} {pacchetto['version']} in {USCITA.relative_to(RADICE)}")
