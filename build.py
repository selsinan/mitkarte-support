"""Run python3 build.py after changing the template or the three copy columns."""
from pathlib import Path
from html import escape
import os

os.chdir(Path(__file__).resolve().parent)
copy = """Kartigel ile Almanca öğren|Learn German with Kartigel|Deutsch lernen mit Kartigel
Almanca, günlük hayatın içinde.|German for everyday life.|Deutsch für den Alltag.
Fırındasın. Kasadaki görevli sana bakıyor. Kartla ödemek istediğini Almanca nasıl söylersin?|You’re at the bakery. The cashier looks up. How do you ask to pay by card in German?|Du stehst beim Bäcker an der Kasse. Wie sagst du, dass du mit Karte zahlen möchtest?
Bir deyim dene|Try an idiom|Redewendung üben
Kartla, lütfen!|By card, please.|Mit Karte, bitte!
Kartigel fırında kartla ödeme yapıyor|Kartigel paying by card at the bakery|Kartigel bezahlt in der Bäckerei mit Karte
Fırın|Bakery|Bäckerei
Kartigel yağmurda durakta bekliyor|Kartigel waiting at a bus stop in the rain|Kartigel wartet im Regen an der Bushaltestelle
DEYİMLER|IDIOMS|REDEWENDUNGEN
Kartigel arkadaşına ev taşırken yardım sözü verdi ama gelmedi. Arkadaşı ne demek istiyor?|Kartigel promised to help a friend move but never showed up. What does the friend mean?|Kartigel hat versprochen, beim Umzug zu helfen. Dann kommt er nicht. Was meint sein Freund?
Beni yağmura çağırdın.|You invited me out in the rain.|Du hast mich in den Regen eingeladen.
Beni yüzüstü bıraktın.|You let me down.|Du hast mich im Stich gelassen.
Bana şemsiyeni verdin.|You lent me your umbrella.|Du hast mir deinen Schirm geliehen.
Doğru! Birini zor anında yalnız bırakmak için bu deyimi kullanırsın.|Exactly! Use this expression when someone leaves you without help when you need it.|Genau! Das sagt man, wenn jemand in einer schwierigen Situation nicht hilft.
Kartigel yardım sözü vermişti. Arkadaşı şimdi tek başına. Bir daha dene.|Kartigel promised to help. Now the friend is on their own. Try again.|Kartigel wollte helfen. Jetzt ist sein Freund allein. Versuch es noch einmal.
Bugün ne çalışalım?|What shall we practise today?|Was üben wir heute?
Kendi kelime kartların|Your own flashcards|Deine eigenen Lernkarten
Defterinden bir kalıp seç. Kendi örneğini yaz, telaffuzunu dinle ve tekrar listene ekle.|Pick a phrase from your notebook. Add an example, listen to the pronunciation and review it later.|Wähle einen Ausdruck aus deinem Heft. Ergänze ein Beispiel, hör dir die Aussprache an und wiederhole die Karte später.
Örneklerle gramer|Grammar in context|Grammatik mit Beispielen
A1’den C2’ye 80 konuyu örneklerle çalış. On sorudan altısını doğru yanıtlayınca tamamlanma işaretini kazanırsın.|Explore 80 topics from A1 to C2. Answer six out of ten questions correctly to earn a check mark.|Übe 80 Themen von A1 bis C2. Für sechs richtige Antworten von zehn bekommst du ein Häkchen.
Sınav provası|Exam practice|Prüfungstraining
Bir bölümü seç veya süreli denemeye gir. Konuşma dökümünü düzelt ve örnek yanıtlarla karşılaştır. Açık yanıtların puanı tahminidir.|Choose one section or take a timed mock exam. Correct your transcript and compare it with sample answers. Open responses receive estimated scores.|Übe einen Teil oder absolviere eine Prüfung auf Zeit. Korrigiere dein Transkript und vergleiche es mit Beispielantworten. Offene Antworten werden geschätzt.
Kartigel’le tanış.|Meet Kartigel.|Lerne Kartigel kennen.
MitKarte artık App Store’da.|MitKarte is now on the App Store.|MitKarte ist jetzt im App Store.
Instagram’da takip et|Follow on Instagram|Auf Instagram folgen
Destek|Support|Hilfe
Gizlilik|Privacy|Datenschutz
Dil|Language|Sprache
Kartigel el sallıyor|Kartigel waving|Kartigel winkt
Arkadaş daveti|Friend invitation|Freundschaftseinladung
MitKarte yüklüyse daveti aç. Yüklü değilse uygulamayı App Store’dan indir ve kurulumdan sonra aynı davet bağlantısına tekrar dokun.|Open the invitation in MitKarte. If needed, download the app from the App Store and tap the same invitation link again after installation.|Öffne die Einladung in MitKarte. Falls nötig, lade die App aus dem App Store und tippe nach der Installation erneut auf denselben Einladungslink.
MitKarte’de aç|Open in MitKarte|In MitKarte öffnen
YouTube’da izle|Watch on YouTube|Auf YouTube ansehen
""".splitlines()
ig='https://www.instagram.com/mitkarte.app/'
yt='https://www.youtube.com/@MitKarteApp'
langs=[('tr','','🇹🇷','Türkçe'),('en','-en','🇬🇧','English'),('de','-de','🇩🇪','Deutsch')]

