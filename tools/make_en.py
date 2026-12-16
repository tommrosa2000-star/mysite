"""Crea la versione inglese en/index.html partendo da index.html (italiano).

Uso, dalla cartella della repo:  python3 -I tools/make_en.py
Ogni testo italiano ha la sua traduzione qui sotto: se un testo cambia in
index.html, va aggiornato anche qui, altrimenti lo script si ferma e dice quale.
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
it = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

# (italiano, inglese): testo esatto come compare nel codice
T = [
    # head
    ('<html lang="it">', '<html lang="en">'),
    ('<title>Tommaso Rosa | Comunicazione digitale e social media</title>', '<title>Tommaso Rosa | Digital communication and social media</title>'),
    ('content="Sono Tommaso Rosa: da bambino aprivo canali YouTube, oggi ne ho fatto un mestiere. Comunicazione digitale per i brand che vogliono parlare ai giovani."',
     'content="I\'m Tommaso Rosa: as a kid I kept starting YouTube channels, and today it\'s my job. Digital communication for brands that want to talk to young people."'),
    ('<link rel="canonical" href="https://tommasorosa.com/">', '<link rel="canonical" href="https://tommasorosa.com/en/">'),
    ('<meta property="og:locale" content="it_IT">', '<meta property="og:locale" content="en_GB">'),
    ('<meta property="og:description" content="Da bambino aprivo canali YouTube. Oggi ne ho fatto un mestiere.">', '<meta property="og:description" content="As a kid I kept starting YouTube channels. Today it\'s my job.">'),
    ('<meta property="og:url" content="https://tommasorosa.com/">', '<meta property="og:url" content="https://tommasorosa.com/en/">'),
    ('"knowsAbout": ["Comunicazione digitale", "Social media marketing", "Brand identity", "Advertising", "Video marketing"]',
     '"knowsAbout": ["Digital communication", "Social media marketing", "Brand identity", "Advertising", "Video marketing"]'),
    # percorsi dei file (la pagina sta in /en/)
    ('href="fonts/bricolage-grotesque-latin-400-800.woff2"', 'href="../fonts/bricolage-grotesque-latin-400-800.woff2"'),
    ('<link rel="stylesheet" href="fonts/fonts.css">', '<link rel="stylesheet" href="../fonts/fonts.css">'),
    ('src="tommaso-hero.jpg"', 'src="../tommaso-hero.jpg"'),
    ('src="loghi/', 'src="../loghi/'),
    # menu e selettore lingua
    ('<nav aria-label="Pagine">', '<nav aria-label="Pages">'),
    ('<a href="#contatti" id="nav-contatti">Contatti</a>', '<a href="#contatti" id="nav-contatti">Contact</a>'),
    ('<a class="lang" href="en/" hreflang="en" lang="en" aria-label="English version">EN</a>', '<a class="lang" href="../" hreflang="it" lang="it" aria-label="Versione italiana">IT</a>'),
    # hero
    ('>Ciao! Sono Tommaso<', ">Hi! I'm Tommaso<"),
    ('data-words="Ciao!|Hey!|What\'s up?|Hola!|Salut!"', 'data-words="Hi!|Hey!|What\'s up?|Ciao!|Hola!"'),
    ('Da bambino aprivo canali YouTube. <span class="mark">Oggi ne ho fatto un mestiere.</span>', 'As a kid I kept starting YouTube channels. <span class="mark">Today it\'s my job.</span>'),
    ("Oggi ho 26 anni, vivo a ", "Today I'm 26, I live in "),
    ('data-tip="dal 2024">Milano</span>', 'data-tip="since 2024">Milan</span>'),
    ('e ho già la testa a Londra. Qui trovi la mia storia, i numeri veri, i miei speech e il modo più veloce per scrivermi.',
     "and my head is already in London. Here you'll find my story, the real numbers, my talks and the quickest way to reach me."),
    ('alt="Tommaso Rosa con lo smartphone in mano"', 'alt="Tommaso Rosa holding a smartphone"'),
    ('<span>docente</span>', '<span>lecturer</span>'),
    # chi sono
    ('>cosa faccio e chi sono<', '>what I do and who I am<'),
    ("Il pesce fuor d'acqua di casa.", 'The odd one out at home.'),
    ("In una famiglia che con internet non c'entrava niente, io passavo i pomeriggi su YouTube ad aprire canali. Nessuno mi aveva spiegato come si fa, così ho imparato provando, sbagliando e riprovando. È ancora il mio metodo.",
     "I grew up in a family that had nothing to do with the internet, and I spent my afternoons on YouTube starting channels. Nobody had shown me how, so I learned by trying, getting it wrong and trying again. It's still how I work."),
    ("Oggi sono Co-Founder e CEO di Makerloop. Costruiamo la comunicazione dei brand che vogliono parlare ai giovani, dalla strategia ai social, dalle campagne all'identità visiva, fino ai video.",
     "Today I'm Co-Founder and CEO of Makerloop. We build communication for brands that want to talk to young people, from strategy to social media, from campaigns to visual identity and video."),
    ('In più di sei anni ho lavorato con brand come Conad, Adidas, Samsung, TikTok e Honor, e ho visto da vicino cosa fa funzionare la comunicazione e cosa no.',
     "In more than six years I've worked with brands like Conad, Adidas, Samsung, TikTok and Honor, and seen up close what makes communication work and what doesn't."),
    ("C'è un'abitudine del mio settore che non sopporto: il pacchetto uguale per tutti, con il cliente costretto ad adattarsi. Io lavoro al contrario. Parto dall'azienda, dalla sua storia e dalle persone che vuole raggiungere, e solo dopo decido cosa fare.",
     "There's a habit in my industry I can't stand: the one-size-fits-all package, with the client forced to adapt. I work the other way round. I start from the company, its story and the people it wants to reach, and only then decide what to do."),
    ('Ho tre regole su cui non tratto: trasparenza, sincerità ed etica. Per questo non compro follower, non prometto scorciatoie e non lavoro con chi vende guadagni facili.',
     "I have three rules I don't negotiate on: transparency, honesty and ethics. That's why I don't buy followers, I don't promise shortcuts and I don't work with people who sell easy money."),
    # timeline
    ('La mia storia, tappa per tappa', 'My story, step by step'),
    ('scorri →', 'swipe →'),
    ('aria-label="Tappa precedente"', 'aria-label="Previous step"'),
    ('aria-label="Tappa successiva"', 'aria-label="Next step"'),
    ('aria-label="Timeline: le tappe della mia storia"', 'aria-label="Timeline: the steps of my story"'),
    ('Nasco a Pesaro, in una famiglia lontanissima dal mondo che avrei scelto.', "Born in Pesaro, Italy, into a family miles away from the world I'd end up choosing."),
    ('<span class="tl-yr">Da bambino</span>', '<span class="tl-yr">As a kid</span>'),
    ('Apro il mio primo canale YouTube. Poi un secondo, poi un terzo.', 'I start my first YouTube channel. Then a second, then a third.'),
    ('<span class="tl-yr">Superiori</span>', '<span class="tl-yr">High school</span>'),
    ('Studio informatica, ma la testa è già dietro una fotocamera.', 'I study IT, but my head is already behind a camera.'),
    ("Primo lavoro vero, come commerciale in un'azienda vicino casa.", 'First real job, in sales at a company near home.'),
    ('Arriva il lockdown. Con tutto quel tempo libero scopro le ads e i social, e non smetto più.', 'Lockdown hits. With all that free time I discover ads and social media, and I never stop.'),
    ('Lascio il posto fisso e mi metto in proprio.', 'I quit my steady job and go freelance.'),
    ('Mi trasferisco a Milano, ed è lì che cambia tutto.', "I move to Milan, and that's where everything changes."),
    ('<p>Fondo Makerloop.</p>', '<p>I found Makerloop.</p>'),
    ('<span class="tl-yr">Prossima tappa</span>', '<span class="tl-yr">Next stop</span>'),
    ('Londra. E Makerloop viene con me.', 'London. And Makerloop is coming with me.'),
    # dove sono, dove vado
    ('>dove sono, dove vado<', ">where I am, where I'm going<"),
    ('Milano mi ha cambiato. Londra è il prossimo obiettivo.', 'Milan changed me. London is the next goal.'),
    ('Nel 2024 ho lasciato Pesaro per Milano. Sapevo che il lavoro che volevo fare passava da lì, e avevo ragione: è stata la svolta vera, nella vita prima ancora che nel lavoro. Un anno dopo è nata Makerloop.',
     'In 2024 I left Pesaro for Milan. I knew the work I wanted to do ran through there, and I was right: it was the real turning point, in life even before work. A year later Makerloop was born.'),
    ('Adesso la prossima tappa ha un nome e una scadenza: Londra, entro il 2028. Voglio portarci Makerloop e farla diventare un\'agenzia internazionale, senza perdere il modo di lavorare che ci ha portato fin qui.',
     'Now the next step has a name and a deadline: London, by 2028. I want to take Makerloop there and turn it into an international agency, without losing the way of working that got us here.'),
    ('Non so ancora come andrà, ma so che lo racconterò passo dopo passo, nei vlog del venerdì.', "I don't know yet how it will go, but I'll share it step by step in my Friday vlogs."),
    ('aria-label="Mappa del percorso: Pesaro nel 2000, Milano nel 2024, Londra entro il 2028"', 'aria-label="Map of the journey: Pesaro in 2000, Milan in 2024, London by 2028"'),
    ('>Milano</text>', '>Milan</text>'),
    ('>Londra</text>', '>London</text>'),
    ('>entro il 2028</text>', '>by 2028</text>'),
    # Makerloop
    ('>la mia agenzia<', '>my agency<'),
    ("L'ho fondata nel 2025 per unire i puntini della presenza online dei brand. Social, ads, sito e video di solito lavorano ognuno per conto suo: noi li facciamo funzionare insieme. Prima la struttura, poi il contenuto.",
     "I founded it in 2025 to connect the dots of a brand's online presence. Social, ads, website and video usually each do their own thing: we make them work together. Structure first, then content."),
    ('<span>Strategia</span>', '<span>Strategy</span>'),
    ('<span>Campagne ads</span>', '<span>Ad campaigns</span>'),
    ('<span>Siti web</span>', '<span>Websites</span>'),
    ('Scopri Makerloop', 'Discover Makerloop'),
    # brand
    ('>brand con cui ho lavorato<', ">brands I've worked with<"),
    ('aria-label="Brand con cui ho lavorato"', 'aria-label="Brands I\'ve worked with"'),
    ('Si sono fidati.', 'They trusted me.'),
    # numeri
    ('>i miei numeri<', '>my numbers<'),
    ('I numeri, quelli veri.', 'The numbers. The real ones.'),
    ('Niente follower comprati e niente percentuali gonfiate: solo quello che è successo davvero.', 'No bought followers and no inflated percentages: just what actually happened.'),
    ('>passa sopra<', '>hover<'),
    ('Le visualizzazioni generate con i contenuti che ho creato per i brand.', "Views generated by the content I've created for brands."),
    ('Mezzo miliardo di volte in cui qualcuno si è fermato a guardare.', 'Half a billion times someone stopped scrolling to watch.'),
    ('>Molto.<', '>A lot.<'),
    ("Il fatturato che ho aiutato a portare ai miei clienti. Un esempio: un'azienda ferma da anni intorno ai 5 milioni è arrivata a 9 in poco più di un anno.",
     "The revenue I've helped bring to my clients. One example: a company stuck at around €5 million for years reached €9 million in just over a year."),
    ('Il totale resta tra me e loro. I risultati, invece, si vedono.', 'The total stays between us. The results, though, speak for themselves.'),
    ('Gli anni di esperienza sul campo, prima da freelance e poi da founder.', 'Years of hands-on experience, first as a freelancer, then as a founder.'),
    ('Tutto è iniziato con il tempo libero del lockdown del 2020.', 'It all started with the free time of the 2020 lockdown.'),
    ('Gli euro investiti in ads per i miei clienti.', 'Euros invested in ads for my clients.'),
    ('Budget veri, gestiti come se fossero miei.', 'Real budgets, managed as if they were my own.'),
    # speech
    ('<div class="kicker">speech</div>', '<div class="kicker">talks</div>'),
    ('Parlare in pubblico.', 'Public speaking.'),
    ('In aula o davanti a una platea, in italiano o in inglese. Porto quello che vedo ogni giorno lavorando con i brand, senza slide piene di teoria.',
     'In a classroom or on stage, in Italian or English. I bring what I see every day working with brands, without slides full of theory.'),
    ('Perché la comunicazione a pacchetto non funziona', "Why one-size-fits-all communication doesn't work"),
    ('Come un brand si fa ascoltare dalla Gen Z', 'How a brand gets Gen Z to listen'),
    ("L'AI nel lavoro del social media manager", "AI in a social media manager's work"),
    ('>Novembre 2026<', '>November 2026<'),
    ('<h3>Evento SayToo</h3>', '<h3>SayToo event</h3>'),
    ("Ho raccontato cosa cambia nella vita di un content creator quando al suo fianco c'è un social media manager. E anche i lati meno belli di questo lavoro, quelli di cui di solito non parla nessuno.",
     "I talked about what changes in a content creator's life when there's a social media manager by their side. And about the less glamorous sides of the job, the ones nobody usually talks about."),
    ('>Ottobre 2025<', '>October 2025<'),
    ("Il mio primo speech in inglese, sull'AI per i social media manager. Avevo un'ansia incredibile, e lo rifarei domani.", "My first talk in English, on AI for social media managers. I was incredibly nervous, and I'd do it again tomorrow."),
    ('Quattro ore di lezione insieme a Fabrizio San Biagio. A fine giornata è stata definita "la miglior lezione del corso finora".',
     'A four-hour class alongside Fabrizio San Biagio. At the end of the day it was called "the best lesson of the course so far".'),
    ('IT · docenza', 'IT · lecture'),
    ('>A 23 anni<', '>At 23<'),
    ("La prima volta dall'altra parte della cattedra, davanti a una quarantina di persone. È andata molto meglio di quanto temessi.", 'My first time on the other side of the desk, in front of about forty people. It went much better than I feared.'),
    ('Cerchi qualcuno per il tuo evento o il tuo podcast?', 'Looking for someone for your event or podcast?'),
    ('Invitami <b>', 'Invite me <b>'),
    # contenuti
    ('<div class="kicker">contenuti</div>', '<div class="kicker">content</div>'),
    ('Il dietro le quinte.', 'Behind the scenes.'),
    ("Sto costruendo un'agenzia e lo racconto mentre succede, con le giornate buone, quelle storte e i numeri di entrambe.", "I'm building an agency and sharing it as it happens: the good days, the bad ones and the numbers from both."),
    ('Weekly Vlog su YouTube', 'Weekly Vlog on YouTube'),
    ('Ogni venerdì alle 11 esce una settimana della mia vita da founder, senza tagliare le parti difficili.', 'Every Friday at 11am, a week of my life as a founder, hard parts included. In Italian.'),
    ('Ogni venerdì alle 11', 'Every Friday at 11am'),
    ("Guarda l'ultimo", 'Watch the latest'),
    ('Seguimi <b>', 'Follow me <b>'),
    ('Storie dal lavoro con i clienti e opinioni sul mestiere.', 'Stories from working with clients and opinions on the craft.'),
    ('Qui, invece di raccontare gli altri, racconto la mia vita tra lavoro, viaggi e problemi.', "Here, instead of telling other people's stories, I share my own life: work, travel and problems."),
    # parliamone
    ('<div class="kicker">parliamone</div>', '<div class="kicker">let\'s talk</div>'),
    ('Parliamone.', "Let's talk."),
    ("Hai un brand da far crescere, un palco da riempire o un'idea su cui vuoi un parere sincero? Partiamo da lì.", "Got a brand to grow, a stage to fill or an idea you'd like an honest opinion on? Let's start there."),
    ('Vai ai contatti <b>', 'Get in touch <b>'),
    # contatti
    ('<div class="kicker">contatti</div>', '<div class="kicker">contact</div>'),
    ('Facciamo due chiacchiere.', "Let's have a chat."),
    ("Un progetto, un evento, un podcast o anche solo un'idea che ti gira in testa da un po': raccontamela in due righe e ci sentiamo.",
     "A project, an event, a podcast or just an idea that's been on your mind for a while: tell me about it in a couple of lines and we'll talk."),
    ('Eventi, podcast e collaborazioni', 'Events, podcasts and collaborations'),
    ('Scrivimi da qui', 'Write to me here'),
    ('>Nome e cognome<', '>Full name<'),
    ('<legend>Di cosa si tratta</legend>', "<legend>What's it about</legend>"),
    ('Evento o podcast', 'Event or podcast'),
    ('value="Collaborazione"><span>Collaborazione</span>', 'value="Collaboration"><span>Collaboration</span>'),
    ('Progetto per un brand', 'Brand project'),
    ('value="Altro"><span>Altro</span>', 'value="Other"><span>Other</span>'),
    ('>Messaggio</label>', '>Message</label>'),
    ('placeholder="Raccontami in due righe cosa hai in mente"', 'placeholder="Tell me in a couple of lines what you have in mind"'),
    ('<span>Ho letto l\'<a href="privacy.html">informativa privacy</a> e acconsento al trattamento dei miei dati per ricevere una risposta.</span>',
     '<span>I have read the <a href="privacy.html">privacy policy</a> and agree to my data being processed so I can get a reply.</span>'),
    ('value="Nuovo messaggio da tommasorosa.com"', 'value="New message from tommasorosa.com (EN)"'),
    ('Invia messaggio <b>', 'Send message <b>'),
    ('Comunicazione per la tua azienda', 'Communication for your company'),
    ('Lavora con Makerloop', 'Work with Makerloop'),
    ("Se cerchi un'agenzia che costruisca la comunicazione del tuo brand, sul sito di Makerloop trovi come lavoriamo e come contattarci.",
     "If you're looking for an agency to build your brand's communication, the Makerloop website explains how we work and how to reach us."),
    ('aria-label="Profili"', 'aria-label="Profiles"'),
    # testi nel codice
    ("var lines=['','','ehi','così mi fai il solletico','ok, ora basta','va bene, hai vinto: ciao 👋']", "var lines=['','','hey','that tickles','okay, enough now','fine, you win: hi 👋']"),
    ("e.textContent='tocca';", "e.textContent='tap';"),
    ("'A Milano sono le '", "'In Milan it is '"),
    ("say('Controlla i campi evidenziati: mancano o non sono validi.','err')", "say('Check the highlighted fields: they are missing or not valid.','err')"),
    ("say('Per inviare il messaggio serve il consenso.','err')", "say('Please tick the consent box to send your message.','err')"),
    ("say('Il form non è ancora collegato: per ora scrivimi su LinkedIn.','err')", "say('The form is not connected yet: for now, message me on LinkedIn.','err')"),
    ("say('Invio in corso…')", "say('Sending…')"),
    ("say('Messaggio arrivato. Ti rispondo il prima possibile.','ok')", "say('Message received. I will get back to you as soon as I can.','ok')"),
    ("say('Non sono riuscito a inviarlo. Riprova tra poco oppure scrivimi su LinkedIn.','err')", "say('I could not send it. Please try again shortly or message me on LinkedIn.','err')"),
]

en = it
missing = []
for a, b in T:
    if a not in en:
        missing.append(a)
    en = en.replace(a, b)
if missing:
    raise SystemExit('Testi non trovati in index.html (aggiorna make_en.py):\n- ' + '\n- '.join(m[:90] for m in missing))

os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8').write(en)
print('creata en/index.html')
