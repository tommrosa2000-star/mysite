# tommasorosa.com

Sito personale di Tommaso Rosa. Sito statico, senza dipendenze: si pubblica copiando i file così come sono.

- `index.html`: tutto il sito (Home e Contatti, che si apre con `#contatti`)
- `tommaso-hero.jpg`: foto
- `loghi/`: loghi dei brand
- `robots.txt`, `sitemap.xml`: per Google

## Form dei contatti

Il form invia i messaggi all'indirizzo scritto in `data-endpoint`, nel tag `<form id="contact-form">` di `index.html`. Finché è vuoto, chi prova a inviare vede un invito a scrivere su LinkedIn.

Per collegarlo con Formspree (gratuito): crea un account su formspree.io, crea un form e incolla il suo indirizzo, per esempio `data-endpoint="https://formspree.io/f/abcd1234"`.

## Pubblicare sul VPS

```bash
rsync -a --delete --exclude .git --exclude README.md ./ root@187.124.221.33:/var/www/tommasorosa.com/
```
