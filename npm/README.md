# @agesci-campania/theme

Gli stili del tema AGESCI Campania (Bootstrap 6) per le interfacce che non usano i template Django, per esempio in Vue.
Sono gli stessi file del pacchetto Python
[`django-agesci-campania-theme`](https://pypi.org/project/django-agesci-campania-theme/), alla stessa versione.

```bash
npm install --save-exact @agesci-campania/theme bootstrap@6.0.0-alpha.2
```

```scss
@use "@agesci-campania/theme/scss/palette";
@use "@agesci-campania/theme/scss/branche";
@use "@agesci-campania/theme/scss/layout";
```

| Cartella | Contenuto |
|---|---|
| `scss/` | i partial, da importare uno per uno, e `agesci.scss` che li importa tutti |
| `img/` | emblemi, loghi, zone e favicon |
| `js/browser-check.js` | avviso per i browser che non supportano Bootstrap 6 (script classico, da non mettere nel bundle) |

Bootstrap e i font non sono inclusi. Guida completa:
<https://django-agesci-campania-theme.readthedocs.io/it/latest/npm.html>