# One key and three translations per row, in the same order as langs.
phrases = """cards|Kelime kartları|Flashcards|Wortkarten
idioms|Deyimler|Idioms|Redewendungen
notes|Defter tara|Scan notes|Heft scannen
exam|Sınav provası|Exam practice|Prüfungstraining
us|Hikâyemiz|Our story|Unsere Geschichte
hero|Günlük hayatta Almanca|Everyday German|Deutsch im Alltag
lead|Fırındasın. Kasiyer nasıl ödemek istediğini soruyor. Kartigel’le dinle, sonra sen söyle.|You’re at the bakery. The cashier asks how you’d like to pay. Listen with Kartigel, then say it yourself.|Du stehst beim Bäcker. Wie möchtest du bezahlen? Hör mit Kartigel zu und sprich die Antwort nach.
hear|Diyaloğu dinle|Play dialogue|Dialog anhören
stop|Durdur|Stop|Stopp
try|Kartları dene|Try the cards|Karten testen
bakery|Fırında|At the bakery|Beim Bäcker
phone|iPhone için|For iPhone|Fürs iPhone
level|Seviye|Level|Niveau
play|Almanca dinle|Listen in German|Auf Deutsch anhören
fail|Ses çalınamadı. Tekrar dene.|Audio unavailable. Try again.|Ton nicht verfügbar. Versuch es noch einmal.
deck|Fırından üç kelime|Three words from the bakery|Drei Wörter aus der Bäckerei
turn|Kartı çevir|Flip the card|Karte umdrehen
back|Almancasını gör|Show German|Deutsch anzeigen
see|Anlamını tahmin et, kartı çevir ve telaffuzunu dinle.|Guess the meaning, flip the card and listen to the word.|Rate die Bedeutung, dreh die Karte um und hör dir das Wort an.
roll|küçük ekmek|bread roll|kleines Brot
coffee|kahve|coffee|heißes Getränk aus Kaffeebohnen
card|banka kartı|payment card|Karte zum Bezahlen
rollEg|Bir tane taze ekmek alayım.|I’ll take a fresh bread roll.|ein frisches Brötchen
coffeeEg|Bir fincan kahve, lütfen!|A cup of coffee, please!|eine Tasse Kaffee
cardEg|Kartla ödüyorum.|I’m paying by card.|mit der Karte zahlen
quiz|Kartigel taşınırken arkadaşı yardıma gelecekti. Bütün kolileri tek başına taşıyan Kartigel şimdi ona ne diyor?|A friend promised to help Kartigel move. Kartigel carried every box alone. What is he telling his friend?|Ein Freund wollte Kartigel beim Umzug helfen. Kartigel musste alle Kisten allein tragen. Was meint er mit diesem Satz?
hint|İpucu: Arkadaşı sözünü tutmadı. Bir daha dene.|Hint: The friend broke a promise. Try again.|Tipp: Sein Freund hat sein Versprechen nicht gehalten. Versuch es noch einmal.
yes|Bildin! Birini zor anında yalnız bırakmak demek.|Exactly! It means leaving someone without help when they need it.|Genau! Es bedeutet, jemanden in einer schwierigen Situation allein zu lassen.
again|Tekrar dene|Try again|Noch einmal
scanTitle|Defterinden bir kart çıkar.|From a notebook to a flashcard.|Vom Heft zur Lernkarte.
scanBody|MitKarte’de sayfayı fotoğrafla, kelimeyi seç ve anlamını kontrol et. Buradaki örnekle nasıl çalıştığını gör.|In MitKarte, photograph a page, pick a word and check its meaning. Try the example here.|Fotografiere in MitKarte eine Seite, wähle ein Wort und prüfe die Bedeutung. Probier hier das Beispiel aus.
scan|Örneği tara|Scan the example|Beispiel scannen
saved|Örnek kart hazır|Sample card ready|Beispielkarte bereit
practiceTitle|Bugün ne çalışalım?|What shall we practise today?|Was üben wir heute?
read|Okuma|Reading|Lesen
listen|Dinleme|Listening|Hören
write|Yazma|Writing|Schreiben
speak|Konuşma|Speaking|Sprechen
examText|Tek bir bölümle başla veya süreli bir deneme çöz. Açık uçlu cevapların puanları tahminidir.|Start with one section or take a timed mock exam. Scores for open-ended answers are estimates.|Übe einen Teil oder mach einen Probetest mit Zeitlimit. Bewertungen offener Antworten sind Schätzungen.
readText|Metni oku, soruları yanıtla ve cevabın ipucunu metinde bul.|Read the passage, answer the questions and find the clues in the text.|Lies den Text, beantworte die Fragen und finde die Hinweise im Text.
listenText|Bir diyalog dinle. Kaçırdığın cümleyi tekrar oynat veya çalışırken hızı düşür.|Listen to a dialogue. Replay a line you missed or slow it down in practice.|Hör dir einen Dialog an. Wiederhole einzelne Sätze oder reduziere beim Üben das Tempo.
writeText|Kısa bir e-posta yaz, ardından örnek yanıtla karşılaştır.|Write a short email and compare it with a sample answer.|Schreib eine kurze E-Mail und vergleiche sie mit einer Beispielantwort.
speakText|Sesli yanıt ver, konuşma dökümünü kontrol et ve örnek kalıpları keşfet.|Answer aloud, review the transcript and explore useful phrases.|Antworte laut, prüfe das Transkript und entdecke passende Redemittel.
replay|Kutlamayı oynat|Play celebration|Animation abspielen
story|İlk cümlemiz kasada başladı.|Our first phrase came from the checkout.|Unser erster Satz fiel an der Kasse.
storyBody|Almanya’da Almanca öğrenirken bazen tek bir cümleye ihtiyacın var. Fırında sıra sana geldiğinde mesela. MitKarte adını o kısacık “Mit Karte, bitte!” anından aldı. Defterindeki kelimeyi bir sonraki alışverişinde rahatça söyleyebilmen için bu uygulamayı yaptık.|Sometimes, learning German in Germany comes down to a single sentence. Like when it’s your turn at the bakery. That little “Mit Karte, bitte!” moment gave MitKarte its name. We built the app to help you use the words in your notebook the next time you shop.|Wer in Deutschland Deutsch lernt, braucht manchmal nur einen einzigen Satz. Zum Beispiel, wenn man beim Bäcker an der Reihe ist. Diesem kleinen „Mit Karte, bitte!“ verdankt MitKarte seinen Namen. Wir wollen, dass du die Wörter aus deinem Heft beim nächsten Einkauf sicher verwenden kannst.
download|App Store’dan indir|Download on the App Store|Im App Store laden
credit|Kartigel görselleri, animasyonları ve Almanca sesler yapay zekâ desteğiyle hazırlandı.|Kartigel illustrations, animations and German audio were created with AI assistance.|Kartigel-Bilder, Animationen und deutsche Stimmen wurden mit KI-Unterstützung erstellt.
menu|Menü|Menu|Menü
""".splitlines()
labels = {}
for row in phrases:
    key, tr, en, de = row.split('|')
    labels[key] = (tr, en, de)

