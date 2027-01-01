# Pubblicare su PyPI

Questa guida spiega come rilasciare `django-agesci-campania-theme` su
[PyPI](https://pypi.org) in modo che chiunque possa installarlo con
`pip install django-agesci-campania-theme` senza dipendere da GitHub.

Il workflow `.github/workflows/publish.yml` **pubblica automaticamente su PyPI**
ogni volta che viene creata una release GitHub. La sezione 1 descrive la
configurazione iniziale necessaria (da fare una sola volta); le sezioni
successive coprono il rilascio manuale.

---

## 1. Configurazione iniziale — Trusted Publishing (da fare una volta sola)

Il workflow usa il **Trusted Publishing** di PyPI tramite OIDC: non servono
token nei secret di GitHub. PyPI verifica direttamente l'identità del workflow.

### 1a. Crea l'ambiente `pypi` su GitHub

1. Vai su **Settings → Environments → New environment** nel repository.
2. Chiamalo `pypi`.
3. (Facoltativo) Aggiungi *Required reviewers* per richiedere approvazione
   manuale prima di ogni pubblicazione.

### 1b. Configura il Trusted Publisher su PyPI

1. Accedi su <https://pypi.org> con l'account del progetto.
2. Vai su **Your projects → django-agesci-campania-theme → Settings →
   Publishing → Add a new publisher**.
3. Scegli **GitHub Actions** e compila:

   | Campo | Valore |
   |---|---|
   | Owner | `AGESCI-Campania` |
   | Repository | `django-agesci-campania-theme` |
   | Workflow filename | `publish.yml` |
   | Environment name | `pypi` |

4. Salva. Da questo momento il workflow è autorizzato a pubblicare senza token.

> Se il pacchetto non è ancora su PyPI, crea prima il Trusted Publisher nella
> sezione **Account Settings → Publishing → Add a pending publisher** (non
> serve un progetto esistente).

---

## 2. Flusso di rilascio automatico

Con il Trusted Publishing configurato, il flusso è:

```bash
# 1. aggiorna la versione
#    - pyproject.toml  →  version = "X.Y.Z"
#    - README.md       →  badge version

# 2. ricompila il CSS se hai modificato lo SCSS
npm run build:css

# 3. committa tutto
git add pyproject.toml README.md agesci_theme/static/agesci_theme/css/
git commit -m "Rilascio vX.Y.Z"
git push origin main

# 4. crea il tag e la release su GitHub
git tag vX.Y.Z
git push origin vX.Y.Z
gh release create vX.Y.Z --title "vX.Y.Z" --generate-notes
```

Alla creazione della release, GitHub Actions eseguirà automaticamente
`publish.yml`: build del pacchetto, check Django, upload su PyPI.

### Pre-release (serie 3.x su Bootstrap 6 alpha)

Finché Bootstrap 6 è in alpha il tema viene rilasciato come **pre-release PEP 440**
(`3.0.0a1`, `3.0.0a2`, `3.0.0a3`, `3.0.0a4`, `3.0.0a5`, `3.0.0a6`, `3.0.0a7`, `3.0.0a8`, `3.0.0a9`, `3.0.0a10`, `3.0.0a11`, … poi `b`, `rc`, e `3.0.0` quando Bootstrap 6 è stabile):

```bash
# versione in pyproject.toml: "3.0.0a11"  (CoreUI: "0.2.0a10" in coreui/pyproject.toml)
git tag v3.0.0a11                          # tema Bootstrap; per CoreUI: coreui-v0.2.0a10
git push origin v3.0.0a11
gh release create v3.0.0a11 --verify-tag --prerelease --title "v3.0.0a11" --notes "Pre-release: Bootstrap 6.0.0-alpha.2"
```

- Si rilascia da `main` (Bootstrap 6). Le correzioni alla serie 2.x (Bootstrap 5) si fanno nel branch
  `bootstrap-5` (creato dalla 2.7.0) e si pubblicano con tag `v2.7.x` da lì.
- La descrizione di una versione su PyPI (il `README.md`) è immutabile: usa solo link **assoluti**
  (relativi danno 404 su PyPI) e, per correggerla, serve una nuova versione.
- PyPI e gli installer trattano `3.0.0a1` come pre-release: gli utenti la ottengono solo con
  `uv add --prerelease allow django-agesci-campania-theme` / `pip install --pre …`.
- Ad ogni nuova alpha di Bootstrap 6: rileggere `https://getbootstrap.com/llms.txt` e la guida di migrazione
  ufficiale, aggiornare la versione in `package.json` e lanciare `npm run build:vendor` e
  ripetere la verifica nel browser (vedi `docs/sviluppo.md`).
- Il pacchetto CoreUI `0.2.0a10` richiede `django-agesci-campania-theme>=3.0.0a11`: pubblica prima il tema.

---

## 3. Rilascio manuale (senza GitHub Actions)

### Prerequisiti

- **uv ≥ 0.4** — già usato nel progetto.
- **API token PyPI** — generalo su <https://pypi.org/manage/account/token/>.

### Build

```bash
npm run build:css          # assicurati che il CSS sia aggiornato
rm -rf dist/
uv build                   # genera .whl e .tar.gz in dist/
```

Verifica il contenuto:

```bash
tar tzf dist/django_agesci_campania_theme-*.tar.gz | head -30
```

### Prova su TestPyPI

```bash
uv publish \
  --publish-url https://test.pypi.org/legacy/ \
  --token pypi-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

pip install --index-url https://test.pypi.org/simple/ django-agesci-campania-theme
```

### Pubblica su PyPI

`uv publish` non legge `credentials.toml` automaticamente fuori da CI:
passa il token via flag o variabile d'ambiente.

```bash
# con flag esplicito
uv publish --token pypi-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# oppure con variabile d'ambiente
export UV_PUBLISH_TOKEN=pypi-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
uv publish
```

Con twine:

```bash
# ~/.pypirc deve contenere username = __token__ e password = pypi-XXX
twine upload dist/*
```

---

## 4. Tema CoreUI (`django-agesci-campania-coreui-theme`)

Il repository contiene un secondo pacchetto, in `coreui/`. Lo stesso
`publish.yml` lo pubblica quando il **tag della release** inizia con
`coreui-v`; i tag `vX.Y.Z` pubblicano invece il tema Bootstrap.

Configurazione iniziale (una volta sola): su PyPI aggiungi un **pending
publisher** per il progetto `django-agesci-campania-coreui-theme` con gli
stessi valori della sezione 1b (owner `AGESCI-Campania`, repository
`django-agesci-campania-theme`, workflow `publish.yml`, environment `pypi`).

Rilascio:

```bash
# 1. versione in coreui/pyproject.toml; se il tema CoreUI richiede
#    novità del tema base, aggiorna anche il vincolo
#    "django-agesci-campania-theme>=X.Y.Z" e rilascia PRIMA il tema base
npm run build:css
git commit -am "coreui vA.B.C"
git tag coreui-vA.B.C && git push origin main coreui-vA.B.C
gh release create coreui-vA.B.C --title "coreui-vA.B.C" --generate-notes
```

Build locale: `uv build --package django-agesci-campania-coreui-theme`.

---

## 5. Pacchetto npm (`@agesci-campania/theme`)

Gli stili del tema Bootstrap escono anche su npm, con la stessa versione (`3.0.0a11` diventa `3.0.0-alpha.11`). `npm run build:npm`
li prepara in `build/npm/` dai file di `agesci_theme/static/`: non c'è una versione da aggiornare a mano. Ai tag `vX.Y.Z` li pubblica
il job `publish-npm` di `publish.yml`; i tag `coreui-v…` non lo fanno partire.

Configurazione iniziale, una volta sola e **in quest'ordine**:

1. **Account** su <https://www.npmjs.com/signup>, con la verifica in due passaggi attiva (**Account → Two-Factor Authentication**).
2. **Organizzazione**: immagine del profilo → **Add an Organization**, nome `agesci-campania`, piano gratuito
   **Unlimited public packages**. Conviene invitare un secondo proprietario.
3. **Prima pubblicazione a mano**, dal commit da pubblicare: npm collega GitHub solo a un pacchetto che esiste già.

   ```bash
   npm login
   npm run build:npm
   npm publish ./build/npm --dry-run   # elenca i file senza pubblicare
   npm publish ./build/npm             # il ./ iniziale serve
   ```

   Via SSH il comando mostra un indirizzo da aprire nel browser del proprio computer: il terminale prosegue da solo dopo la
   conferma. Per qualche minuto npm può mostrare solo un segnaposto `0.0.0-stage`: non ripubblicare.

   *Passi 1-3 fatti il 2027-01-01 con la `3.0.0-alpha.11`.*
4. **Ambiente `npm` su GitHub**: **Settings → Environments → New environment**.
5. **Trusted Publisher**, nella pagina del pacchetto su npm: **Settings → Trusted publishing → GitHub Actions**.

   | Campo | Valore |
   |---|---|
   | Organization or user | `AGESCI-Campania` |
   | Repository | `django-agesci-campania-theme` |
   | Workflow filename | `publish.yml` |
   | Environment name | `npm` |
   | Allowed actions | spuntare anche `npm publish` |

   **Scade dopo 2 giorni** se nel frattempo non pubblica nulla: farlo poco prima di una release.
6. Dopo la prima release riuscita: **Settings → Publishing access → Require two-factor authentication and disallow tokens**.

Finché Bootstrap 6 è in alpha le pre-release escono con il tag `latest` (`publishConfig` in `npm/package.json`), perché non c'è una
versione stabile. Dopo la 3.0.0 le pre-release successive dovranno usare `next`.

---

## Checklist rilascio

- [ ] Versione aggiornata in `pyproject.toml` e nel badge `README.md`
- [ ] CSS rigenerato con `npm run build:css` e committato
- [ ] Istruzioni AI allineate: `docs/assistenti-ai.md` e `skills/django-agesci-theme/SKILL.md` (a ogni bump di Bootstrap 6 o cambio di blocchi/tag)
- [ ] Commit pushato su `main`
- [ ] Tag `vX.Y.Z` pushato su GitHub
- [ ] Release GitHub creata → il workflow pubblica automaticamente su PyPI
- [ ] Verificare lo stato del workflow in **Actions → publish** (PyPI e npm)
