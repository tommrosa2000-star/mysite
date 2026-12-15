# tommasorosa.com

Sito personale di Tommaso Rosa. Sito statico, senza dipendenze: si pubblica copiando i file così come sono.

- `index.html`: tutto il sito (Home e Contatti, che si apre con `#contatti`)
- `en/index.html`: versione inglese, generata da `index.html` con `python3 -I tools/make_en.py` (le traduzioni stanno nello script)
- `tommaso-hero.jpg`: foto
- `privacy.html`, `en/privacy.html`: informativa privacy (titolare Tommaso Rosa)
- `fonts/`: caratteri ospitati sul sito, così i visitatori non inviano il loro IP a Google
- `loghi/`: loghi dei brand
- `robots.txt`, `sitemap.xml`: per Google

## Form dei contatti

Il form invia i messaggi a Formspree (`data-endpoint` nel tag `<form id="contact-form">` di `index.html`), che li inoltra per email a Tommaso. Formspree usa il campo email del lead come indirizzo di risposta.


## Pubblicare sul VPS

```bash
rsync -a --delete --exclude .git --exclude README.md ./ root@187.124.221.33:/var/www/tommasorosa.com/
```
