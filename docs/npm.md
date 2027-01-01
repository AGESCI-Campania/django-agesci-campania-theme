# Interfacce senza template Django (npm)

Gli stili del tema sono anche un pacchetto npm, **`@agesci-campania/theme`**, per le interfacce che non usano i template Django, per
esempio in Vue. Contiene gli stessi file del pacchetto Python: **chi usa Django non deve installarlo**.

| Cartella | Contenuto |
|---|---|
| `scss/` | i partial (`_palette`, `_branche`, `_layout`…) e `agesci.scss`, che li importa tutti |
| `img/` | emblemi, loghi, zone e favicon |
| `js/browser-check.js` | avviso per i browser che non supportano Bootstrap 6 |

I componenti Vue non ci sono ancora: sono previsti nella
[#18](https://github.com/AGESCI-Campania/django-agesci-campania-theme/issues/18).

## Installazione

```bash
npm install --save-exact @agesci-campania/theme bootstrap@6.0.0-alpha.2
npm install --save-exact @fontsource/montserrat @fontsource/open-sans
```

- La versione di Bootstrap è quella su cui il tema è provato: npm avvisa se ne trovi un'altra.
- I font non sono nel pacchetto. Servono Montserrat 600 e 700, Open Sans 400 e 600, dal proprio sito e non da Google Fonts.

La versione è quella del pacchetto Python, scritta come vuole npm:

| PyPI | npm |
|---|---|
| `3.0.0a11` | `3.0.0-alpha.11` |
| `3.0.0` | `3.0.0` |

## Uso

Carica prima il CSS di Bootstrap, poi il tuo foglio SCSS:

```ts
import 'bootstrap/dist/css/bootstrap.min.css'
import './theme/app.scss'
```

```scss
// app.scss: tutto il tema
@use "@agesci-campania/theme/scss/agesci";
```

Oppure solo i partial che servono, in quest'ordine:

```scss
@use "@agesci-campania/theme/scss/palette";
@use "@agesci-campania/theme/scss/branche";
@use "@agesci-campania/theme/scss/layout";
@use "@agesci-campania/theme/scss/bootstrap-overrides";
```

Con Vite funziona senza configurazione. Con il comando `sass` serve `--load-path=node_modules`.

```ts
import emblema from '@agesci-campania/theme/img/EMBLEMA_CAMPANIA_WHITE.svg'
```

## Da sapere

- **Branca e tema chiaro** vanno sul tag `<html>`: `<html lang="it" data-branca="eg" data-bs-theme="light">`. I colori sono quelli di
  [Branche](branche.md).
- **Il markup è a tuo carico.** Le classi sono quelle di `base.html`: vedi [Layout](layout.md).
- **Contenitore dell'applicazione**: il layout si aspetta testata e `.ag-scroll-area` dentro un `body` in colonna
  (`d-flex flex-column`). Se in mezzo c'è un elemento come `#app`, dagli `d-flex flex-column flex-grow-1` e `min-height: 0`, altrimenti
  scorre tutta la pagina invece della sola area del contenuto.
- **`browser-check.js`** è uno script classico: copialo fra i file pubblici e caricalo con `<script src="…">`. Nel bundle non
  partirebbe proprio nei browser che deve avvisare.
- Non modificare e non ricopiare i partial: gli stili propri vanno nel tuo foglio, dopo quelli del tema.
