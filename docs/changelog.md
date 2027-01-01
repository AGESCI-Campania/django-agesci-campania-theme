# Changelog

Tutte le modifiche rilevanti al progetto sono documentate in questa pagina.
Il formato segue [Keep a Changelog](https://keepachangelog.com/it/1.0.0/).

---

## npm 3.0.0-alpha.11 — 2027-01-01 (pre-release)

### Aggiunto

- **Pacchetto npm `@agesci-campania/theme`**: partial SCSS, immagini e `browser-check.js`, per le interfacce che non usano i template
  Django, per esempio in Vue ([#17](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/17)). Vedi
  [Interfacce senza template Django](npm.md). Per chi usa il pacchetto Django non cambia nulla.

---

## [3.0.0a11] e [CoreUI 0.2.0a10] — 2027-01-01 (pre-release)

### Aggiunto

- **`AGESCI_THEME_SOTTOTITOLO`**, in entrambi i temi: riga piccola sotto il nome dell'app nella barra superiore (in CoreUI nella barra
  laterale). Vuota per default: chi non la imposta non vede cambiamenti
  ([#15](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/15)).
- **`agesci_theme/partials/brand.html`**: logo, nome e sottotitolo per chi sostituisce il blocco `header`. Vedi
  [Header personalizzato](layout.md#header-personalizzato).

### Corretto

- **Pagine corte, tema Bootstrap**: il footer sta in fondo alla finestra, su computer e telefono, e non subito sotto il testo
  ([#16](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/16)). Chi l'aveva corretto nel proprio CSS può togliere
  le regole su `.ag-scroll-area`.

### Modificato

- CoreUI richiede il tema base `>=3.0.0a11`.

---

## [3.0.0a10] e [CoreUI 0.2.0a9] — 2027-01-01 (pre-release)

### Modificato

- **Font e librerie serviti dal sito**, in entrambi i temi: Bootstrap, CoreUI, Masonry, Montserrat e Open Sans sono nei pacchetti. Le
  pagine non fanno più richieste a jsDelivr e Google Fonts ([#12](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/12)).
  Vedi [Nessuna richiesta a servizi esterni](configurazione.md#nessuna-richiesta-a-servizi-esterni), anche per la CSP.
  **Cosa fare nelle app:**
  - lanciare `collectstatic`, come a ogni aggiornamento;
  - se la app usa Masonry, sostituire l'indirizzo di jsDelivr con `{% static 'agesci_theme/vendor/masonry/masonry.pkgd.min.js' %}`;
  - chi ha una copia completa di `base.html` deve sostituire i link a jsDelivr e Google Fonts;
  - si possono togliere quei domini dalla CSP e dall'informativa, se la app non li usa per altro.
- CoreUI richiede il tema base `>=3.0.0a10`.
- **Python 3.14 è il minimo** per entrambi i pacchetti (prima 3.12), come le altre piattaforme AGESCI Campania. Con Python 3.12 o
  3.13 restano installabili le versioni già pubblicate: fino alla 3.0.0a9 (CoreUI 0.2.0a8) e la serie 2.7.
- **Licenza MIT** intestata ad Andrea Bruno, come prevedono le linee guida comuni. Le condizioni d'uso non cambiano.
- Sviluppo del tema: Ruff, mypy e pytest in locale e in CI. Nessun effetto sulle app.

---

## [3.0.0a9] e [CoreUI 0.2.0a8] — 2026-12-30 (pre-release)

### Corretto

- **Pulsante primario in `ag-hero--primary` e `ag-jumbotron--primary`** (entrambi i temi, anche `cta_text` di `{% ag_hero %}` e
  `{% ag_jumbotron %}`): aveva lo stesso colore del fondo. Ora i colori sono invertiti: bianco col testo della branca, nero col testo
  giallo per L/C.
- **CoreUI, barra laterale**: lo sfondo della voce attiva e di quella col mouse sopra segue la branca (prima restava grigio).

---

## [3.0.0a8] e [CoreUI 0.2.0a7] — 2026-12-30 (pre-release)

Verifica generale della leggibilità (WCAG AA, 4,5:1) di tutti i componenti dei due temi, in tutte le branche, anche col mouse sopra,
col focus e da premuti.

### Modificato

- **Verde e rosso pieni più scuri, tema Bootstrap** (`theme-success`, `theme-danger`, `bg-success`, `bg-danger`, controlli validati):
  gradini `green-700` e `red-600` della scala di Bootstrap. Il bianco sopra ora supera 4,5:1 (prima 2,82 e 4,41).
- **`--ag-on-primary-subtle` (link e testi della branca)** un po' più scuro in alcune branche: si legge anche su righe di tabella,
  fondi `subtle` e grigi chiari.

### Aggiunto

- **`--ag-primary-chiaro`**: il primario schiarito, per i testi sui fondi scuri. Nelle parti con `data-bs-theme="dark"` (CoreUI:
  `data-coreui-theme="dark"`) testi e link del primario lo usano da soli. La pagina intera resta solo chiara.
- **CoreUI: `--ag-success-testo`**, `-info-`, `-warning-`, `-danger-`: colori di stato come testo, scuri sui fondi chiari e chiari su
  quelli scuri (`.bg-dark`, `.sidebar-dark`, `.ag-hero--dark`…).

### Corretto

- **Testi di stato, tema Bootstrap** (`fg-*`, `btn-outline`, `btn-text`, `btn-subtle`, `badge-subtle`, chip): `success`, `info` e
  `warning` più scuri.
- **Pulsanti premuti, tema Bootstrap**: il testo non si scurisce più insieme al fondo.
- **`.btn-outline.ag-btn-light` sul primario**: col mouse sopra il fondo si scurisce invece di schiarirsi.
- **Tema Bootstrap**: piede delle card `theme-*`, barra di avanzamento senza colore (L/C), nome del sito nell'header col mouse sopra
  (ora sottolineato, non più trasparente).
- **CoreUI, form**: messaggi di errore e di conferma (prima 3,68 e 3,49).
- **CoreUI, stati**: `text-*`, `link-*`, `btn-outline-*`, `btn-ghost-*`, `chip-outline`, `badge bg-*`.
- **CoreUI, primario**: `text-bg-primary`, `badge bg-primary`, `link-primary`, barra di avanzamento, `nav-underline-border`, chip e
  voci di elenco colorate.
- **CoreUI, grigi**: intestazione dei menu, `blockquote-footer`, `text-body-tertiary`.
- **Link semplici** (senza classi) su `bg-ag-*`, `ag-hero--dark` e `ag-jumbotron--primary`: seguono il colore del testo.

---

## [3.0.0a7] e [CoreUI 0.2.0a6] — 2026-12-30 (pre-release)

### Corretto

- **Contrasto degli avvisi, tema Bootstrap** (`.alert theme-*`, quindi anche messaggi di Django, errori dei form e pagine allauth): testo
  e link usano `--bs-theme-fg-emphasis`. Con i colori di serie di Bootstrap 6 alpha `info`, `success` e `warning` stavano sotto 4,5:1.
- **Link negli avvisi, CoreUI**: hanno il colore dell'avviso, non quello della branca (sotto 4,5:1 su alcuni sfondi).
- **Messaggi di Django, CoreUI**: `error` esce come `alert-danger` e `debug` come `alert-secondary` (prima `alert-error` e
  `alert-debug`, senza stile). `MESSAGE_TAGS` non serve più; gli `extra_tags` si aggiungono come classi a parte.

---

## [3.0.0a6] e [CoreUI 0.2.0a5] — 2026-12-30 (pre-release)

Stesse correzioni nel tema e nel pacchetto CoreUI, salvo dove indicato.

### Aggiunto

- **`--ag-on-primary-subtle`**: colore del testo su `--ag-primary-subtle`, calcolato per ogni branca
  (`_contrasto.scss`) in modo da raggiungere almeno 4,5:1 (WCAG AA). Se nel tuo CSS usi `--ag-primary` come
  colore di testo su quello sfondo, passa al nuovo token.
- **`--ag-primary-solid`**: fondo pieno sotto un testo. È il colore della branca, appena più scuro per `generico`, `eg` e
  `rs`. Nel tuo CSS usalo al posto di `--ag-primary` dove sopra c'è `--ag-on-primary`. `--ag-primary` non cambia.

### Modificato

- **Aspetto di pulsanti, intestazione, sidebar scura e riquadri pieni**: fondo leggermente più scuro per `generico`,
  `eg` e `rs`; per `lc` testo e logo predefinito **neri** invece che bianchi. Controlla i loghi personalizzati e i testi `#fff` fissi.
- **Link, pulsanti col solo bordo, accordion, chip e avatar tenui**: testo più scuro, leggibile (per `lc` marrone oliva).
- Le voci non attive di intestazione e sidebar scura non sono più semitrasparenti.
- `bg-ag-*` e `text-ag-*` di azzurro, verde e rosso: leggermente più scuri.

### Corretto

- **Contrasto dei testi sullo sfondo chiaro della branca**: percorso, subnav, voci attive della sidebar chiara e
  del menu mobile, avatar della sidebar chiara, `.ag-feature-icon`; con CoreUI anche chip e altri componenti che usano
  `--cui-primary-text-emphasis`. Prima il rapporto andava da 1,37 (`lc`) a 4,75. Con `lc` il testo diventa marrone oliva.
- **Percorso (Bootstrap 6)**: al passaggio del mouse il link si sottolinea, il colore non cambia più.
- **Titoli di sezione della sidebar CoreUI**: grigio leggibile su chiaro e scuro.
- **Footer (Bootstrap 6)**: riga del copyright più chiara (era 4,2:1) e link sottolineati dentro la frase.

---

## [CoreUI 0.2.0a4] — 2026-12-24 (pre-release)

Solo il pacchetto CoreUI: il tema resta alla 3.0.0a5.

### Modificato

- **CoreUI 5.9.0 → 5.10.0** (`agesci_coreui/base.html`): correzioni a sidebar, dropdown, focus trap, chip input
  e carousel; nuova classe `.modal-xxl`. Nessuna modifica al markup. Se hai una copia completa di
  `base.html`, aggiorna i due link al CDN.

---

## [2.7.1] — 2026-12-24

### Modificato

- **Bootstrap 5.3.8 → 5.3.9** (`base.html`): correzioni a carousel, scrollspy e tooltip, animazioni dei
  placeholder disattivate con `prefers-reduced-motion`, nuova classe `.modal-xxl`. Nessuna modifica al
  markup. Se hai una copia completa di `base.html`, aggiorna i due link al CDN.

### Corretto

- **README su PyPI**: i link relativi (`LICENSE`, `pyproject.toml`, `coreui/`, `docs/coreui.md`) davano 404
  sulle pagine dei pacchetti: ora sono assoluti.

### Pacchetto CoreUI (0.1.1)

- **CoreUI 5.9.0 → 5.10.0** (`agesci_coreui/base.html`): correzioni a sidebar, dropdown, focus trap, chip input
  e carousel; nuova classe `.modal-xxl`. Nessuna modifica al markup. Se hai una copia completa di
  `base.html`, aggiorna i due link al CDN.

---

## [3.0.0a5] — 2026-11-25 (pre-release)

### Aggiunto

- **Avviso nei browser non compatibili** con Bootstrap 6 (`browser-check.js`, blocco `browser_warning`, setting
  `AGESCI_THEME_AVVISO_BROWSER`: `True`, testo proprio o `False`). Riattiva anche lo scroll di pagina,
  altrimenti il layout fisso nasconderebbe il contenuto.
- Documentazione, `llms.txt` e skill: la serie 2.7 come fallback per i browser vecchi.

---

## [3.0.0a4] — 2026-11-25 (pre-release)

### Modificato

- **Bootstrap 6.0.0-alpha.1 → 6.0.0-alpha.2** (versione e hash SRI in `base.html`).
- **Browser minimi più alti**: Chrome/Edge 138, Firefox 147, Safari 26 (prima 130 / 132 / 18).
- `InputChip` / `CampoChip` usano il combobox modificabile, che in Bootstrap ha sostituito il chip input:
  un campo inviato per chip, eventi `*.bs.combobox` al posto di `*.bs.chips`. L'API Python non cambia.
- `ComboboxMultiplo` riceve un campo per valore; non divide più sulla virgola, quindi anche
  i valori che la contengono funzionano.
- `SelettoreData`: il browser invia la data in ISO; messaggio di data non valida in italiano.
- `combobox.js` traduce anche i testi dei chip («Rimuovi …») e gli annunci per gli screen reader.

### Rimosso

- `agesci_theme/js/chip-input.js` (non serve più): se hai una copia completa di `base.html`, togli lo `<script>`.

### Corretto

- Sidebar come drawer: il `display: flex` incondizionato la teneva renderizzata anche da chiusa.
- Drawer dell'header e della sidebar: `--bs-drawer-inset` senza unità rendeva invalidi i `calc()` di
  Bootstrap (niente animazione di apertura, larghezza oltre lo schermo sotto i 400 px).
- `ag_masonry_grid`: spazio tra le colonne con le nuove `.row` a `gap`.

Nei tuoi template: vedi [Da alpha.1 ad alpha.2](migrazione-bootstrap-6.md#da-alpha-1-ad-alpha-2).

---

## [3.0.0a3] — 2026-11-03 (pre-release)

### Aggiunto

- **Istruzioni per assistenti AI**: pagina [Usare il tema con un assistente AI](assistenti-ai.md)
  con le regole del tema (Bootstrap 6 al posto di 5, ordine di `INSTALLED_APPS`, form, colori, CoreUI),
  `llms.txt` e `llms-full.txt` pubblicati alla radice della documentazione (generati da
  `scripts/build_llms_txt.py`, verificati in CI) e una *skill* installabile con
  `npx skills add AGESCI-Campania/django-agesci-campania-theme` (`skills/django-agesci-theme/`).
- **Widget per i componenti form nuovi di Bootstrap 6** (`agesci_theme.forms`, opt-in per campo, non
  richiedono `AgesciFormRenderer`): `SelettoreData` (datepicker, `GG/MM/AAAA` accettato con qualunque
  `LANGUAGE_CODE`), `CodiceOTP`, `PasswordConRobustezza` (toggle + indicatore di robustezza in italiano),
  `InputConAdorno` (prefisso/suffisso/icona dentro il campo), `Combobox` / `ComboboxMultiplo`,
  `InputChip` / `CampoChip` (stessa API di CoreUI) e `Cursore` (range con bolla e tacche). Vedi
  [Form e validazione](forms.md#widget-dei-componenti-form-di-bootstrap-6).
- **Template tag per i componenti nuovi di Bootstrap 6**: `ag_accordion`, `ag_avatar`, `ag_chip`,
  `ag_stepper`, `ag_carousel`. `ag_avatar` e `ag_chip` hanno la stessa firma degli omonimi CoreUI, e il
  tema CoreUI ha copie dei loro template.
- `{% ag_password_field strength=True %}`: indicatore di robustezza della password.
- **`AGESCI_THEME_HEADER_NAV_OVERFLOW`** (default `False`): le voci della `header_nav` che non ci stanno
  vanno nel menu «Altro» (nav overflow di Bootstrap 6). Le voci devono essere `<li class="nav-item">`.
- JS caricati da `base.html`: `chip-input.js` (invio dei chip col form) e `combobox.js` (traduce
  "*N* selected" del combobox multiplo).
- Demo: i nuovi widget in `/form-demo/` e i nuovi componenti in `/components/` (solo tema Bootstrap 6).

### Corretto

- **Colori "subtle" della branca `generico`** (la branca di default): `--bs-primary-bg-subtle` e
  `--ag-primary-subtle` erano `hsl(…, 102%)`, cioè bianco. Erano quindi invisibili gli sfondi tenui del
  colore di branca: hero `subtle`, jumbotron, chip e avatar tenui. Ora la schiaritura è limitata al 95% di
  luminosità (`schiarisci()` in `_branche.scss`, anche nella copia CoreUI). Cambia di poco anche R/S
  (prima quasi bianco), mentre le altre branche restano invariate.
- Voci della nav dell'header: sfondo chiaro sotto il testo bianco quando una voce è a fuoco o con il
  menu aperto (`:focus` / `.show`).

### Pacchetto CoreUI (0.2.0a3)

- Stessa correzione dei colori "subtle" della branca `generico` (copia di `_branche.scss`).
- Copie CoreUI di `agesci_theme/components/avatar.html` e `chip.html`: `{% ag_avatar %}` e
  `{% ag_chip %}` di `agesci_components` danno l'avatar e il chip di CoreUI, come quelli di `agesci_coreui`.

---

## [3.0.0a2] — 2026-10-27 (pre-release)

### Corretto

- **README su PyPI**: i link relativi (guida alla migrazione, `LICENSE`, `coreui/`, `pyproject.toml`,
  `docs/coreui.md`) davano 404 sulla pagina del pacchetto, perché PyPI li risolve rispetto al proprio
  URL. Ora sono assoluti (ReadTheDocs e GitHub), nei README di entrambi i pacchetti.
- Nessuna modifica al codice del tema: stesso contenuto della `3.0.0a1`, con descrizione corretta.

### Pacchetto CoreUI (0.2.0a2)

Solo la correzione dei link nel README del pacchetto; nessuna modifica al codice.

---

## [3.0.0a1] — 2026-10-27 (pre-release)

Il tema base passa a **Bootstrap 6** (`6.0.0-alpha.1`). Pre-release: Bootstrap 6 è in
alpha e può cambiare; installare con `uv add --prerelease allow` / `pip install --pre`.
Guida completa per chi aggiorna: [Migrazione a Bootstrap 6](migrazione-bootstrap-6.md).

### Modificato (breaking)

- **Bootstrap 5.3.8 → 6.0.0-alpha.1**, da CDN con **SRI** e versione pinnata. Il JS è
  ESM (`<script type="module">`): non esiste più `window.bootstrap`. Browser minimi:
  Chrome/Edge 130, Firefox 132, Safari 18.
- `base.html` imposta `data-bs-theme="light"` su `<html>` (Bootstrap 6 segue altrimenti
  `prefers-color-scheme`; il tema è solo chiaro).
- **Markup migrato**: Offcanvas → **Drawer** (`<dialog class="drawer">`, sidebar con
  `lg:drawer`), Dropdown → **Menu** (`.menu`, `data-bs-placement`, `data-bs-strategy="fixed"`
  al posto di `popperConfig`), Modal → **Dialog** (`<dialog class="dialog">`); bottoni, badge
  e alert con `theme-*` (`btn-solid theme-primary`, `badge theme-primary`, `alert theme-danger`);
  classi responsive con prefisso (`lg:d-none`, `md:col-6`); scala spacer a parità di rem
  (`mb-3` → `mb-5`); `fg-*`/`fs-*` al posto di `text-*`/`lead`/`display-*`; breadcrumb con
  `breadcrumb-link`/`breadcrumb-divider`.
- **Form**: `form-select` → `form-control`, `form-check-input` → `check`/`radio`,
  `p.html` avvolge i campi in `.form-field` (checkbox con controllo prima e
  `.form-field-content`), password toggle `btn-outline theme-secondary input-group-btn`,
  multiselect come `.menu` con `.form-field > input.check`. Override allauth `button.html` con `theme-*`.
- **SCSS**: `_branche.scss` genera i token `--bs-primary-*` di Bootstrap 6 (sparisce il blocco
  di override `btn-*`/`navbar-*`; non esistono più le varianti `-rgb`); `_prefix.scss` rimosso
  (il tema usa `--bs-*` letterali); breakpoint `lg` 992 → **1024 px** (`xxl` → `2xl`);
  `.navbar-agesci.text-dark` → `.ag-navbar--testo-scuro`; nuova `.ag-btn-light`.
  Dalla sidebar in poi alcune regole stanno in `@layer layout` con `!important` perché Bootstrap 6
  usa i cascade layer (vedi [Sviluppo](sviluppo.md)).
- Tag Python: `ag_badge`, `ag_button`, `ag_dropdown`, `ag_modal_trigger` passano anche la chiave
  di contesto `theme` (`dark` → `inverse`, `light` → `secondary`: Bootstrap 6 non ha
  `theme-light`/`theme-dark`); `ag_feature_grid`/`ag_masonry_grid` passano `cols` e le classi
  `md:row-cols-N` / `md:col-N`.
- `sidebar.js` non usa più API Bootstrap.

### Rimosso

- Template tag **`{% ag_js %}`** (introdotto in 2.7.0): i template del tema scrivono `data-bs-*`.
- Parametro `centered` di `components/modal.html` (il `<dialog>` è già centrato).

### Aggiunto

- Blocchi **`bootstrap_css`** e **`bootstrap_js`** in `base.html` per self-hosting o per
  pinnare un'altra versione di Bootstrap.
- Guida [Migrazione a Bootstrap 6](migrazione-bootstrap-6.md).

### Pacchetto CoreUI (0.2.0a1, pre-release)

Il tema CoreUI resta su Bootstrap 5.3 / CoreUI 5 e **non dipende più dal markup del tema base**
(ora richiede `django-agesci-campania-theme>=3.0.0a1`, perché le sue copie dei template usano la
chiave di contesto `cols`):

- Copie proprie (BS5, `data-coreui-*`) dei template di componenti, form e allauth (stesso
  percorso di quelli del tema, che vincono perché `agesci_coreui` precede `agesci_theme`),
  del JS dei form e dei partial SCSS (`_prefix`, `_branche`, `_bootstrap-overrides`, `_forms`, `_components`).
- Nuovo `agesci_coreui.forms.AgesciCoreuiFormRenderer` (usalo come `FORM_RENDERER`).
- Nuovo system check **`agesci_coreui.E002`**: `agesci_coreui` deve precedere `agesci_theme` in `INSTALLED_APPS`.

### Dalla linea 2.x (già su `main`)

- Template tag **`{% ag_home_url %}`** (`agesci_tags`): URL della radice del
  sito con il prefisso di deploy (`FORCE_SCRIPT_NAME`/`SCRIPT_NAME`). È il
  nuovo default del blocco `brand_url` (tema Bootstrap e CoreUI, partial
  `header.html` e `navbar.html`) e del link del logo nel footer, al posto di
  `"/"` fisso: i siti pubblicati in una sottocartella non puntano più alla
  radice del dominio. Senza prefisso l'HTML è identico a prima.
- **Demo online su GitHub Pages** dei due temi, rigenerata a ogni push su
  `main` (`.github/workflows/pages.yml`, comando `demo_statica` del progetto
  demo). Vedi [Sviluppo](sviluppo.md#demo-statica-su-github-pages).

---

## [2.7.0] — 2026-09-25

### Aggiunto

- **Tema CoreUI** come secondo pacchetto PyPI nello stesso repository:
  `django-agesci-campania-coreui-theme` 0.1.0 (cartella `coreui/`, app
  `agesci_coreui`). Estende questo pacchetto con il layout nativo CoreUI 5
  (sidebar + header), i componenti free (`ag_callout`, `ag_avatar`,
  `ag_chip`, `ag_nav_item`, `ag_nav_title`) e il widget `InputChip` /
  campo `CampoChip`. Vedi [Tema CoreUI](coreui.md). Il repository è ora un
  workspace uv (`[tool.uv.workspace]`); `npm run build:css` compila entrambi
  i temi.
- Template tag **`{% ag_js %}`** (`agesci_tags`): prefisso degli attributi
  `data-*` del framework JS, `bs` oppure `coreui` se `agesci_coreui` è
  installata. CoreUI ignora `data-bs-*`.

### Modificato

- I template con JavaScript (`base.html`, `partials/header.html`,
  `partials/sidebar.html`, `partials/navbar.html`, `components/modal.html`,
  `components/modal_trigger.html`, `components/dropdown.html`,
  `components/_multiselect_dropdown_menu.html`,
  `forms/select_multiplo_a_discesa.html`) scrivono
  `data-{% ag_js %}-*` invece di `data-bs-*`: con il solo tema Bootstrap
  l'HTML renderizzato è identico a prima.
- `sidebar.js` usa `window.coreui` quando presente, altrimenti
  `window.bootstrap`.
- SCSS: nuovo `_prefix.scss` (prefisso `--bs-`/`--cui-`) usato da
  `_branche.scss` e `_bootstrap-overrides.scss`; il layout viewport fisso è
  spostato da `_bootstrap-overrides.scss` al nuovo `_layout.scss` (incluso
  solo da `agesci.scss`). Il CSS compilato `agesci.css`/`agesci.min.css` è
  identico byte per byte alla 2.6.1.

---

## [2.6.1] — 2026-09-09

### Corretto

- **Sidebar invisibile a ogni larghezza, anche da desktop** (regressione
  di 2.6.0, issue [#6](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/6)):
  il markup dell'offcanvas responsivo combinava la classe **bare**
  `offcanvas` con `offcanvas-lg`. In Bootstrap 5.3 `.offcanvas` applica
  `position: fixed; visibility: hidden; transform: translateX(-100%)`
  **senza media query**, quindi resta attiva anche sopra i 992px, dove
  `.offcanvas-lg` ripristina solo `background-color` e non tocca
  posizione/visibilità. Rimossa la classe bare `offcanvas` da
  `partials/sidebar.html` (nav e docstring di esempio) e dalle due copie
  nel progetto demo: resta solo `offcanvas-lg offcanvas-start`, il
  pattern responsivo ufficiale di Bootstrap. Nessuna modifica SCSS
  necessaria.

---

## [2.6.0] — 2026-09-09

### Corretto

- **Sidebar non responsive su mobile/tablet** (issue [#5](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/5)):
  sotto il breakpoint `lg` (992px) `.ag-sidebar` restava sempre visibile,
  occupando spazio orizzontale e non offrendo alcun comportamento offcanvas
  come l'esempio Dashboard di Bootstrap. Ora la sidebar usa la classe nativa
  Bootstrap `.offcanvas-lg`: sotto `lg` diventa un vero drawer overlay
  (nascosto di default, apribile dal nuovo bottone flottante
  `.ag-sidebar__mobile-toggle`, chiudibile con `.ag-sidebar__close`), da `lg`
  in su torna a essere la sidebar fissa collassabile di sempre — nessuna
  duplicazione del contenuto di navigazione. Toccati
  `partials/sidebar.html`, `_sidebar.scss` e le due copie del markup
  sidebar nel progetto demo (`home.html`, `components.html`). Chi ha
  sovrascritto il blocco `sidebar` riproducendo la struttura del partial
  deve aggiornare la propria copia — vedi [Sidebar](componenti.md#sidebar).

---

## [2.5.0] — 2026-09-07

### Aggiunto

- **Branca "Generico 2"** (`data-branca="generico2"`): nuova variante di
  palette basata sul colore `#462D7B` (viola indaco, non presente nel
  Manuale Immagine Coordinata 2011), aggiunta a `_branche.scss`,
  `context_processors.BRANCHE_VALIDE`, `agesci_tags._BRANCA_BG` e alle
  classi utility `bg-ag-generico-2`/`text-ag-generico-2`. Disponibile anche
  nel selettore di branca del progetto demo.

---

## [2.4.1] — 2026-08-25

### Corretto

- **Dropdown badge utente clippato con sidebar collassata**: con
  `.ag-sidebar--collapsed` (64px), il menu `dropup` del badge utente
  (`.ag-sidebar__user`) veniva tagliato/coperto perché Popper lo
  posizionava con `strategy: 'absolute'` (default Bootstrap), restando
  soggetto all'`overflow: hidden` di `.ag-sidebar` (necessario per
  l'animazione di collasso della larghezza, non rimosso). `sidebar.js`
  ora inizializza esplicitamente i dropdown-toggle dentro `#agSidebar`
  con `popperConfig` che forza `strategy: 'fixed'`, posizionando il menu
  rispetto al viewport.

---

## [2.4.0] — 2026-08-21

### Aggiunto

- **Widget `SelectMultiploADiscesa`** (`agesci_theme.forms`): `CheckboxSelectMultiple` renderizzato come tendina Bootstrap chiusa (bottone + menu dropdown con checkbox), non come elenco checkbox sempre aperto. Il menu resta aperto durante la selezione di più opzioni (`data-bs-auto-close="outside"`, Bootstrap 5.2+), e l'etichetta del bottone si aggiorna via JS (`agesci_theme/static/agesci_theme/js/multiselect-dropdown.js`, caricato automaticamente da `base.html`): placeholder se nessuna opzione è selezionata, l'etichetta dell'opzione se una sola, altrimenti "N selezionati". A differenza di `AgesciFormRenderer`, **non richiede** `FORM_RENDERER`: i suoi template vivono in un namespace proprio (`agesci_theme/forms/...`), trovato via `APP_DIRS` anche dal renderer di default di Django. È un widget opt-in per singolo campo, non un override globale di tutte le `CheckboxSelectMultiple` del progetto. Vedi [Form e validazione](forms.md#il-widget-selectmultiploadiscesa).
- **`{% ag_multiselect_dropdown %}`** (tredicesimo componente `ag_*`): tendina con checkbox multiple, utilizzabile in qualsiasi form scritto a mano, anche senza attivare `FORM_RENDERER`. Condivide il markup del bottone/menu con `SelectMultiploADiscesa` tramite il partial `components/_multiselect_dropdown_menu.html`, stessa dualità di `{% ag_password_field %}`/`django/forms/widgets/password.html`. Vedi [Template tag](templatetags.md#ag_multiselect_dropdown).

### Demo (`example_project`)

- Nuovo campo `interessi` (`SelectMultiploADiscesa`) in `DemoForm`, esercitato in `/form-demo/` insieme al campo password.

---

## [2.3.0] — 2026-08-21

### Aggiunto

- **`AgesciFormRenderer`** (`agesci_theme.forms`): renderer di form Bootstrap 5, opt-in tramite `FORM_RENDERER = "agesci_theme.forms.AgesciFormRenderer"` nelle settings del consumer. Applica `form-control`/`form-select`/`form-check-input` + `is-invalid`, sostituisce il wrapper `<p>` di `.as_p()` con `<div class="mb-3">` (necessario perché i browser chiudono `</p>` prima di un `<div>` annidato, rompendo l'adiacenza CSS di Bootstrap) e renderizza gli errori come `invalid-feedback`/`alert alert-danger`. Vedi [Form e validazione](forms.md).
- **Toggle mostra/nascondi password**: pulsante con icona SVG inline su ogni `forms.PasswordInput`, comportamento in `agesci_theme/static/agesci_theme/js/password-toggle.js`, caricato automaticamente da `base.html`.
- **Override Bootstrap per django-allauth** (`agesci_theme/templates/allauth/`): layout base e bottoni (`prominent`/`outline`/`secondary`/`danger`/`link` → `btn btn-*`). Nessuna configurazione richiesta oltre ad avere `agesci_theme` in `INSTALLED_APPS` (già un requisito del tema). Testato con django-allauth 65.19.1. Vedi [Integrazione con django-allauth](allauth.md).
- **`.invalid-feedback { display: block; }`** (nuovo partial `_forms.scss`): i div di errore del tema vengono renderizzati solo quando il campo ha davvero un errore, quindi non serve il comportamento di default di Bootstrap che li nasconde finché non preceduti da un fratello `.is-invalid` — comportamento che si romperebbe comunque avvolgendo il campo in un `.input-group` (es. il toggle password).
- **Extra opzionale `[allauth]`** in `pyproject.toml` (`django-allauth[mfa]>=65`), solo per documentazione/test — non una dipendenza hard del tema.
- **`{% ag_password_field %}`** (dodicesimo componente `ag_*`): campo password con toggle, utilizzabile in qualsiasi form scritto a mano, anche senza attivare `FORM_RENDERER`. Condivide il markup del pulsante con l'override `django/forms/widgets/password.html`. Vedi [Template tag](templatetags.md#ag_password_field).

### Demo (`example_project`)

- Nuove rotte `/accounts/...` (django-allauth) e `/form-demo/` (form Django semplice con campo password e campo con validazione, per esercitare `is-invalid`/`invalid-feedback` senza allauth).
- Nuovo `templates/base.html` di progetto (richiesto perché le pagine allauth estendono `"base.html"` letteralmente).
- Demo standalone di `{% ag_password_field %}` in `components.html`.

---

## [2.2.2] — 2026-06-16

### Corretto

- **Overflow orizzontale su mobile** (`ag-scroll-area`): aggiunto `min-width: 0` al flex item `.ag-scroll-area`. Il valore di default `auto` di `min-width` nei flex item permetteva all'area di espandersi oltre il viewport su breakpoint mobile (< 992 px) quando il contenuto interno era più largo. Fixes [#3](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/3).

---

## [2.2.1] — 2026-06-15

### Corretto

- **Blocchi header non funzionanti** (`header_nav`, `offcanvas_nav`, `header_search`, `header_actions`): l'HTML dell'header è stato spostato da `partials/header.html` direttamente in `base.html`. `{% include %}` crea un `render_context` separato che non partecipa all'ereditarietà dei blocchi Django: i blocchi definiti in un template figlio erano orfani silenziosi e non venivano mai renderizzati. `header.html` è mantenuto come riferimento strutturale con commento esplicativo.

---

## [2.2.0] — 2026-06-15

### Aggiunto

- **Dropdown utente in fondo alla sidebar** (`ag-sidebar__user`): sezione fissa con avatar a iniziali circolari, nome completo, email e link "Esci". Si attiva automaticamente quando `request.user.is_authenticated`. Adatta stile e colori alle varianti `dark` e `light`. Nuovo blocco `sidebar_user` per personalizzare i link (es. URL di logout).

### Corretto

- **Header e breadcrumb full-width**: rimosso il wrapper `<div class="container">` da `ag-header-top`, `ag-header-bottom` e `breadcrumb.html`. Il contenuto delle barre ora si estende a tutta la larghezza del viewport; il padding laterale `px-3` garantisce l'allineamento con il logo.

### Demo (`example_project`)

- **Selettore branca** nel blocco `header_actions`: dropdown con le 6 branche disponibili che aggiorna `data-branca` su `<html>` in tempo reale (nessun reload). La scelta è persistita in `localStorage`; un micro-script in `<head>` evita il flash di colore al caricamento.
- Branca di default cambiata da `"eg"` a `"generico"`.
- Dropdown utente demo in fondo alla sidebar (mostra `request.user` se autenticato, altrimenti "Capo Scout" come placeholder).

---

## [2.1.0] — 2026-06-14

### Corretto

- **RecursionError / TemplateSyntaxError**: convertiti i commenti `{# … #}` multi-riga in `{% comment %} … {% endcomment %}` in `modal.html`, `masonry_grid.html` e `sidebar.html`. Django non supporta `{# #}` su più righe: i tag `{% %}` interni venivano valutati causando errori a runtime.
- Typo `descriptio n` → `description` in `pyproject.toml`.
- `feature_grid.html`: `col_class` spostato dalla colonna al `.row` con `row-cols-md-*` (pattern Bootstrap-idiomatic, compatibile con `<div class="col">` nei figli).
- `sidebar.html`: script JS inline estratto in `static/agesci_theme/js/sidebar.js` e caricato con `<script src defer>` per compatibilità CSP e caching.

### Modificato

- `.ag-scroll-area` introdotto come unico container con scroll verticale, sostituendo `overflow-y: auto` su `<main>`. Il footer è ora fratello di `<main>` all'interno di `.ag-scroll-area` e occupa tutta la larghezza (viewport − sidebar), indipendentemente dal `max-width` del `.container` di `<main>`.
- `ag-sidebar`: aggiunto `position: relative; z-index: 2` per sovrastare visivamente il footer quando si trovano in prossimità.
- Blocco `{% block breadcrumb %}` rimosso da `.ag-scroll-area`; la breadcrumb viene ora resa in `ag-header-bottom` di `header.html` quando `breadcrumb_items` è presente nel contesto (altrimenti mostra `header_search` / `header_actions` come fallback).

### Demo (`example_project`)

- Sidebar visibile nella home con link alla nuova pagina `/components/`.
- Nuova pagina `/components/` con tutti gli 11 componenti opzionali: Hero (4 varianti), Breadcrumb, Feature Grid, Jumbotron, Badge, Button, Dropdown, List group, Modal (sm/default/lg), Masonry Grid.
- `breadcrumb_items` passato da entrambe le view per mostrare la breadcrumb nell'header su ogni pagina.
- `mark_safe()` sui contenuti HTML del masonry grid per evitare escape indesiderato.

---

## [2.0.0] — 2026-06-13

### ⚠ Breaking changes

- `base.html` completamente riprogettato: i blocchi `navbar`, `nav_items`,
  `brand_url`, `brand_text`, `breadcrumb` e `subnav` **non esistono più**.
  Sostituiti dai nuovi blocchi dell'header a due barre (vedi sotto).
- `partials/navbar.html` rimosso → sostituito da `partials/header.html`.
- Footer ridisegnato: nuovi blocchi al posto delle sole tre colonne della v1.

### Aggiunto

**Header a due barre con offcanvas mobile**
- Barra superiore (`ag-header-top`): logo + voci di navigazione con icona
  sopra e testo sotto (stile Bootstrap "headers", ultimo esempio).
- Barra inferiore (`ag-header-bottom`): campo di ricerca opzionale + pulsanti
  azione.
- Su mobile/tablet: hamburger → pannello offcanvas Bootstrap.
- Nuovi blocchi: `header`, `brand_url`, `brand_text`, `header_nav`,
  `offcanvas_nav`, `header_search`, `header_actions`.

**Sidebar collapsible**
- Nuovo partial `partials/sidebar.html`: sidebar che si riduce a sole icone
  via toggle, stato salvato in `localStorage`.
- Varianti: `dark` (sfondo primario) e `light` (sfondo chiaro).
- Attivata sovrascrivendo il blocco `sidebar` in `base.html`; nessuna
  modifica al layout se il blocco rimane vuoto.
- Nuovo blocco: `sidebar_items`.

**Footer ridisegnato**
- Struttura con colonna logo, due colonne di link personalizzabili e
  riga copyright/link legali (stile Bootstrap "footers", primo esempio).
- Il blocco `footer_text` è **mantenuto** per compatibilità con chi già
  lo sovrascriveva dalla v1.
- Nuovi blocchi: `footer_brand_text`, `footer_columns`, `footer_col1_title`,
  `footer_col1_links`, `footer_col2_title`, `footer_col2_links`,
  `footer_copyright`.

**Componenti opzionali via templatetag**
- Nuovo modulo `{% load agesci_components %}` con 11 tag `inclusion_tag`:
  `ag_hero`, `ag_feature_card`, `ag_feature_grid`, `ag_jumbotron`,
  `ag_badge`, `ag_button`, `ag_breadcrumb`, `ag_dropdown`, `ag_list_group`,
  `ag_modal_trigger`, `ag_masonry_grid`.
- Template sovrascrivibili in `templates/agesci_theme/components/`.
- Supporto Masonry tramite CDN (istruzioni nel tag `ag_masonry_grid`).

**SCSS**
- Quattro nuovi partial: `_header.scss`, `_sidebar.scss`, `_footer.scss`,
  `_components.scss`.

---

## [1.2.4] — 2026-06-08

### Corretto
- `docs/conf.py`: versione letta dinamicamente da `pyproject.toml` via `tomllib` (non più hardcoded).
- `build.yml`: rimosso job publish duplicato (la pubblicazione è gestita da `publish.yml` su GitHub Release).

---

## [1.2.3] — 2026-06-08

### Modificato
- Layout mobile/tablet: breakpoint `body { height: 100vh }` e `main { overflow-y: auto }` alzato da md (768px) a lg (992px). Il footer ora scorre naturalmente con il contenuto su smartphone e tablet.
- `.footer-agesci`: padding ridotto da `2rem 0` a `0.5rem 0`.

---

## [1.2.2] — 2026-06-08

### Corretto
- Fix build PDF GitHub Actions: rimossi badge SVG da `index.md` (non supportati da rinohtype),
  aggiunto `rinoh_documents` in `conf.py`, rimosso `-W` dal comando sphinx-build.

---

## [1.2.1] — 2026-06-08

### Corretto
- Aggiunta dipendenza `Pillow>=10.0` in `docs/requirements.txt` (richiesta da rinohtype per la generazione PDF).

---

## [1.2.0] — 2026-06-08

### Aggiunto
- Suite di documentazione completa con Sphinx + MyST-Parser, pronta per ReadTheDocs.
- Generazione PDF automatica allegata a ogni release GitHub tramite GitHub Actions (`rinohtype`).
- `.readthedocs.yaml` con output PDF e HTMLzip abilitati.

### Corretto
- Layout mobile (< 768px): il footer ora segue il flusso normale del documento
  invece di rimanere incollato al bordo inferiore del viewport.

---

## [1.1.0] — 2025

### Aggiunto
- Layout a viewport fisso: `body { height: 100vh }` + `main { overflow-y: auto }`.
- Breadcrumb brandizzata (`breadcrumb-agesci`) attivabile via `breadcrumb_items`.
- Sub-navbar secondaria (`subnav-agesci`) attivabile via `subnav_items`.
- Integrazione icone Bootstrap Icons tramite `django-bootstrap-icons` (extra `[icons]`).
- Workflow GitHub Actions per pubblicazione automatica su PyPI via Trusted Publisher.
- Layout mobile responsive: sotto 768px il footer torna al flusso normale del documento.

### Modificato
- `base.html` espone tutti i blocchi di composizione (navbar, footer, breadcrumb, subnav).
- Context processor esteso con tutte le variabili `AGESCI_THEME_*`.

---

## [1.0.0] — 2024

### Aggiunto
- Prima versione pubblica del tema.
- Palette ufficiale AGESCI dal *Manuale Immagine Coordinata 2011*.
- Sistema branche via `[data-branca]` e CSS custom properties.
- Template `base.html`, partial navbar e footer.
- Template tag `emblema_zona`, `zone_disponibili`, `branca_bg`.
- Classi utility `bg-ag-*` e `text-ag-*`.
- Progetto Django di esempio (`example_project/`).
- Pacchetto pubblicato su PyPI come `django-agesci-campania-theme`.
