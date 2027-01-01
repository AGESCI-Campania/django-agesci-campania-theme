---
name: django-agesci-theme
description: Use and migrate the django-agesci-campania-theme package (Bootstrap 6 theme for AGESCI Campania Django apps, plus the CoreUI variant). Use when writing or editing templates, forms, django-allauth overrides, SCSS or settings in a project that depends on django-agesci-campania-theme or django-agesci-campania-coreui-theme, when upgrading it from 2.x to 3.x, or when a page using the theme renders unstyled or with dead buttons, modals or menus.
---

# django-agesci-campania-theme

Tema **Bootstrap 6 (alpha, 6.0.0-alpha.2)** per le app Django AGESCI Campania. I modelli conoscono Bootstrap 5:
la maggior parte degli errori su questo tema è markup v5 che non dà errori ma non funziona.

Documentazione completa: https://django-agesci-campania-theme.readthedocs.io/it/latest/llms-full.txt
(indice: `.../llms.txt`). Classi e componenti di Bootstrap 6: https://getbootstrap.com/llms.txt

## Prima di scrivere codice

1. Capisci quale tema usa il progetto: `agesci_theme` (Bootstrap 6) o anche `agesci_coreui` (CoreUI 5 su Bootstrap 5.3).
   Sono markup diversi e NON intercambiabili. Con CoreUI gli attributi sono `data-coreui-*`.
   Controlla anche la versione: con `django-agesci-campania-theme<3` (2.7, Bootstrap 5.3) le regole Bootstrap 6 qui sotto
   NON valgono, scrivi markup Bootstrap 5 e non usare i widget/tag della 3.x.
2. Leggi il `templates/base.html` del progetto e le `settings.py` (`INSTALLED_APPS`, `FORM_RENDERER`, `AGESCI_THEME_*`).
3. Per classi che non conosci, controlla il CSS di Bootstrap 6 o la tabella in
   `docs/migrazione-bootstrap-6.md`: non dedurle da Bootstrap 5.

## Bootstrap 6 al posto di 5 (tema base)

| Non scrivere (v5) | Scrivi (v6) |
|---|---|
| `d-lg-none`, `col-md-6`, `row-cols-md-3`, `xxl` | `lg:d-none`, `md:col-6`, `md:row-cols-3`, `2xl` (prefisso; `lg` = 1024px) |
| `btn btn-primary` / `btn-outline-primary` | `btn-solid theme-primary` / `btn-outline theme-primary` |
| `badge text-bg-success`, `alert alert-danger` | `badge theme-success`, `alert theme-danger` (+ `btn-close ms-auto`) |
| `btn-light`, `theme-light`, `theme-dark` | non esistono: `theme-inverse`, `btn-subtle`, `ag-btn-light` |
| `text-muted`, `text-primary`, `text-dark`, `lead`, `display-5` | `fg-2`, `fg-primary`, `fg-black`, `fs-lg fw-light`, `fs-4xl` |
| `mb-3`, `py-5`, `gap-2` (stesso rem) | `mb-5`, `py-12`, `gap-3` (scala spacer cambiata) |
| `data-bs-toggle="modal"` / `"offcanvas"` / `"dropdown"` | `"dialog"` / `"drawer"` / `"menu"` |
| `.modal > .modal-dialog > .modal-content` | `<dialog class="dialog">` |
| `.offcanvas` | `<dialog class="drawer drawer-start">` (`offcanvas-lg` → `lg:drawer`) |
| `.dropdown` + `.dropdown-menu` + `.dropdown-item` | toggle + `.menu` fratelli, `.menu-item`; `dropup` → `data-bs-placement="top-start"`; `popperConfig` → `data-bs-strategy="fixed"` |
| `form-select`, `form-check-input` | `form-control` (anche sul select), `input.check` / `input.radio` dentro `.form-field` |
| `window.bootstrap.Modal…` | non esiste: JS solo ESM, `import { … } from "<URL bundle>"` in `<script type="module">` |
| `{% ag_js %}` | rimosso: scrivi `data-bs-*` |

## Regole del tema (violarle non dà errori)

- `INSTALLED_APPS`: `agesci_theme` PRIMA di `allauth`, altrimenti i template allauth del tema restano inapplicati in silenzio.
  Con CoreUI: `agesci_coreui` PRIMA di `agesci_theme` (check `agesci_coreui.E002`).
- `FORM_RENDERER = "agesci_theme.forms.AgesciFormRenderer"` (CoreUI: `agesci_coreui.forms.AgesciCoreuiFormRenderer`).
  È un motore isolato: `templates/django/forms/` del progetto non sovrascrive i suoi widget; si sottoclassa il renderer.
- Un override di `allauth/layouts/base.html` deve estendere `"base.html"` (letterale), mai `"agesci_theme/base.html"`.
- I blocchi del header (`header_nav`, `offcanvas_nav`, `header_search`, `header_actions`) funzionano solo se definiti nel
  template figlio di `base.html`, non dentro un `{% include %}`.