def svg(path):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'

speaker=svg('<path d="M3 9h4l5-4v14l-5-4H3z M16 9q3 3 0 6 M19 6q6 6 0 12"/>')
arrow=svg('<path d="M12 3v17m-7-7 7 7 7-7"/>')
revolve=svg('<path d="M20 10a8 8 0 0 0-14-3L4 10m0-6v6h6M4 14a8 8 0 0 0 14 3l2-3m0 6v-6h-6"/>')
play=svg('<path d="M7 5v14l12-7z" fill="currentColor"/>')
for i,(lang,suffix,flag,language) in enumerate(langs):
    t=[escape(row.split('|')[i]) for row in copy]
    u={k:escape(v[i]) for k,v in labels.items()}
    def audio(key,title):
        return f'<button type="button" class="sound" data-sound="{key}" aria-label="{u["play"]} · {title}">{speaker}</button>'
    nav=''.join(f'<a href="index{s}.html" hreflang="{l}" lang="{l}"'+(' aria-current="page"' if lang==l else '')+f'>{f} {n}</a>' for l,s,f,n in langs)
    links=''.join(f'<a href="#{dest}">{u[key]}</a>' for dest,key in [('cards','cards'),('lumi','idioms'),('notes','notes'),('exam','exam'),('story','us')])
    answers=''.join(f'<button type="button"><b>{k}</b> {t[j]}</button>' for j,k in enumerate("ABC",10))
    cards = ''
    for key,word,example in [('Roll','das Brötchen','Ich nehme ein frisches Brötchen.'),('Coffee','der Kaffee','Eine Tasse Kaffee, bitte!'),('Card','die Karte','Ich zahle mit der Karte.')]:
        label = key.lower()
        cards += f"""<article class="card">
        <button class="flip" aria-pressed="false" aria-label="{u['turn']} · {word}">
        <span class="front"><img src="media/{key}.webp" width="146" height="146" loading="lazy" alt=""><strong lang="de">{word}</strong></span>
        <span class="back" hidden><strong>{u[label]}</strong><span lang="de">{example}</span><span>{u[label+'Eg']}</span></span>
        <span class="turn">{revolve}<span>{u['turn']}</span></span></button>{audio(key,word)}</article>"""
    choices=''
    for key,scene in [('read','reading'),('listen','listening'),('write','writing'),('speak','speaking'),('exam','exam')]:
        choices+=f"""<button data-scene="{scene}" aria-pressed="{str(key=='read').lower()}">{u[key]}</button>
        <p id="{scene}-info"{'' if key=='read' else ' hidden'}>{u[key+'Text']}</p>"""
    Path(f'index{suffix}.html').write_text(f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MitKarte · {t[0]}</title><meta name="description" content="{t[1]} {t[17]}">
<meta property="og:image" content="https://mitkarte.app/media/Cover.webp">
<link rel="icon" href="media/Icon.webp"><link rel="preload" href="media/type/nunito-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="v2.css"><script defer src="v2.js"></script>
<link rel="stylesheet" href="measurement.css"><script defer src="measurement.js"></script>
</head><body data-stop="{u['stop']}" data-fail="{u['fail']}">
<header class="wrap"><a class="brand" href="index{suffix}.html"><img src="media/Icon.webp" alt="" width="44" height="44">MitKarte</a>
<details class="languages"><summary aria-label="{t[27]} · {language}">{flag} {lang.upper()} {svg('<path d="m6 9 6 6 6-6"/>')}</summary><nav>{nav}</nav></details>
<nav class="mainlinks">{links}</nav>
<details class="mobile"><summary aria-label="{u['menu']}">{svg('<path d="M3 6h18M3 12h18M3 18h18"/>')}</summary><nav>{links}</nav></details>
</header>
<main>
<aside class="invitation wrap" hidden>
<img src="media/Profile.webp" width="88" alt="">
<div><small>{t[29]}</small><strong></strong><p>{t[30]}</p></div>
<div><a class="cta" id="open">{t[31]} <span aria-hidden="true">↗</span></a><p><a id="legacy">{['Önceki sürümde aç','Open in previous version','In vorheriger Version öffnen'][i]}</a></p><a class="cta" href="https://apps.apple.com/de/app/mitkarte-deutsch-lernen/id6850357042">{u['download']} ↗</a></div>
</aside>
<section class="hero wrap pair">
<div>
<small><i></i>{u['hero']}</small>
<h1 lang="de">Mit Karte,<br><em>bitte!<svg aria-hidden="true" viewBox="0 0 300 30"><path fill="#ffb932" d="M2 23Q108 -8 297 10L283 18Q155 10 5 30Z"/></svg></em></h1>
<p>{u['lead']}</p>
<div class="actions"><a class="cta" href="https://apps.apple.com/de/app/mitkarte-deutsch-lernen/id6850357042">{u['download']} ↗</a><button class="cta" data-sound="ask pay" aria-label="{u['hear']}">{play}<span>{u['hear']}</span></button><a href="#cards">{u['try']} {arrow}</a></div>
</div>
<figure><div class="photo"><img src="media/Cover.webp" fetchpriority="high" alt="{t[5]}"><b lang="de">Wie möchten Sie bezahlen?</b></div>
<figcaption>{t[4]}</figcaption>
<svg class="stamp" aria-hidden="true" viewBox="0 0 132 132" fill="none" stroke="currentColor">
<circle cx="66" cy="66" r="63" stroke-width="3"/><circle cx="66" cy="66" r="57"/><circle cx="66" cy="66" r="36"/>
<defs><path id="ring" d="M20 66a46 46 0 1 1 92 0"/><path id="lower" d="M14 66a52 52 0 0 0 104 0"/></defs>
<g fill="currentColor" stroke="none" text-anchor="middle" font-size="13" letter-spacing="3" font-weight="1000"><text><textPath href="#ring" startOffset="50%">MITKARTE</textPath></text><text><textPath href="#lower" startOffset="50%">BÄCKEREI</textPath></text></g>
<path d="M55 84C83 72 92 46 77 48S22 87 66 84S70 47 54 48S50 73 77 84" stroke-linecap="round" stroke-width="6"/><path d="M14 65h12m80 0h12" stroke-width="4"/></svg></figure>
</section>
<section id="cards"><div class="wrap"><small>{u['cards']} · A1</small><h2>{u['deck']}</h2><p>{u['see']}</p>
<div class="deck" data-back="{u['back']}" data-front="{u['turn']}">{cards}</div></div></section>
<section id="lumi"><div class="wrap pair">
<video class="idiom-film" controls playsinline preload="none" poster="media/rain-example.jpg" aria-label="{t[7]}" src="media/rain-example.mp4"><track kind="captions" src="media/rain-de.vtt" srclang="de" label="Deutsch" default></video>
<div><small>{u['idioms']}</small><h2 lang="de">jemanden im Regen stehen lassen {audio('rain','jemanden im Regen stehen lassen')}</h2>
<p>{u['quiz']}</p><div class="answers">{answers}</div><p id="answer" role="status" data-yes="{u['yes']}" data-hint="{u['hint']}"></p></div></div></section>
<section class="wrap pair" id="notes"><div><small>{u['notes']}</small><h2>{u['scanTitle']}</h2><p>{u['scanBody']}</p>
<button class="cta scan" data-reset="{u['again']}" aria-expanded="false">{u['scan']}</button></div>
<div class="paper"><div lang="de">das Brötchen<br><mark>der Kaffee</mark><br>die Karte</div>
<article hidden><small>{u['saved']}</small><strong lang="de">der Kaffee {audio('Coffee','der Kaffee')}</strong>{u['coffee']}<p lang="de">Eine Tasse Kaffee, bitte!</p></article></div></section>
<section id="exam"><div class="wrap pair"><div><small>A1 – C2</small><h2>{u['practiceTitle']}</h2><div class="skills">{choices}</div>
<details><summary>{t[18]}</summary><p>{t[19]}</p></details></div>
<div class="stage"><video muted playsinline preload="none" poster="media/practice/reading.webp" aria-hidden="true"></video><button>{revolve} {u['replay']}</button></div></div></section>
<section id="story" class="wrap"><small>{u['us']}</small><h2>{u['story']}</h2><p>{u['storyBody']}</p>
<div class="actions"><a class="cta" href="https://apps.apple.com/de/app/mitkarte-deutsch-lernen/id6850357042">{u['download']} ↗</a><a href="{yt}">{play} {t[32]}</a><a href="{ig}">{t[24]} ↗</a></div></section></main>
<footer><div class="wrap"><a href="support{suffix}.html">{t[25]}</a><a href="privacy{suffix}.html">{t[26]}</a><a href="mailto:support@mitkarte.app">support@mitkarte.app</a>
<p>{u['credit']}<br>© 2026 RevHill Global Holdings LLC</p></div></footer>
<div class="error" role="status"></div>
</body></html>""",encoding="utf-8")
