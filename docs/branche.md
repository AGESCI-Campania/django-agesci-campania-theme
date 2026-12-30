# Sistema delle branche

## Come funziona

Il tema supporta cinque branche/ambiti, ciascuno con il proprio colore primario
tratto dal *Manuale Immagine Coordinata AGESCI 2011*. Il meccanismo funziona
interamente via **CSS custom properties**: nessun file Sass va ricompilato per
cambiare branca.

Il flusso è:

1. `settings.py` definisce `AGESCI_THEME_BRANCA = "eg"`.
2. Il context processor lo espone come variabile `agesci_theme_branca`.
3. `base.html` scrive `<html data-branca="eg">`.
4. `_branche.scss` ha generato (a build time) un blocco CSS per ogni valore:
   ```css
   [data-branca="eg"] {
     --ag-primary: #3D8E33;
     --ag-primary-hover: #2e6c26;
     /* ... */
   }
   ```
5. Tutti i componenti Bootstrap (pulsanti `btn-solid theme-primary`, link, badge,
   focus ring…) derivano il colore primario dai token `--bs-primary-*` di
   Bootstrap 6, che `_branche.scss` genera per ogni branca a partire dallo
   stesso colore.

---

## Tabella branche

| `data-branca` | Colore | Pantone | HEX | Uso |
|---|---|---|---|---|
| `generico` | Azzurro | 279C | `#6689CC` | Default, uffici, zone |
| `capi` | Viola | 527C | `#7A1E99` | Capi / Comunità Capi |
| `lc` | Giallo | 109C | `#F9D616` | Lupetti / Coccinelle |
| `eg` | Verde | 363C | `#3D8E33` | Esploratori / Guide |
| `rs` | Rosso | 032C | `#EF3340` | Rover / Scolte |
| `viola` | Viola | 527C | `#7A1E99` | Alias di `capi` |
| `generico2` | Viola indaco | — | `#462D7B` | Variante "Generico 2" (non da manuale) |

---

## Variabili CSS generate

Per ogni branca `_branche.scss` genera queste custom properties:

| Variabile | Descrizione |
|---|---|
| `--ag-primary` | Colore primario ufficiale della branca: bordi, icone, decorazioni |
| `--ag-primary-solid` | Fondo pieno sotto un testo (`--ag-on-primary`): il primario scurito quanto basta per il contrasto (uguale per `capi`, `viola`, `lc`, `generico2`) |
| `--ag-primary-hover` | `--ag-primary-solid` più scuro per hover (`-8% lightness`) |
| `--ag-primary-active` | Versione ancora più scura per stato active (`-14%`) |
| `--ag-primary-subtle` | Versione molto chiara per sfondi (`+42%`) |
| `--ag-on-primary` | Colore del testo su `--ag-primary-solid`: bianco, nero per `lc` |
| `--ag-logo-filter` | Filtro del logo predefinito sul primario: `none`, `brightness(0)` (nero) per `lc` |
| `--ag-on-primary-subtle` | Colore del testo su `--ag-primary-subtle` e sul bianco: il primario scurito, a parità di tinta, fino ad almeno 4,5:1 (WCAG AA) |
| `--ag-primary-chiaro` | Il primario schiarito fino a 4,5:1 sui fondi scuri: testo dentro `data-bs-theme="dark"` |
| `--bs-primary-base`, `--bs-primary-bg` | Token Bootstrap 6 = `--ag-primary-solid` (bottoni solid, controlli) |
| `--bs-primary-fg`, `--bs-link-color` | Testo e link = `--ag-on-primary-subtle` |
| `--bs-primary-fg-emphasis` | Come `--bs-primary-fg`, più scuro (`-6%`), per testo enfatizzato |
| `--bs-primary-bg-subtle`, `--bs-primary-bg-muted` | Sfondi chiari (`+42%`; il secondo con il 12% di primario sopra) per alert, list group, chip |
| `--bs-primary-border` | Bordo chiaro (`+18%`) |
| `--bs-primary-focus-ring` | Focus ring (primario al 50% su bianco) |
| `--bs-primary-contrast` | Testo sul primario (come `--ag-on-primary`) |

I link (`--bs-link-color`) e il focus ring leggono direttamente questi token.
Bootstrap 6 non ha più le varianti `-rgb` (`--bs-primary-rgb`): per le
trasparenze usa `color-mix(in srgb, var(--ag-primary) 12%, transparent)`.

---

## Usare `--ag-primary` nei componenti custom

Nei tuoi SCSS o CSS inline usa sempre le variabili del tema invece di colori
hardcoded: in questo modo il componente risponde automaticamente alla branca.

```css
/* Nel tuo CSS custom */
.mio-componente {
  background-color: var(--ag-primary-solid);
  color: var(--ag-on-primary);
  border: 2px solid var(--ag-primary-hover);
}

.mio-componente:hover {
  background-color: var(--ag-primary-hover);
}

.mio-pannello {
  background-color: var(--ag-primary-subtle);
  border-left: 4px solid var(--ag-primary);
}

.mio-pannello a {
  color: var(--ag-on-primary-subtle);
}
```

Su `--ag-primary-subtle` il testo colorato usa `--ag-on-primary-subtle`, mai
`--ag-primary`: il primario sul suo sfondo chiaro non raggiunge 4,5:1 in quasi
nessuna branca. Per `lc` il risultato è un marrone oliva: un giallo leggibile sul
chiaro non esiste.

---

## Navbar con branca a colore chiaro

Per la branca `lc` (giallo) il testo sul primario è nero, calcolato da solo
(`--ag-on-primary`), e il logo predefinito diventa nero (`--ag-logo-filter`). Un
logo impostato con `AGESCI_THEME_LOGO_NAVBAR` non viene ricolorato: per `lc` scegline uno scuro.

Per forzare toni scuri nella vecchia navbar resta disponibile:

```python
AGESCI_THEME_NAVBAR_TESTO_SCURO = True
```

Questo aggiunge la classe `.ag-navbar--testo-scuro` alla navbar
(`partials/navbar.html`; in Bootstrap 6 `.text-dark` non esiste più), che
sovrascrive le variabili `--bs-navbar-*` con toni scuri.

---

## Aggiungere una nuova branca

Se in futuro servisse una nuova branca, occorre intervenire in **quattro punti**
(più la ricompilazione del CSS):

1. **`_branche.scss`** — aggiungi una voce alla mappa `$branche`:
   ```scss
   $branche: (
     // ... branche esistenti ...
     "nuova": p.$agesci-nuovo-colore,
   );
   ```

2. **`context_processors.py`** — aggiungi alla costante `BRANCHE_VALIDE`:
   ```python
   BRANCHE_VALIDE = {"generico", "capi", "lc", "eg", "rs", "viola", "nuova"}
   ```

3. **`templatetags/agesci_tags.py`** — aggiungi alla mappa `_BRANCA_BG`:
   ```python
   _BRANCA_BG = {
       # ... voci esistenti ...
       "nuova": "bg-ag-nuovo-colore",
   }
   ```

4. Aggiungi la classe utility in `_bootstrap-overrides.scss`:
   ```text
   .bg-ag-nuovo-colore { background-color: p.$agesci-nuovo-colore !important; color: ...; }
   ```

5. Esegui `npm run build:css` e committa i CSS compilati.
