# Layout

## Modalità viewport fisso (desktop)

Su schermi di larghezza ≥ 1024 px (breakpoint `lg` di Bootstrap 6: 1024 px; era 992 px in Bootstrap 5) il tema
applica un layout a **viewport fisso**: header e footer rimangono sempre
visibili; solo il `<main>` scorre internamente.

### Senza sidebar (default)

```
┌──────────────────────────────────────┐  ← 100vh
│ Header (barra sup. + barra inf.)     │  fisso
├──────────────────────────────────────┤
│                                      │
│  .ag-scroll-area — scorre ↕          │  flex-grow-1, overflow-y: auto
│    <main class="container …">        │  larghezza max limitata da .container
│    <footer>                          │  larghezza completa dell'area
│                                      │
└──────────────────────────────────────┘
```

### Con sidebar attivata

```
┌──────────────────────────────────────┐  ← 100vh
│ Header                               │  fisso
├──────────┬───────────────────────────┤
│          │                           │
│ Sidebar  │  .ag-scroll-area — scorre │
│ (240px)  │    <main>                 │
│  fisso   │    <footer>               │
│          │                           │
└──────────┴───────────────────────────┘
```

La sidebar è attivata sovrascrivendo il blocco `sidebar` (vuoto di default).
Vedi [Sidebar](componenti.md#sidebar).

---

### Pagine corte

Se il contenuto è più corto della finestra, `<main>` si allunga e il footer sta in fondo, anche sul telefono. Nelle pagine lunghe
il footer arriva dopo il contenuto. Non serve CSS nell'app: chi aveva aggiunto regole proprie su `.ag-scroll-area` per questo può toglierle.

---

## Header personalizzato

Chi sostituisce il blocco `header` non deve ricopiare logo, nome e [sottotitolo](configurazione.md#agesci-theme-sottotitolo):

```django
{% block header %}
<header>
  <div class="ag-header-top px-5 py-3 d-flex align-items-center">
    {% include "agesci_theme/partials/brand.html" with nome_sempre=True %}
    …
  </div>
</header>
{% endblock %}
```

| Parametro | Default | Descrizione |
|---|---|---|
| `url` | radice del sito | destinazione del link; per una pagina dell'app: `{% url 'home' as home %}` e poi `with url=home` |
| `nome_sempre` | `False` | `True`: il nome si vede anche sotto i 576px, dove `base.html` lascia solo il logo |
| `classe` | — | classi aggiuntive del link |

Il partial vale per il tema Bootstrap 6. I blocchi `brand_url` e `brand_text` sono solo di `base.html`: qui il nome è
sempre `AGESCI_THEME_NOME`.

---

## Layout mobile (< 1024 px)

Su schermi stretti il tema ripristina il **flusso normale del documento**:

- Il body si estende con il contenuto.
- La pagina scorre per intero (non solo il `<main>`).
- Il footer si trova dopo il contenuto; se la pagina è corta, in fondo alla finestra.
- La sidebar (se presente) diventa anch'essa un drawer Bootstrap 6
  (`<dialog class="lg:drawer">`), nascosto di default e apribile dal bottone flottante
  `.ag-sidebar__mobile-toggle` — non occupa più spazio nel flusso verticale.
  Vedi [Sidebar](componenti.md#sidebar).
- L'hamburger dell'header sostituisce il menu desktop con un drawer (`<dialog class="drawer">`).

---

## Come funziona il layout fisso

Il CSS in `_layout.scss` applica le regole di viewport solo da lg:

```css
/* ≥ 1024px */
body { height: 100vh; overflow: hidden; }
.ag-scroll-area { min-height: 0; overflow-y: auto; }
```

e a ogni larghezza:

```css
body { min-height: 100dvh; }
.ag-scroll-area { display: flex; flex-direction: column; }
.ag-scroll-area > * { flex-shrink: 0; }
.ag-scroll-area > main { flex-grow: 1; }
```

`flex-shrink: 0` serve nelle pagine lunghe: senza, `<main>` e footer si schiaccerebbero invece di far scorrere l'area.

Il `body` usa `d-flex flex-column` nel markup HTML. La `<div class="d-flex flex-grow-1">` interna
affianca sidebar e area contenuto; `.ag-scroll-area` usa `flex-grow-1` per occupare tutto lo
spazio disponibile. `<main>` e `<footer>` sono fratelli all'interno di `.ag-scroll-area`: il
footer occupa tutta la larghezza dell'area (viewport − sidebar) indipendentemente dal `max-width`
del `.container` applicato solo a `<main>`.

### Perché `min-height: 0` su `.ag-scroll-area`?

Senza di esso un flex-item non può scendere sotto la sua dimensione naturale:
`.ag-scroll-area` supererebbe il viewport e `overflow-y: auto` non
partirebbe mai. `min-height: 0` rimuove questo vincolo.

### Non usare `min-vh-100` sul body

Applicare `min-vh-100` al body farebbe crescere il body oltre 100vh: il footer
non sarebbe più fisso al fondo del viewport. Usa sempre `height: 100vh`.

---

## Personalizzare le classi di `<main>`

Il tag `<main>` ha per default le classi `container py-4`. Per cambiarlo usa
il blocco `main_class`:

```django
{# Tutta larghezza, nessun padding (es. mappa, canvas) #}
{% block main_class %}container-fluid p-0{% endblock %}

{# Container normale con classe extra #}
{% block main_class %}container py-4 bg-light rounded{% endblock %}
```

---

## Breakpoint utilizzati

| Larghezza | Comportamento |
|---|---|
| `< 1024px` | Flusso normale; pagina scorre per intero; footer in fondo al contenuto; hamburger → drawer; sidebar (se presente) → drawer |
| `≥ 1024px` | Viewport fisso; solo `<main>` scorre; header e footer fissi; sidebar affiancata al main |