- Commenti Django `{# … #}` su UNA riga: su più righe finiscono nell'HTML.
- Niente link `"/…"` fissi: `{% url %}` o `{% ag_home_url %}`.
- Form: i campi sono avvolti in `<div class="form-field">`, mai `<p>` (il browser chiude il `<p>` e rompe `.invalid-feedback`).
- Sottotitolo nella testata: `AGESCI_THEME_SOTTOTITOLO`; con un blocco `header` proprio includi `agesci_theme/partials/brand.html`.
- Con `AGESCI_THEME_HEADER_NAV_OVERFLOW = True` le voci di `header_nav` sono `<li class="nav-item">`, altrimenti non entrano mai nel menu «Altro».
- Colori: niente esadecimali. Il colore segue la branca (`AGESCI_THEME_BRANCA`: `generico, capi, lc, eg, rs, viola, generico2`, scritta in
  `data-branca` su `<html>`): usa `var(--ag-primary)`, `bg-ag-*`/`text-ag-*` o `theme-primary`.
  Testo su `--ag-primary-subtle`: `var(--ag-on-primary-subtle)`, mai `var(--ag-primary)` (contrasto insufficiente).
  Fondo pieno con testo: `var(--ag-primary-solid)` + `color: var(--ag-on-primary)`, mai `#fff` fisso (per `lc` il testo è nero).
  Testo della branca su un fondo scuro: `var(--ag-primary-chiaro)`. Con CoreUI, stati come testo: `var(--ag-danger-testo)` ecc., non `var(--cui-danger)`.
  `var(--ag-primary)` da solo: bordi, icone, decorazioni. Niente `opacity` sui testi. Un logo in `AGESCI_THEME_LOGO_NAVBAR`
  non viene ricolorato: con `lc` ne serve uno scuro (quello predefinito diventa nero da solo).
- Il CSS del progetto è fuori dai `@layer` di Bootstrap 6 e li batte: un `display:` incondizionato annulla `d-none`/`lg:d-none`.
- Tema solo chiaro (`data-bs-theme="light"`). Browser minimi: Chrome/Edge 138, Firefox 147, Safari 26.
  Nei browser non compatibili compare un avviso (`AGESCI_THEME_AVVISO_BROWSER`); NON c'è fallback automatico a Bootstrap 5.
- Fallback per browser più vecchi: serie **2.7** (Bootstrap 5.3) per l'intera app, `uv add "django-agesci-campania-theme>=2.7,<3"`,
  solo se richiesto. Non mescolare Bootstrap 5 e 6.
- Pre-release: `uv add --prerelease allow django-agesci-campania-theme`.

## Componenti

`{% load agesci_components %}`: `ag_hero`, `ag_feature_card`, `ag_feature_grid`, `ag_jumbotron`, `ag_badge`, `ag_button`,
`ag_breadcrumb`, `ag_dropdown`, `ag_list_group`, `ag_modal_trigger`, `ag_masonry_grid`, `ag_password_field`, `ag_multiselect_dropdown`,
`ag_accordion`, `ag_avatar`, `ag_chip`, `ag_stepper`, `ag_carousel` (gli ultimi cinque: Bootstrap 6).
Widget di `agesci_theme.forms` per i controlli nuovi di Bootstrap 6 (solo tema base): `SelettoreData`, `CodiceOTP`,
`PasswordConRobustezza`, `InputConAdorno`, `Combobox`/`ComboboxMultiplo`, `InputChip`/`CampoChip`, `Cursore` (`docs/forms.md`).
`{% load agesci_tags %}`: `emblema_zona`, `zone_disponibili`, `branca_bg`, `ag_home_url`. CoreUI aggiunge `ag_nav_item`, `ag_nav_title`,
`ag_callout`, `ag_avatar`, `ag_chip` (`{% load agesci_coreui %}`). Parametri in `docs/templatetags.md` e `docs/componenti.md`.

## Aggiornare alla 3.0.0a6 (CoreUI 0.2.0a5)

Colori corretti per il contrasto. Nel progetto cerca
`rg -n 'ag-primary\)|ag-primary-(hover|active)\)|text-white|#fff\b|color: *white|AGESCI_THEME_LOGO_NAVBAR' --glob '*.{html,css,scss,py}'` e correggi:
fondo con testo → `--ag-primary-solid`; testo colorato → `--ag-on-primary-subtle`; bianco fisso sul colore della branca →
`--ag-on-primary`; con `lc`, logo personalizzato scuro. Poi controlla nel browser.

## Aggiornare alla 3.0.0a10 (CoreUI 0.2.0a9)

Bootstrap, CoreUI, Masonry e font sono file statici dei pacchetti. Nel progetto cerca
`rg -n 'jsdelivr|fonts\.(googleapis|gstatic)' --glob '*.{html,py,conf,css}'`: Masonry →
`{% static 'agesci_theme/vendor/masonry/masonry.pkgd.min.js' %}`; togli i link a Google Fonts e i domini dalla CSP se non servono ad altro.
CSP sufficiente per il tema: `default-src 'self'; img-src 'self' data:`.

## Migrare da 2.x a 3.x

Segui `docs/migrazione-bootstrap-6.md`, nell'ordine:

1. Aggiorna dipendenze e controlla `INSTALLED_APPS`, `FORM_RENDERER`; rimuovi `{% ag_js %}`.
2. Template overridden del progetto (`base.html`, sidebar, header…): applica la tabella sopra. Cerca i residui, per esempio:
   `rg -n '\b(d|col|row-cols|g|ms|me|text)-(sm|md|lg|xl|xxl)-|btn-(primary|outline|light)|text-(muted|bg-)|form-select|form-check|data-bs-toggle="(modal|offcanvas|dropdown|collapse)"|window\.bootstrap|popperConfig' templates/`
3. CSS/SCSS del progetto: niente `--bs-*-rgb` (usa `color-mix()`), breakpoint `lg` 992 → 1024px.
4. Verifica nel browser (desktop e 390px): sidebar, drawer, menu, dialog, form con errori, console senza errori. Le conversioni
   meccaniche delle classi sono sicure; Modal→Dialog, Dropdown→Menu e le spaziature vanno controllate a occhio.
