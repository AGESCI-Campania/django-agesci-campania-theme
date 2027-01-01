# Usare il tema con un assistente AI

Questa pagina raccoglie le regole che un assistente AI (Claude Code, Copilot, Cursor…)
deve conoscere per scrivere codice corretto con il tema. Il tema è su **Bootstrap 6**
(alpha), che i modelli conoscono poco: il loro istinto è scrivere Bootstrap 5, e il
risultato non dà errori ma esce rotto (classi che non fanno nulla, modal che non si aprono).

## Come darle all'assistente

- **Indice per LLM**: [`llms.txt`](https://django-agesci-campania-theme.readthedocs.io/it/latest/llms.txt)
  (elenco delle pagine) e [`llms-full.txt`](https://django-agesci-campania-theme.readthedocs.io/it/latest/llms-full.txt)
  (tutto il manuale in un file), generati dai sorgenti di questa documentazione.
- **Skill** per Claude Code e altri agenti compatibili, da installare nel *tuo* progetto:

  ```bash
  npx skills add AGESCI-Campania/django-agesci-campania-theme
  ```

- **Bootstrap 6**: per le classi e i componenti in sé c'è l'indice ufficiale
  [`getbootstrap.com/llms.txt`](https://getbootstrap.com/llms.txt).
- In alternativa copia le regole qui sotto nel `CLAUDE.md` / `AGENTS.md` del tuo progetto.

## Regole da rispettare

### Bootstrap 6, non 5

- Il tema include `bootstrap@6.0.0-alpha.2` e i font, serviti come file statici: non aggiungere CDN, Google Fonts né il
  relativo `preconnect`, e non servono domini esterni nella CSP. Nessuna classe o attributo di Bootstrap 5
  va dato per buono: se non sei sicuro, controlla il [CSS](https://getbootstrap.com/llms.txt) o la
  [tabella di conversione](migrazione-bootstrap-6.md).
- Responsive **a prefisso**: `lg:d-none`, `md:col-6` (mai `d-lg-none`, `col-md-6`). Breakpoint: `lg` = 1024px, `2xl` (non `xxl`).
- Colori e bottoni con `theme-*`: `btn-solid theme-primary`, `btn-outline theme-secondary`,
  `badge theme-success`, `alert theme-danger`. Non esistono `btn-primary`, `text-bg-*`, `btn-light`.
- Testo: `fg-*` e `fs-*` (non `text-muted`, `text-primary`, `lead`, `display-*`).
- Spaziature: la scala è cambiata (`mb-3` di v5 è `mb-5`).
- Modal, offcanvas, dropdown sono ora `<dialog class="dialog">`, `<dialog class="drawer">` e `.menu`
  (`data-bs-toggle="dialog|drawer|menu"`). `data-bs-toggle="modal|offcanvas|dropdown"` non funziona.
- Il JavaScript è solo ESM (`<script type="module">`): **non esiste `window.bootstrap`**. Per l'API JS
  si fa `import { … } from "<URL del bundle>"`; la data API (`data-bs-*`) si attiva da sola.
- Form: il `<select>` ha `form-control` (non `form-select`); checkbox e radio sono `input.check` / `input.radio`
  dentro `.form-field` (non `form-check`).
- Browser minimi: Chrome/Edge 138, Firefox 147, Safari 26. Nei browser non compatibili il tema mostra un avviso
  (`AGESCI_THEME_AVVISO_BROWSER`), **non** ricade su Bootstrap 5: non caricare Bootstrap 5 accanto al 6 e non
  scrivere markup doppio.
- **Fallback per browser più vecchi: la serie 2.7** (Bootstrap 5.3) per l'intera app,
  `uv add "django-agesci-campania-theme>=2.7,<3"`. Passaci solo se lo chiede chi gestisce il progetto.
  Se il progetto è già bloccato su `<3`, queste regole Bootstrap 6 **non valgono**: scrivi Bootstrap 5
  (vedi [Browser vecchi: restare sulla 2.7](migrazione-bootstrap-6.md#browser-vecchi-restare-sulla-2-7)).

### Configurazione

- `INSTALLED_APPS`: **`agesci_theme` prima di `allauth`**, altrimenti i template di allauth vincono sugli
  override del tema, senza alcun errore (le pagine escono senza stile).
- Context processor: `agesci_theme.context_processors.agesci_theme`.
- Form Django e allauth: `FORM_RENDERER = "agesci_theme.forms.AgesciFormRenderer"`. È un motore di template
  isolato: un `templates/django/forms/…` del progetto NON sovrascrive i suoi widget (per farlo si sottoclassa il renderer).
- Pre-release: `uv add --prerelease allow django-agesci-campania-theme` / `pip install --pre …`.
- Con **CoreUI** (pacchetto separato, Bootstrap 5.3): `agesci_coreui` va **prima** di `agesci_theme`, gli attributi
  sono `data-coreui-*` e il renderer è `agesci_coreui.forms.AgesciCoreuiFormRenderer`. Il markup dei due temi non è intercambiabile.

### Template

- Estendi `base.html` (il tuo, che a sua volta estende `agesci_theme/base.html`) e usa i blocchi esistenti:
  `title`, `extra_head`, `header`, `header_nav`, `offcanvas_nav`, `header_search`, `header_actions`, `sidebar`,
  `sidebar_items`, `sidebar_user`, `main_class`, `messages`, `content`, `footer*`, `extra_js`, `bootstrap_css`, `bootstrap_js`, `browser_warning`.
- Un template di allauth che sovrascrivi deve estendere `"base.html"` (letterale), non `"agesci_theme/base.html"`.
- I commenti Django `{# … #}` stanno su **una riga sola**: su più righe il testo finisce nell'HTML, senza errori.
- Link interni con `{% url %}` o `{% ag_home_url %}`, mai `"/…"` fissi.
- Breadcrumb: `breadcrumb_items` nel contesto della view (lista di `{"label", "url"}`; l'ultimo senza link).

### Colore e stile

- Il colore dipende dalla branca (`AGESCI_THEME_BRANCA`: `generico`, `capi`, `lc`, `eg`, `rs`, `viola`, `generico2`)
  tramite `data-branca` su `<html>`. **Non scrivere colori esadecimali**: usa `var(--ag-primary)` e derivati,
  le utility `bg-ag-*` / `text-ag-*` o le classi `theme-primary`. La palette è ufficiale (Manuale Immagine Coordinata 2011).
- Testo colorato su `--ag-primary-subtle`: `var(--ag-on-primary-subtle)`, mai `var(--ag-primary)` (contrasto insufficiente).
- Fondo pieno con testo: `background-color: var(--ag-primary-solid); color: var(--ag-on-primary)`, mai `#fff` fisso (per `lc` il testo è nero).
- Testo della branca su un fondo scuro: `var(--ag-primary-chiaro)`. Con CoreUI, stati come testo: `var(--ag-danger-testo)` ecc., non `var(--cui-danger)`.
- `--ag-primary` da solo va bene per bordi, icone e decorazioni, non per testi né per fondi con testo. Niente `opacity` sui testi.
- Logo sul primario: quello predefinito diventa nero da solo per `lc`; un logo impostato con `AGESCI_THEME_LOGO_NAVBAR` non viene
  ricolorato, quindi con `lc` ne serve uno scuro.
- Il CSS del tema è fuori dai `@layer` di Bootstrap 6, quindi vince sulle sue regole normali: un `display:` incondizionato
  nel tuo CSS batte `d-none` e `lg:d-none`. Dichiaralo solo nella media query in cui serve.
- Il tema è solo chiaro: `<html data-bs-theme="light">`.

### Componenti

Per tabelle, card o altro che il tema non fornisce, usa i componenti di Bootstrap 6. Quelli del tema sono tag
(`{% load agesci_components %}`): `ag_hero`, `ag_feature_card`, `ag_feature_grid`, `ag_jumbotron`, `ag_badge`, `ag_button`,
`ag_breadcrumb`, `ag_dropdown`, `ag_list_group`, `ag_modal_trigger`, `ag_masonry_grid`, `ag_password_field`,
`ag_multiselect_dropdown` e, nuovi di Bootstrap 6, `ag_accordion`, `ag_avatar`, `ag_chip`, `ag_stepper`,
`ag_carousel`; in `agesci_tags`: `emblema_zona`, `zone_disponibili`, `branca_bg`, `ag_home_url`.
Parametri e esempi in [Template tag](templatetags.md) e [Componenti](componenti.md).

Per datepicker, codici OTP, robustezza della password, testo o icona dentro il campo, select con ricerca, chip e
slider usa i widget di `agesci_theme.forms` (`SelettoreData`, `CodiceOTP`, `PasswordConRobustezza`, `InputConAdorno`,
`Combobox`/`ComboboxMultiplo`, `InputChip`/`CampoChip`, `Cursore`) invece di scrivere a mano il markup Bootstrap 6.
Sono solo per il tema Bootstrap 6: vedi [Form e validazione](forms.md#widget-dei-componenti-form-di-bootstrap-6).
Sottotitolo nella testata: `AGESCI_THEME_SOTTOTITOLO`, non markup proprio. Se sostituisci il blocco `header`, includi
`agesci_theme/partials/brand.html` (`url`, `nome_sempre`, `classe`) invece di ricopiare logo e nome. Il footer sta già in fondo nelle
pagine corte: niente CSS su `.ag-scroll-area`.

Con `AGESCI_THEME_HEADER_NAV_OVERFLOW = True` le voci di `header_nav` devono essere `<li class="nav-item">`.

## Per chi aggiorna alla 3.0.0a6 (CoreUI 0.2.0a5)

I colori dei testi sono stati corretti per il contrasto (WCAG AA, 4,5:1). Cerca nei template e nel CSS del progetto:

```bash
rg -n 'ag-primary\)|ag-primary-(hover|active)\)|text-white|#fff\b|color: *white|AGESCI_THEME_LOGO_NAVBAR' --glob '*.{html,css,scss,py}'
```

- `background-color: var(--ag-primary)` con testo sopra → `var(--ag-primary-solid)`.
- `color: var(--ag-primary)`, `-hover` o `-active` usati come testo → `var(--ag-on-primary-subtle)`.
- `#fff`, `white` o `text-white` sul colore della branca → `var(--ag-on-primary)`.
- Logo personalizzato e branca `lc` → controlla che sia scuro.
- Guarda le pagine nel browser: il fondo di pulsanti e barre è più scuro per `generico`, `eg` e `rs`.

## Per chi aggiorna da una 2.x

Segui la [guida alla migrazione](migrazione-bootstrap-6.md): ha le tabelle di conversione v5 → v6 e i comandi `rg`
per trovare i residui. Un assistente può applicarla in modo meccanico, ma la scala delle spaziature e i
passaggi Modal→Dialog / Dropdown→Menu vanno ricontrollati nel browser.
