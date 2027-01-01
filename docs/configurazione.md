# Configurazione

Tutte le impostazioni del tema sono opzionali e si definiscono in `settings.py`
con il prefisso `AGESCI_THEME_`. Se omesse vengono usati i valori predefiniti
(quelli dell'AGESCI Campania).

---

## Riferimento completo

### `AGESCI_THEME_BRANCA`

**Tipo:** `str` — **Default:** `"generico"`

Determina il colore primario dell'intera applicazione. Il valore viene scritto
nell'attributo `data-branca` del tag `<html>` e rimappato via CSS custom
properties senza nessun ricompilo.

| Valore | Colore | Ambito |
|---|---|---|
| `"generico"` | Azzurro `#6689CC` | Default / ufficio / zone |
| `"capi"` | Viola `#7A1E99` | Capi / Comunità Capi |
| `"lc"` | Giallo `#F9D616` | Branca Lupetti/Coccinelle |
| `"eg"` | Verde `#3D8E33` | Branca Esploratori/Guide |
| `"rs"` | Rosso `#EF3340` | Branca Rover/Scolte |
| `"viola"` | Viola `#7A1E99` | Alias esplicito di `"capi"` |
| `"generico2"` | Viola indaco `#462D7B` | Variante "Generico 2" (non da manuale) |

Un valore non riconosciuto ricade silenziosamente su `"generico"`.

```python
AGESCI_THEME_BRANCA = "eg"
```

---

### `AGESCI_THEME_NOME`

**Tipo:** `str` — **Default:** `"AGESCI Campania"`

Nome mostrato nella navbar, nel footer e nel tag `<title>` quando non viene
sovrascritto dal blocco `{% block title %}`.

```python
AGESCI_THEME_NOME = "Zona Vesuvio"
```

---

### `AGESCI_THEME_SOTTOTITOLO`

**Tipo:** `str` — **Default:** `""` (nessun sottotitolo) — dalla 3.0.0a11 (CoreUI 0.2.0a10)

Riga piccola sotto il nome, nella barra superiore: dice a cosa serve l'app.

```python
AGESCI_THEME_SOTTOTITOLO = "La piattaforma amministrativa di AGESCI Regione Campania"
```

Ha il colore del testo della barra (`--ag-on-primary`), quindi si legge con tutte le branche. Si vede da 768px in su; sugli
schermi più stretti non compare. Sta su una riga sola e, se è troppo lungo, finisce con i puntini: meglio restare sotto i 60 caratteri.
In CoreUI sta nella barra laterale, sotto il nome, da 992px in su e va a capo.

Chi sostituisce il blocco `header` può includere logo, nome e sottotitolo: vedi
[Header personalizzato](layout.md#header-personalizzato).

---

### `AGESCI_THEME_NAVBAR_TESTO_SCURO`

**Tipo:** `bool` — **Default:** `False`

Forza i link della navbar su testo scuro anziché bianco. Utile quando la
branca ha un colore primario chiaro (es. `lc` = giallo): il testo bianco
risulterebbe illeggibile.

```python
AGESCI_THEME_NAVBAR_TESTO_SCURO = True   # consigliato per branca "lc"
```

Internamente aggiunge la classe `.ag-navbar--testo-scuro` alla navbar, che
sovrascrive le variabili `--bs-navbar-*` dei link via CSS.

---

### `AGESCI_THEME_LOGO`

**Tipo:** `str` (path relativo a `STATIC`) — **Default:** logo AGESCI Campania

Logo principale (usato eventualmente nel footer o in pagine custom).

```python
AGESCI_THEME_LOGO = "mia_app/img/logo_zona.svg"
```

---

### `AGESCI_THEME_LOGO_NAVBAR`

**Tipo:** `str` (path relativo a `STATIC`) — **Default:** emblema Campania (bianco SVG)

Logo visualizzato nella navbar accanto al nome. L'immagine viene ridimensionata
a 40 px di altezza.

```python
AGESCI_THEME_LOGO_NAVBAR = "mia_app/img/logo_navbar.svg"
```

---

### `AGESCI_THEME_EMBLEMA`

**Tipo:** `str` (path relativo a `STATIC`) — **Default:** emblema Campania PNG

Emblema usato nel footer e nelle view che lo richiamano esplicitamente.

```python
AGESCI_THEME_EMBLEMA = "mia_app/img/emblema_zona.png"
```

---

### `AGESCI_THEME_FAVICON_32` / `AGESCI_THEME_FAVICON_16`

**Tipo:** `str` (path relativo a `STATIC`) — **Default:** favicon AGESCI Campania

Favicon PNG nelle due dimensioni standard (32×32 e 16×16 pixel).

```python
AGESCI_THEME_FAVICON_32 = "mia_app/img/favicon32.png"
AGESCI_THEME_FAVICON_16 = "mia_app/img/favicon16.png"
```

---

### `FORM_RENDERER`

**Tipo:** `str` — **Default:** non impostato (renderer standard di Django)

Non è una setting `AGESCI_THEME_*`: è la setting Django standard per il
renderer dei widget di form. Attivarla applica lo styling Bootstrap 6 (classi
`form-control`/`check`/`radio`/`is-invalid`, `.form-field`, toggle mostra/nascondi password,
errori come `invalid-feedback`) a **tutti** i form Django del progetto,
inclusi quelli di django-allauth.

```python
FORM_RENDERER = "agesci_theme.forms.AgesciFormRenderer"
```

Vedi [Form e validazione](forms.md) per i dettagli (perché è opt-in, cosa
cambia visivamente, e come estendere ulteriormente gli override).

---

### `AGESCI_THEME_HEADER_NAV_OVERFLOW`

**Tipo:** `bool` — **Default:** `False`

Attiva il *nav overflow* di Bootstrap 6 sulla nav dell'header (blocco `header_nav`, da 1024px). Le voci
che non entrano nella barra finiscono nel menu «Altro» invece di andare a capo. Il calcolo segue lo
spazio disponibile, non la larghezza dello schermo.

```python
AGESCI_THEME_HEADER_NAV_OVERFLOW = True
```

Le voci della `header_nav` devono essere `<li class="nav-item">`: Bootstrap 6 conta solo quelle.
Un semplice `<li>` resta sempre visibile e non finisce mai nel menu.

```django
{% block header_nav %}
  <li class="nav-item"><a href="{% url 'home' %}" class="nav-link">Home</a></li>
{% endblock %}
```

---

### `AGESCI_THEME_AVVISO_BROWSER`

**Tipo:** `bool` o `str` — **Default:** `True`

Mostra un avviso in cima alla pagina nei browser che non supportano le funzionalità di base di Bootstrap 6
(`light-dark()`, `oklch()`, `color-mix()`, `:has()`, `@layer`, container query, `<dialog>`, moduli JS).
Controlla le **funzionalità**, non la versione: un browser sotto i minimi ufficiali ma funzionante non lo vede.

```python
AGESCI_THEME_AVVISO_BROWSER = "Per usare il portale aggiorna il browser."  # testo proprio
AGESCI_THEME_AVVISO_BROWSER = False                                         # nessun avviso
```

È solo un avviso, non un fallback a Bootstrap 5: vedi
[Browser vecchi: restare sulla 2.7](migrazione-bootstrap-6.md#browser-vecchi-restare-sulla-2-7). Non c'è nel tema CoreUI.

---

## Nessuna richiesta a servizi esterni

Dalla 3.0.0a10 (CoreUI 0.2.0a9) Bootstrap, CoreUI, Masonry e i font Montserrat e Open Sans sono **file statici dei pacchetti**: le
pagine del tema non contattano CDN né Google Fonts, che quindi non ricevono l'indirizzo IP di chi visita. Non c'è nulla da
impostare: basta `collectstatic`, come per il resto del tema.

Con una Content Security Policy il tema ha bisogno solo di:

```
default-src 'self'; img-src 'self' data:
```

`data:` serve alle icone SVG scritte dentro il CSS di Bootstrap e CoreUI (spunte, frecce, pulsante di chiusura). Non servono
`'unsafe-inline'` né domini esterni per script, stili e font. Aggiungi solo quello che usa la tua app.

I font comprendono gli alfabeti latini (`latin` e `latin-ext`); per gli altri, per esempio il cirillico, il browser usa un font di sistema.

Le licenze (MIT e OFL 1.1) sono nei file `LICENZE.txt` accanto alle librerie, in `static/agesci_theme/vendor/` e
`static/agesci_coreui/vendor/`.

---

## Variabili esposte ai template

Il context processor `agesci_theme.context_processors.agesci_theme` rende
disponibili queste variabili in **ogni template** (nomi in minuscolo):

| Variabile di template | Corrisponde a |
|---|---|
| `agesci_theme_branca` | `AGESCI_THEME_BRANCA` |
| `agesci_theme_nome` | `AGESCI_THEME_NOME` |
| `agesci_theme_sottotitolo` | `AGESCI_THEME_SOTTOTITOLO` |
| `agesci_theme_logo` | `AGESCI_THEME_LOGO` |
| `agesci_theme_logo_navbar` | `AGESCI_THEME_LOGO_NAVBAR` |
| `agesci_theme_emblema` | `AGESCI_THEME_EMBLEMA` |
| `agesci_theme_favicon_32` | `AGESCI_THEME_FAVICON_32` |
| `agesci_theme_favicon_16` | `AGESCI_THEME_FAVICON_16` |
| `agesci_theme_navbar_testo_scuro` | `AGESCI_THEME_NAVBAR_TESTO_SCURO` |
| `agesci_theme_header_nav_overflow` | `AGESCI_THEME_HEADER_NAV_OVERFLOW` |
| `agesci_theme_avviso_browser` | `AGESCI_THEME_AVVISO_BROWSER` |

---

## Esempio completo

```python
# settings.py — sezione tema

AGESCI_THEME_BRANCA              = "eg"
AGESCI_THEME_NOME                = "Zona Partenio"
AGESCI_THEME_SOTTOTITOLO         = "Calendario e attività della Zona"
AGESCI_THEME_NAVBAR_TESTO_SCURO  = False
AGESCI_THEME_LOGO_NAVBAR         = "zona/img/logo_navbar.svg"
AGESCI_THEME_EMBLEMA             = "zona/img/emblema_zona.png"
AGESCI_THEME_FAVICON_32          = "zona/img/favicon32.png"
AGESCI_THEME_FAVICON_16          = "zona/img/favicon16.png"
```
