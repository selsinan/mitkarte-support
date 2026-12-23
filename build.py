"""Run python3 build.py after changing the template or the three copy columns."""
from pathlib import Path
from html import escape
import os

os.chdir(Path(__file__).resolve().parent)
copy = """Kartigel ile Almanca öğren|Learn German with Kartigel|Deutsch lernen mit Kartigel
Almanca, günlük hayatın içinde.|German for everyday life.|Deutsch für den Alltag.
Fırındasın. Kasadaki görevli sana bakıyor. Kartla ödemek istediğini Almanca nasıl söylersin?|You’re at the bakery. The cashier looks up. How do you ask to pay by card in German?|Du stehst beim Bäcker an der Kasse. Wie sagst du, dass du mit Karte zahlen möchtest?
Bir deyim dene|Try an idiom|Redewendung üben
Kartla lütfen.|By card, please.|Ich möchte mit Karte bezahlen.
Kartigel fırında kartla ödeme yapıyor|Kartigel paying by card at the bakery|Kartigel bezahlt in der Bäckerei mit Karte
Fırın|Bakery|Bäckerei
Kartigel yağmurda şemsiyesini tutuyor|Kartigel holding an umbrella in the rain|Kartigel mit einem Schirm im Regen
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
MitKarte şu anda iPhone’da kapalı beta aşamasında. Kısa Almanca diyaloglar için YouTube’da, yeni dersler ve haberler için Instagram’da buluşalım.|MitKarte is in closed beta on iPhone. Watch short German conversations on YouTube and follow us on Instagram for lessons and news.|MitKarte ist in der geschlossenen Betaphase für das iPhone. Auf YouTube findest du kurze Dialoge auf Deutsch, auf Instagram neue Lektionen und Neuigkeiten.
Instagram’da takip et|Follow on Instagram|Auf Instagram folgen
Destek|Support|Hilfe
Gizlilik|Privacy|Datenschutz
Dil|Language|Sprache
Kartigel el sallıyor|Kartigel waving|Kartigel winkt
Arkadaş daveti|Friend invitation|Freundschaftseinladung
MitKarte yüklüyse daveti açıp arkadaş ekleyebilirsin. Henüz yüklemediysen arkadaşından beta daveti iste. Kurulumdan sonra aynı bağlantıya dokun.|Open this invitation in MitKarte to add your friend. If you don’t have the app, ask your friend for a beta invite. Tap the original link again after installation.|Öffne die Einladung in MitKarte, um die Person hinzuzufügen. Wenn du die App noch nicht hast, bitte um eine Beta-Einladung. Tippe nach der Installation erneut auf den ursprünglichen Link.
MitKarte’de aç|Open in MitKarte|In MitKarte öffnen
YouTube’da izle|Watch on YouTube|Auf YouTube ansehen
""".splitlines()
ig='https://www.instagram.com/mitkarte.app/'
yt='https://www.youtube.com/@MitKarteApp'
langs=[('tr','','🇹🇷','Türkçe'),('en','-en','🇬🇧','English'),('de','-de','🇩🇪','Deutsch')]
for i,(lang,suffix,_,_) in enumerate(langs):
    t=[escape(row.split('|')[i]) for row in copy]
    nav=''.join(f'<a href="index{s}.html" hreflang="{l}" lang="{l}" title="{n}" aria-label="{n}"'+(' aria-current="page"' if lang==l else '')+f'>{f}</a>' for l,s,f,n in langs)
    faq=''.join(f'<details{" open" if j==16 else ""}><summary>{t[j]}</summary><p>{t[j+1]}</p></details>' for j in (16,18,20))
    answers=''.join(f'<button type="button" lang="{lang}"><b>{k}</b> {t[j]}</button>' for j,k in enumerate("ABC",10))
    Path(f'index{suffix}.html').write_text(f"""<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MitKarte · {t[0]}</title><meta name="description" content="{t[1]} {t[17]}">
<meta property="og:image" content="https://mitkarte.app/media/Cover.webp">
<link rel="icon" href="media/Icon.webp"><link rel="stylesheet" href="home.css">
<link rel="stylesheet" href="measurement.css"><script defer src="measurement.js"></script>
</head><body>
<header class="wrap"><nav aria-label="{t[27]}">{nav}</nav><div class="logo"><img src="media/Icon.webp" alt="">MitKarte</div>
<div class="social">
<a href="{ig}" aria-label="Instagram"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="6"/><circle cx="12" cy="12" r="4.5"/><circle cx="17.7" cy="6.3" r="1.25" fill="currentColor" stroke="none"/></svg><span>Instagram</span></a>
<a href="{yt}" aria-label="YouTube"><svg width="24" height="20" viewBox="0 0 24 20" aria-hidden="true"><rect y="1.5" width="24" height="17" rx="5" fill="#e00"/><path d="M10 6.5 16 10 10 13.5Z" fill="white"/></svg><span>YouTube</span></a>
</div></header>
<main>
<aside class="invitation wrap" hidden>
<img src="media/Profile.webp" width="88" alt="">
<div><small>{t[29]}</small><strong></strong><p>{t[30]}</p></div>
<div><a class="cta" id="open">{t[31]} <span aria-hidden="true">↗</span></a><p><a id="legacy">{['Önceki sürümde aç','Open in previous version','In vorheriger Version öffnen'][i]}</a></p></div>
</aside>
<section class="hero wrap">
<div><div class="eyebrow">{t[1]}</div>
<h1 lang="de">Mit Karte,<br><em>bitte!<svg viewBox="0 0 310 36" aria-hidden="true"><path d="M6 28Q127 -5 303 18Q163 10 69 32" stroke="currentColor" fill="none" stroke-width="6" stroke-linecap="round"/></svg></em></h1>
<p>{t[2]}</p><a class="cta" href="#lumi">{t[3]} <span>↓</span></a>
<span class="note">iPhone · A1 → C2</span></div>
<figure class="photo"><img src="media/Cover.webp" fetchpriority="high" alt="{t[5]}">
<svg class="stamp" viewBox="0 0 120 120" aria-hidden="true">
<path fill="#ffe763" d="M60 0 70 9 83 5 89 17 103 18 104 32 116 38 111 51 120 60 111 70 116 83 104 89 102 103 89 104 83 116 70 111 60 120 50 111 37 116 31 104 17 102 16 89 4 83 9 70 0 60 9 50 4 37 16 31 17 17 31 16 37 4 50 9Z"/>
<circle cx="60" cy="60" r="44" stroke="#172852" stroke-width="1.5" stroke-dasharray="3 3" fill="none"/>
<g text-anchor="middle" fill="#172852" font-weight="900"><text x="60" y="46" font-size="12">HALLO!</text><text x="60" y="72" font-size="17">Kartigel</text><text x="60" y="89" font-size="12">★</text></g></svg>
<figcaption><span class="caption">01 / {t[6]}</span><span>{t[4]}</span></figcaption></figure>
</section>
<section class="blue" id="lumi"><div class="wrap quiz">
<img src="media/Rain.webp" alt="{t[7]}">
<div><small>02 / {t[8]}</small><h2 lang="de">Du hast mich im Regen stehen lassen!</h2><p>{t[9]}</p>
<div class="answers">{answers}</div><p role="status" id="answer"></p></div></div></section>
<section class="wrap learn"><div><small>03 / MITKARTE</small><h2>{t[15]}</h2></div><div>{faq}</div></section>
<section class="end"><div class="wrap"><img src="media/Profile.webp" alt="{t[28]}" loading="lazy"><div><h2>{t[22]}</h2><p>{t[23]}</p>
<div class="social-actions">
<a class="cta" href="{ig}">{t[24]} <span aria-hidden="true">↗</span></a>
<a class="cta" href="{yt}">{t[32]} <span aria-hidden="true">↗</span></a>
</div></div></div></section>
</main><footer class="wrap"><span>© MitKarte · RevHill Global Holdings LLC</span><a href="support{suffix}.html">{t[25]}</a><a href="privacy{suffix}.html">{t[26]}</a><a href="mailto:hallo@mitkarte.app">hallo@mitkarte.app</a></footer>
<script>
function showInvite() {{
 const banner = document.querySelector('.invitation');
 const handle = /^#invite[/]([a-z0-9_]{{3,24}})$/.exec(location.hash)?.[1];
 banner.hidden = !handle;
 banner.querySelector('strong').textContent = handle ? '@' + handle : '';
 const open = banner.querySelector('#open');
 const legacy = banner.querySelector('#legacy');
 if (handle) legacy.href = 'mitkarte://friend/' + handle;
 else legacy.removeAttribute('href');
 if (handle) open.href = 'com.mitkarte.app://friend/' + handle;
 else open.removeAttribute('href');
 document.querySelectorAll('nav a').forEach(link => link.hash = handle ? location.hash : '');
}}
showInvite();
addEventListener('hashchange', showInvite);
const buttons=document.querySelectorAll('.answers button');
buttons.forEach((b,i)=>b.onclick=()=>{{
 buttons.forEach(x=>delete x.dataset.state);
 b.dataset.state=i===1?'right':'wrong';
 document.querySelector('#answer').textContent=i===1?"{t[13]}":"{t[14]}";
}});
</script></body></html>""", encoding='utf-8')
