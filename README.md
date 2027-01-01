# django-agesci-theme

[![build](https://github.com/AGESCI-Campania/django-agesci-campania-theme/actions/workflows/build.yml/badge.svg)](https://github.com/AGESCI-Campania/django-agesci-campania-theme/actions/workflows/build.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/AGESCI-Campania/django-agesci-campania-theme/blob/main/LICENSE)
[![Python](https://img.shields.io/badge/python-3.14%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-6.0%2B-092E20.svg?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-6.0%20alpha-7952B3.svg?logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![uv](https://img.shields.io/badge/packaged%20with-uv-DE5FE9.svg?logo=uv&logoColor=white)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Version](https://img.shields.io/badge/version-3.0.0a11-informational.svg)](https://github.com/AGESCI-Campania/django-agesci-campania-theme/blob/main/pyproject.toml)

Tema **Bootstrap 6** riusabile per le applicazioni **Django** dell'**AGESCI Campania**.

> **Pre-release 3.0.0a11** — Bootstrap 6 è in alpha (`6.0.0-alpha.2`); installa con
> `uv add --prerelease allow django-agesci-campania-theme`. Arrivi dalla 2.x? Leggi la
> [guida alla migrazione](https://django-agesci-campania-theme.readthedocs.io/it/latest/migrazione-bootstrap-6.html) (browser minimi: Chrome/Edge 138,
> Firefox 147, Safari 26; per browser più vecchi resta sulla 2.7: `"django-agesci-campania-theme>=2.7,<3"`). Il pacchetto CoreUI resta su Bootstrap 5/CoreUI 5.

🔗 **[Demo online](https://agesci-campania.github.io/django-agesci-campania-theme/)**: [tema Bootstrap](https://agesci-campania.github.io/django-agesci-campania-theme/bootstrap/) ·
[tema CoreUI](https://agesci-campania.github.io/django-agesci-campania-theme/coreui/), aggiornata a ogni modifica di `main`.

> 🤖 **Scrivi codice con un assistente AI?** Bootstrap 6 è in alpha e gli assistenti lo confondono con il 5:
> installa la skill nel tuo progetto con `npx skills add AGESCI-Campania/django-agesci-campania-theme`,
> oppure dai loro [`llms.txt`](https://django-agesci-campania-theme.readthedocs.io/it/latest/llms.txt) /
> [`llms-full.txt`](https://django-agesci-campania-theme.readthedocs.io/it/latest/llms-full.txt).
> Le regole da rispettare sono in [Usare il tema con un assistente AI](https://django-agesci-campania-theme.readthedocs.io/it/latest/assistenti-ai.html).

Fornisce un `base.html` pronto all'uso con **header a due barre** (barra brand
+ barra ricerca/azioni), **sidebar collapsible**, footer ridisegnato e una
libreria di **componenti opzionali** (`ag_hero`, `ag_feature_grid`,
`ag_jumbotron` e altri 9). Include anche, opzionalmente, styling **Bootstrap 6
per i form Django** (`is-invalid`/`invalid-feedback`, toggle mostra/nascondi
password) e per le pagine di **django-allauth**. Tutto brandizzato con la
palette ufficiale del *Manuale Immagine Coordinata AGESCI 2011* e con la
**personalizzazione per branca** tramite un singolo parametro.

| Ambito | Colore dominante | `data-branca` |
|---|---|---|
| Generico (default) | Blu/Azzurro | `generico` |
| Capi / Comunità Capi | Viola | `capi` |
| Lupetti/Coccinelle (L/C) | Giallo | `lc` |
| Esploratori/Guide (E/G) | Verde | `eg` |
| Rover/Scolte (R/S) | Rosso | `rs` |
| Generico 2 | Viola indaco | `generico2` |

Il colore viene applicato rimappando le *CSS custom properties* di Bootstrap, in
funzione dell'attributo `data-branca` sul tag `<html>`. Nessun ricompilo
necessario: basta cambiare una setting.

---

## Variante CoreUI

Nello stesso repository, e distribuito come pacchetto PyPI separato,
c'è anche [**`django-agesci-campania-coreui-theme`**](https://pypi.org/project/django-agesci-campania-coreui-theme/)
(cartella [`coreui/`](https://github.com/AGESCI-Campania/django-agesci-campania-theme/tree/main/coreui)): estende questo tema con il layout nativo
**CoreUI 5** (sidebar fissa + header sticky, invece dell'header a due barre
di Bootstrap) e i componenti free di CoreUI (`ag_callout`, `ag_avatar`,
`ag_chip`, `ag_nav_item`, `ag_nav_title`, chip-input `InputChip`/`CampoChip`),
riusando palette, colore per branca, `AgesciFormRenderer` e override
allauth di questo pacchetto.

```bash
uv add django-agesci-campania-coreui-theme
```

```django
{# templates/base.html del progetto #}
{% extends "agesci_coreui/base.html" %}
```

Guida completa, installazione ed elenco componenti nella
[documentazione — Tema CoreUI](https://django-agesci-campania-theme.readthedocs.io/it/latest/coreui.html)
e nel [README del pacchetto](https://github.com/AGESCI-Campania/django-agesci-campania-theme/blob/main/coreui/README.md).

## Installazione

Il pacchetto è disponibile su [PyPI](https://pypi.org/project/django-agesci-campania-theme/).

### Con uv (consigliato)

```bash
uv add django-agesci-campania-theme
```

### Con pip

```bash
pip install django-agesci-campania-theme
```

### Da GitHub (ultima versione non rilasciata)

```bash
uv add "git+https://github.com/AGESCI-Campania/django-agesci-campania-theme.git"
pip install "git+https://github.com/AGESCI-Campania/django-agesci-campania-theme.git"
```

## Configurazione

In `settings.py`:

```python
INSTALLED_APPS = [
    # ...
    "agesci_theme",
]

TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": True,
    "OPTIONS": {
        "context_processors": [
            # ... quelli di default ...
            "agesci_theme.context_processors.agesci_theme",
        ],
    },
}]

# --- Personalizzazione tema (tutte opzionali) ---
AGESCI_THEME_BRANCA = "generico"      # generico | capi | lc | eg | rs | viola | generico2
AGESCI_THEME_NOME = "Zona Vesuvio"     # mostrato in navbar/footer/title
# Navbar con testo scuro: utile per branca chiara (es. lc = giallo)
AGESCI_THEME_NAVBAR_TESTO_SCURO = False
AGESCI_THEME_SOTTOTITOLO = ""  # riga piccola sotto il nome nella testata

# Loghi/favicon personalizzati (path relativi a STATIC).
# Se omessi usano gli asset AGESCI Campania inclusi nel pacchetto.
# AGESCI_THEME_LOGO_NAVBAR = "mia_app/img/logo_zona.svg"
# AGESCI_THEME_FAVICON_32 = "mia_app/img/favicon32.png"
```

Assicurati di avere lo static configurato:

```python
STATIC_URL = "static/"
# in produzione:  python manage.py collectstatic
```

## Uso nei template

```django
{% extends "agesci_theme/base.html" %}
{% load agesci_tags %}
{% load agesci_components %}

{% block title %}Home — {{ agesci_theme_nome }}{% endblock %}

{# Nav desktop: icona sopra + etichetta sotto #}
{% block header_nav %}
  <li class="nav-item">
    <a href="/" class="nav-link active">
      <span class="ag-nav-icon">
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" fill="currentColor" viewBox="0 0 16 16">
          <path d="M8.354 1.146a.5.5 0 0 0-.708 0l-6 6A.5.5 0 0 0 1.5 7.5v7a.5.5 0 0 0 .5.5h4.5v-5h3v5H14a.5.5 0 0 0 .5-.5v-7a.5.5 0 0 0-.146-.354z"/>
        </svg>
      </span>
      Home
    </a>
  </li>
{% endblock %}

{# Nav mobile (drawer) #}
{% block offcanvas_nav %}
  <li><a href="/" class="nav-link active">Home</a></li>
{% endblock %}

{% block content %}
  {% ag_hero title="Benvenuti!" subtitle="Il tema AGESCI è operativo."
             cta_text="Scopri di più" cta_url="/chi-siamo/" %}

  <button class="btn-solid theme-primary">Pulsante in colore branca</button>

  {# Emblema di una Zona Campania #}
  {% emblema_zona "vesuvio" css_class="img-fluid" %}

  {# Badge che segue il colore della branca corrente #}
  <span class="badge {% branca_bg %}">Branca</span>
{% endblock %}
```

### Blocchi disponibili in `base.html`

| Blocco | Posizione |
|---|---|
| `title` | `<title>` della pagina |
| `extra_head` | fine `<head>` |
| `bootstrap_css` / `bootstrap_js` | tag `<link>` / `<script type="module">` di Bootstrap 6 (altra versione o altro indirizzo) |
| `browser_warning` | avviso nei browser non compatibili con Bootstrap 6 |
| `header` | intera testata (sostituzione completa) |
| `brand_url` | URL brand nella barra superiore |
| `brand_text` | testo brand nella barra superiore |
| `header_nav` | nav desktop con icone (solo ≥ lg) |
| `offcanvas_nav` | nav mobile nel drawer |
| `header_search` | campo ricerca in barra inferiore |
| `header_actions` | pulsanti azione in barra inferiore |
| `sidebar` | sidebar collapsible (vuota = assente) |
| `sidebar_items` | voci `<li>` della sidebar |
| `sidebar_user` | menu utente in fondo alla sidebar (default: `request.user` se autenticato) |
| `main_class` | classi CSS del `<main>` (default: `container py-7`) |
| `messages` | messaggi Django (alert Bootstrap) |
| `content` | **contenuto principale** |
| `footer` | footer (sostituzione completa) |
| `footer_brand_text` | testo sotto il logo nel footer |
| `footer_col1_title` / `footer_col2_title` | titoli colonne link |
| `footer_col1_links` / `footer_col2_links` | voci `<li>` colonne link |
| `footer_text` | testo centrale footer (compat. v1) |
| `footer_copyright` | riga copyright |
| `footer_links` | link legali (privacy, ecc.) |
| `extra_js` | script prima di `</body>` |

### Layout applicazione (viewport fisso)

Da ≥ 1024 px il `base.html` applica `body { height: 100vh; overflow: hidden }` e
`.ag-scroll-area { min-height: 0; overflow-y: auto }` tramite il CSS del tema.
Il risultato è un layout a **viewport fisso**: header e sidebar fissi; solo
`.ag-scroll-area` (che contiene `<main>` + `<footer>` come fratelli) scorre.
Il footer occupa tutta la larghezza dell'area (viewport − sidebar),
indipendentemente dal `max-width` del `.container` di `<main>`.
Su mobile/tablet (< 1024 px) il layout torna al flusso normale.

### Breadcrumb

Passa `breadcrumb_items` dal contesto della view: la breadcrumb compare
automaticamente nella barra inferiore dell'header al posto di ricerca/azioni.

```python
# views.py
def my_view(request):
    return render(request, "mia_app/pagina.html", {
        "breadcrumb_items": [
            {"label": "Home",     "url": "/"},
            {"label": "Sezione",  "url": "/sezione/"},
            {"label": "Pagina corrente"},   # ultimo: active, senza url
        ]
    })
```

In alternativa usa `{% ag_breadcrumb items=breadcrumb_items %}` nel blocco `content`.

### Icone Bootstrap (opzionale)

Supporto tramite [`django-bootstrap-icons`](https://pypi.org/project/django-bootstrap-icons/).
Installazione con l'extra `icons`:

```bash
uv add "django-agesci-campania-theme[icons]"
# oppure
pip install "django-agesci-campania-theme[icons]"
```

Aggiungi in `settings.py`:

```python
INSTALLED_APPS = [..., "agesci_theme", "django_bootstrap_icons"]

# Consigliato: abilita la cache per non scaricare gli SVG a ogni richiesta
BS_ICONS_CACHE = BASE_DIR / ".bs-icons-cache"
```

Uso nei template:

```django
{% load bootstrap_icons %}
{% bs_icon "house" %}
{% bs_icon "calendar-event" size="1.5em" %}
```

### Form Bootstrap 6, validazione e django-allauth (opzionale)

Il tema include, senza dipendenze aggiuntive, styling Bootstrap 6 per i form
Django (`form-control`/`is-invalid`, errori come `invalid-feedback`, toggle
mostra/nascondi password) e override per le pagine di
[django-allauth](https://docs.allauth.org/). Va attivato esplicitamente:

```python
# settings.py
FORM_RENDERER = "agesci_theme.forms.AgesciFormRenderer"
```

Vale per tutti i form Django del progetto, non solo per allauth. Se usi
allauth, assicurati che `"agesci_theme"` preceda le sue app in
`INSTALLED_APPS`. Dettagli completi, incluse le insidie non ovvie (perché
`<div class="mb-3">` e non `<p>`, perché `.invalid-feedback` è sempre
visibile) nella [documentazione — Form e validazione](https://django-agesci-campania-theme.readthedocs.io/it/latest/forms.html)
e [Integrazione con django-allauth](https://django-agesci-campania-theme.readthedocs.io/it/latest/allauth.html).

Extra opzionale, solo per documentazione/test (testato con `65.19.1`):

```bash
uv add "django-agesci-campania-theme[allauth]"
```

### Template tag

**`{% load agesci_tags %}`**

- `{% emblema_zona "napoli" css_class="..." alt="..." %}` — `<img>` dell'emblema di Zona.
- `{% zone_disponibili %}` — lista delle chiavi di zona.
- `{% branca_bg %}` — classe CSS di sfondo nel colore della branca corrente.

Zone disponibili: `caserta, faito, felix, hirpinia, liternum, napoli,
poseidonia, salerno, samnium, vesuvio, volturno`.

**`{% load agesci_components %}`**

18 componenti UI opzionali: `{% ag_hero %}`, `{% ag_feature_card %}`,
`{% ag_feature_grid %}`, `{% ag_jumbotron %}`, `{% ag_badge %}`,
`{% ag_button %}`, `{% ag_breadcrumb %}`, `{% ag_dropdown %}`,
`{% ag_list_group %}`, `{% ag_modal_trigger %}`, `{% ag_masonry_grid %}`,
`{% ag_password_field %}`, `{% ag_multiselect_dropdown %}` e, nuovi di
Bootstrap 6, `{% ag_accordion %}`, `{% ag_avatar %}`, `{% ag_chip %}`,
`{% ag_stepper %}`, `{% ag_carousel %}`.

Per i controlli nuovi dei form di Bootstrap 6 (datepicker, OTP, robustezza
password, adorn, combobox, chip input, range) ci sono widget Django in
`agesci_theme.forms`: vedi [Form e validazione](https://django-agesci-campania-theme.readthedocs.io/it/latest/forms.html#widget-dei-componenti-form-di-bootstrap-6).

I template sono in `agesci_theme/components/` e sono sovrascrivibili.
Vedi la [documentazione completa](https://django-agesci-campania-theme.readthedocs.io/).

Il tema espone anche il widget di form `SelectMultiploADiscesa`
(`agesci_theme.forms`): tendina Bootstrap chiusa con checkbox multiple,
utilizzabile su qualsiasi `MultipleChoiceField` senza richiedere
`FORM_RENDERER`. Vedi [Form e validazione](https://django-agesci-campania-theme.readthedocs.io/it/latest/forms.html).

## Classi utility palette

`bg-ag-viola`, `bg-ag-azzurro`, `bg-ag-giallo-lc`, `bg-ag-verde-eg`,
`bg-ag-rosso-rs`, `bg-ag-giallo-oro`, `bg-ag-generico-2` e i corrispettivi `text-ag-*`.

---

## Progetto demo

**Demo online (statica, sempre aggiornata a `main`):** <https://agesci-campania.github.io/django-agesci-campania-theme/>, con le
versioni [Bootstrap](https://agesci-campania.github.io/django-agesci-campania-theme/bootstrap/) e [CoreUI](https://agesci-campania.github.io/django-agesci-campania-theme/coreui/). L'invio dei
form è disattivato: per la validazione lato server usa il progetto in locale.

Il repository include un progetto Django di esempio che mostra header, sidebar,
footer, componenti opzionali (`/components/`), palette, zone, validazione form
(`/form-demo/`) e pagine django-allauth (`/accounts/...`). Per avviarlo:

```bash
# 1. Clona il repository e installa le dipendenze (crea .venv automaticamente)
git clone https://github.com/AGESCI-Campania/django-agesci-campania-theme.git
cd django-agesci-campania-theme
uv sync

# 2. Crea il database e avvia il server
uv run python example_project/manage.py migrate
uv run python example_project/manage.py runserver
```

Apri `http://127.0.0.1:8000/` nel browser.

Il demo include un **selettore di branca** nella barra dell'header: il menu
permette di passare in tempo reale tra `generico`, `capi`, `lc`, `eg`, `rs`,
`viola` e `generico2` senza ricaricare la pagina, con la scelta persistita in
`localStorage`.

---

## Sviluppo del tema (modificare i colori/SCSS)

Il CSS compilato è già committato, quindi **chi installa il pacchetto non ha
bisogno di Sass**. Serve solo se vuoi modificare lo SCSS.

```bash
npm install
npm run build:css      # rigenera agesci.css e agesci.min.css
npm run watch:css      # ricompila live durante lo sviluppo
```

I sorgenti sono in `agesci_theme/static/agesci_theme/scss/`:
`_palette.scss`, `_branche.scss`, `_bootstrap-overrides.scss`,
`_header.scss`, `_sidebar.scss`, `_footer.scss`, `_components.scss`.

## Palette ufficiale

Estratta dal *Manuale Immagine Coordinata AGESCI 2011*, sez. 7.

| Colore | Pantone | HEX |
|---|---|---|
| Viola | 527C | `#7A1E99` |
| Viola scuro | 072C | `#622599` |
| Giallo oro | 123C | `#FFCC1E` |
| Azzurro | 279C | `#6689CC` |
| Giallo L/C | 109C | `#F9D616` |
| Verde E/G | 363C | `#3D8E33` |
| Rosso R/S | 032C | `#EF3340` * |

\* Il manuale 2011 riporta per il 032C un RGB anomalo (refuso di stampa,
confermato): è stato adottato lo standard Pantone 032C. Vedi `_palette.scss`.

## Licenza

Codice sotto licenza MIT. Marchi, emblemi e palette AGESCI restano proprietà
dell'Associazione e sono soggetti al regolamento associativo sull'uso del marchio.
