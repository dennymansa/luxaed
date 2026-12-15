#!/usr/bin/env python3
# ET home + ET support pages (meist, kkk, kontakt, privaatsus, tingimused)
import json, html
from build_pages import head, nav, footer, SCRIPTS, write, PHONE, TEL, EMAIL, FB, DOMAIN, partners_marquee, video_block, video_schema, home_video_items, about_page_schema, person_artur_schema, webpage_schema, service_tiles_html, REVIEW_COUNT, EXPERIENCE_YEARS, RECOMMEND_PERCENT, business_schema, website_schema
from gen_et import form_html, faqx, PROCESS
from reviews_data import REVIEWS as ALLREV, card as revcard

def page(path,title,desc,inner,og="/img/luxaed-hero.jpg",sch=None):
    H=head("et",path,title,desc,og_img=og,schema_blocks=sch)
    body=f'''{nav("et",path)}
<main id="main">
{inner}
</main>
<div class="lb" id="lb"><button class="lb-x" aria-label="Sulge">&times;</button><img src="" alt="" id="lbImg"></div>
{footer("et")}
<div class="mob-bar"><a class="btn btn-accent mob-call" href="tel:{TEL}"><svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" style="vertical-align:-3px;margin-right:6px"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>Helista</a></div>
{SCRIPTS}
</body></html>'''
    print("wrote", write(path,H+"\n"+body))

def hero(kicker,h1,lead,img="luxaed-wide-wood",crumb=None):
    cr=''  # visible breadcrumbs removed per request (JSON-LD kept for SEO)
    return f'''<section class="svc-hero"><div class="hero-photo-bg" style="background:url('/img/{img}.webp') center 55%/cover no-repeat"></div>
  <div class="wrap">{cr}<span class="tag">{kicker}</span><h1>{h1}</h1><p class="lead">{lead}</p>
  <div class="hero-btns"><a class="btn btn-accent" href="/#form">Küsi pakkumist →</a><a class="btn btn-ghost" href="tel:{TEL}">Helista {PHONE}</a></div></div></section>'''

# ---------------- ET HOME ----------------
ET_REVIEW_PRIORITY = ("Julika Trefov", "Jevgenia Laksberg")
et_home_reviews = [review for priority_name in ET_REVIEW_PRIORITY for review in ALLREV if review[0] == priority_name]
et_home_reviews += [review for review in ALLREV if review[0] not in ET_REVIEW_PRIORITY]
rev_cards="".join(revcard(i,n,t,meta="Arvustus Facebookis",date="soovitab",more="Vaata Facebookis →") for i,(n,t) in enumerate(et_home_reviews[:9]))

tiles_html=service_tiles_html("et")

AREAS=["Tallinn","Kesklinn","Lasnamäe","Mustamäe","Haabersti","Kristiine","Põhja-Tallinn","Pirita","Nõmme","Viimsi","Maardu","Saue","Keila","Harku","Rae","Harjumaa"]
areas_html="".join(f'<span class="area-pill">{a}</span>' for a in AREAS)

HOME_FAQ=[("Millest sõltub aia ehituse hind?","Hinda mõjutavad aia pikkus ja kõrgus, materjal, pinnas, väravad ning vana aia lammutus. Koos paigaldusega maksab näiteks rullvõrkaed 25–45 €/jm, 3D-paneelaed 30–60 €/jm ja puitaed 65–160 €/jm. Kõik hinnad on hinnalehel, täpse hinna ütleme pärast tasuta mõõdistust."),
 ("Milliseid aedu te valmistate?","Valmistame puitaedu, rullvõrkaedu, 2D/3D-keevisvõrkaedu, metall-lippaedu, varbaedu ja profiilplekk-aedu ning kombineeritud piirdeid. Kui soovitud lahendust nimekirjas ei ole, saatke meile foto või näidis."),
 ("Kuidas toimub aiapostide paigaldus?","Mõõdistame ja märgime aiajoone, kontrollime pinnast ning valime postide sammu ja paigaldussügavuse aia kõrguse ja koormuse järgi. Postiaugud puurime või valmistame ette vastavalt pinnasele, loodime postid ja kinnitame need valitud konstruktsiooni järgi. Vana posti eemaldamise vajaduse lepime kokku mõõdistusel."),
 ("Kas valmistate väravad koos automaatikaga?","Jah. Valmistame liug-, tiib- ja jalgväravad ning valime sõiduväravale sobiva automaatika. Sobiva olemasoleva värava saab automatiseerida pärast konstruktsiooni kontrolli."),
 ("Millistes piirkondades töötate?","Tallinnas ja kogu Harjumaal. Kaugemale kokkuleppel, kirjutage meile."),
 ("Kas teete aedade remonti?","Jah, remondime aedu ja väravaid: sektsioonide ja postide vahetus, väravate reguleerimine, automaatika remont. Remont ja diagnostika algab 90 eurost."),
 ("Kui kaua paigaldus aega võtab?","Täpse ajakava kirjutame pakkumisse pärast mõõdistust, sest see sõltub aia pikkusest, materjalist ja väravatest. Kui aia jaoks kaevatakse sügavamale kui 30 cm, tuleb ehitusteatis koos ehitusprojektiga esitada vähemalt 10 päeva enne tööde algust."),
 ("Kas pean krundil midagi ette valmistama?","Tagage vaba ligipääs tulevasele aiajoonele ja teadke piiripunktide asukohta. Kui krundil on maa-aluseid kaableid või torusid, näidake need mõõdistusel ette."),
 ("Kuidas teiega ühendust saada?","Helistage E–R 9–18 numbril +372 5695 8285, kirjutage luxaed9@gmail.com või jätke päring veebilehel. Vastame ühe tööpäeva jooksul."),
]
# /kkk/ adds questions that belong on the FAQ page only. The contact question
# stays last on both pages.
KKK_ONLY=[("Kas aia ehitamiseks on vaja ehitusteatist?","Enamasti jah: alates 01.08.2026 vajab aed, mille ehitamisel kaevatakse sügavamale kui 30 cm, ehitusteatist ja ehitusprojekti. Teatis esitatakse ehitisregistris vähemalt 10 päeva enne tööde algust ja aia tehnilised andmed anname meie."),
 ("Kas annate tehtud tööle garantii?","Jah. Uute aedade, väravate ja automaatika paigaldusele ning remonttöödele anname 24-kuulise garantii, materjalidele kehtib lisaks tootja garantii. Täpsed tingimused on pakkumises ja lepingus."),
 ("Kuidas toimub tasumine?","Tasumise kord ja viis lepitakse kokku enne tööde algust. Kokkulepitud hinnale ei lisandu midagi ilma teie nõusolekuta."),
]
KKK_FAQ=HOME_FAQ[:-1]+KKK_ONLY+HOME_FAQ[-1:]
# FAQPage schema only on /kkk/; the homepage shows its questions without FAQ markup.
kkk_faq_schema=['<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in KKK_FAQ]},ensure_ascii=False)+'</script>']
lb_schema=[business_schema(), website_schema()]

home_inner=f'''<section class="hero">
  <div class="hero-photo-bg"></div>
  <div class="wrap"><div class="hero-grid"><div>
    <div class="hero-kicker hand">Hei! Vajate uut aeda?</div>
    <div class="hero-trust"><span class="ht-stars">★★★★★</span><span class="ht-score">{RECOMMEND_PERCENT}% soovitab</span><span class="ht-sep">·</span><a class="ht-label" href="{FB}" target="_blank" rel="noopener">{REVIEW_COUNT} arvustust Facebookis</a></div>
    <h1>Aia ehitus ja väravate paigaldus Tallinnas</h1>
    <p class="hero-claim"><em>Tasuta mõõdistus</em></p>
    <div class="hero-btns"><a class="btn btn-accent" href="#form">Küsi pakkumist →</a><a class="btn btn-ghost" href="tel:{TEL}">Helista {PHONE}</a></div>
  </div>{form_html()}</div>
  <div class="hero-stats"><div class="hstat"><b>{RECOMMEND_PERCENT}%</b><span>soovitab Facebookis</span></div><div class="hstat"><b>{REVIEW_COUNT}</b><span>arvustust</span></div><div class="hstat"><b>{EXPERIENCE_YEARS}+</b><span>aastat kogemust</span></div></div></div>
</section>

<section class="info-strip"><div class="wrap"><div class="info-inner">
  <div><span class="tag">Mida me teeme</span><h2 class="info-title">Piirdeaia ehitus Tallinnas ja Harjumaal</h2></div>
  <div><p>Ehitame puit-, metall-, võrk- ja paneelaedu Tallinnas ja Harjumaal. Mõõdistusel vaatame koos üle aiajoone, pinnase ja väravate asukohad. Toome materjali kohale, paigaldame postid ja aiasektsioonid ning reguleerime väravad. Paigaldame ka automaatväravaid ja videodomofone. Eraldi saab tellida aia lintvundamendi valamise ja betoonpostide ehituse.</p></div>
</div></div></section>

<section class="section svc-hide" id="teenused"><div class="wrap"><span class="tag">Meie teenused</span><h2 class="big big--xl">Aiad, väravad ja betoonitööd</h2>
  <p class="lead lead--lg">Valige teenus ja küsige pakkumist. Tuleme kohale, mõõdame töömahu ja arvutame hinna.</p>
  <div class="steps-ph">{tiles_html}</div></div></section>

<div class="mini-cta"><div class="wrap"><span>Ei tea, milline aed sobib?</span>
  <div class="mini-cta-btns"><a class="btn btn-accent" href="#form">Küsi pakkumist →</a><a class="btn btn-ghost" href="tel:{TEL}">Helista {PHONE}</a></div></div></div>

<section class="section"><div class="wrap"><span class="tag">Arvustused Facebookis</span><h2 class="big" style="margin-bottom:32px">Meid usaldatakse Tallinnas ja Harjumaal</h2>
  <div class="gbp-wrap">
    <div class="gbp-panel">
      <div class="gbp-photos"><div class="gbp-photo-main" style="background:url('/img/luxaed-hero-mobile.webp') center/cover"></div>
        <div class="gbp-photo-stack"><div style="background:url('/img/luxaed-svc-wood-mobile.webp') center/cover;flex:1;border-radius:0 12px 0 0"></div><div style="background:url('/img/luxaed-svc-mesh-mobile.webp') center/cover;flex:1;border-radius:0 0 12px 0"></div></div></div>
      <div class="gbp-body">
        <div class="gbp-title-row"><h3 class="gbp-name">Aiad ja väravad LuxAed</h3>
          <svg width="22" height="22" viewBox="0 0 24 24" fill="#1877F2" aria-hidden="true"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.95.93-1.95 1.88v2.26h3.32l-.53 3.49h-2.79V24C19.61 23.1 24 18.1 24 12.07z"/></svg></div>
        <div class="gbp-rating-row"><span class="gbp-stars">★★★★★</span><a class="gbp-cnt" href="{FB}" target="_blank" rel="noopener">{REVIEW_COUNT} arvustust Facebookis</a></div>
        <p class="gbp-type">Aiad, väravad ja automaatika &middot; Tallinn</p>
        <div class="gbp-actions"><a class="gbp-btn" href="{FB}" target="_blank" rel="noopener">Facebook</a><a class="gbp-btn" href="tel:{TEL}">Helista</a></div>
        <div class="gbp-opts"><span><span class="gbp-check">&#10003;</span> Aiad</span><span><span class="gbp-check">&#10003;</span> Väravad</span><span><span class="gbp-check">&#10003;</span> Automaatika</span></div>
        <hr class="gbp-hr">
        <div class="gbp-details"><div class="gbp-row"><span>Tallinn, Harjumaa</span></div><div class="gbp-row"><b style="color:#188038">{RECOMMEND_PERCENT}% soovitab</b></div><div class="gbp-row"><a href="tel:{TEL}" style="color:#1a73e8">{PHONE}</a></div></div>
      </div>
    </div>
    <div class="gbp-reviews">
      <div class="gbp-rev-hd"><span class="gbp-rev-score">{REVIEW_COUNT}</span><div class="gbp-rev-divider"></div><div class="gbp-rev-mid"><div class="gbp-rev-stars">★★★★★</div><div class="gbp-rev-cnt">arvustust Facebookis · soovitavad</div></div><a class="gbp-rev-link" href="{FB}/reviews" target="_blank" rel="noopener">Kõik arvustused →</a></div>
      <div class="rev-carousel" role="region" aria-label="Klientide arvustused Facebookis">
        <button class="rev-arrow rev-prev" type="button" aria-label="Eelmine arvustus">‹</button>
        <div class="rev-viewport"><div class="gbp-rev-list rev-track">{rev_cards}</div></div>
        <button class="rev-arrow rev-next" type="button" aria-label="Järgmine arvustus">›</button>
      </div>
    </div>
  </div></div></section>

<section class="section section--alt"><div class="wrap"><span class="tag">Kuidas töötame</span><h2 class="big">Aia paigaldus: neli lihtsat sammu</h2>{PROCESS}</div></section>
<section class="section"><div class="wrap"><span class="tag">Ausalt hindadest</span><h2 class="big">Aia ja värava hind: mis kuulub sisse ja mis sõltub projektist</h2>
<p class="lead">Näiteks 50 meetrit profiilplekk-aeda koos tavapaigaldusega maksab ligikaudu 3 500–6 750 €. Väravad arvestame eraldi. Võrrelge <a href="/hinnad/">aiatüüpide hindu koos paigaldusega</a>. Teie krundi kohta teeme kirjaliku pakkumise pärast tasuta mõõdistust.</p>
<div class="honest">
  <div class="hon good"><h3>Alati hinna sees</h3><ul><li>Krundi mõõdistamine</li><li>Materjali ja konstruktsiooni konsultatsioon</li><li>Hinnaarvestus enne tööde algust</li><li>Postide ja sektsioonide paigaldus</li><li>Furnituuri paigaldus ja tellitud automaatika seadistamine</li><li>Väravate kontroll pärast paigaldust</li></ul></div>
  <div class="hon bad"><h3>Sõltub projektist</h3><ul><li>Materjali valik (puit, rullvõrk, 2D/3D-keevisvõrk, metall-lipp, varbaed või profiilplekk)</li><li>Aia pikkus ja kõrgus, väravate arv</li><li>Reljeefi keerukus ja aluse ettevalmistus</li><li>Väravaautomaatika ja läbipääsulahendus</li><li>Vana aia lammutus</li></ul></div>
</div></div></section>

<section class="section section--dark svc-hide" id="meist" style="position:relative;overflow:hidden"><div style="position:absolute;inset:0;background:url('/img/luxaed-sunset.webp') center 40%/cover no-repeat;pointer-events:none"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(8,10,16,.95) 0%, rgba(10,12,20,.82) 40%, rgba(12,10,16,.9) 100%);pointer-events:none"></div>
  <div class="wrap" style="position:relative"><span class="tag">Ettevõttest</span><h2 class="big big--xl">Aiad on meie käsitöö.</h2>
  <p class="lead lead--lg">LuxAed. Aedade ja väravate meeskond Tallinnas ja Harjumaal.<br>Puit, rullvõrk, 2D/3D-keevisvõrk, metall-lipp, varbaed, profiilplekk ja väravaautomaatika.<br>Kvaliteetselt ja kokkulepitud hinnaga, mille ütleme enne tööde algust.</p>
  </div></section>

<section class="section"><div class="wrap"><div class="equip">
  <div class="equip-head"><span class="tag">Varustus</span><h2 class="big">Õige tehnika, kogenud meeskond, korralik tulemus.</h2></div>
  <div class="equip-img"><picture><source type="image/webp" srcset="/img/luxaed-w-van.webp"><img src="/img/luxaed-w-van.jpg" width="750" height="563" alt="LuxAedi buss objektil" loading="lazy"></picture></div>
  <div class="equip-body"><ul class="spec">
    <li><b>Postiaugupuur ja pinnasetihendaja</b>: postid saavad kindlalt ja loodi maasse</li>
    <li><b>Keevis- ja lõiketööd kohapeal</b>: teraskarkassid ja väravaraamid</li>
    <li><b>Loodimine ja mõõtmine</b>: sektsioonid ühes joones, ka kaldega krundil</li>
    <li><b>Automaatika ja domofonid</b>: paigaldame, ühendame ja seadistame terviklahendusena</li>
    <li><b>Puhas objekt</b>: koristame enda järelt ja anname krundi korras üle</li>
  </ul></div></div></div></section>

<section class="section"><div class="wrap"><span class="tag">Galerii</span><h2 class="big">Meie aedade ja väravate näited</h2><p class="lead">Tehtud tööde päris fotod. Vajutage pildile, et see avada.</p>
  <div class="gal" id="gal">
    <a href="/img/luxaed-svc-wood.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-svc-wood.webp"><img src="/img/luxaed-svc-wood.jpg" alt="Puitaed teraskarkassil" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-svc-gates.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-svc-gates.webp"><img src="/img/luxaed-svc-gates.jpg" alt="Puidust lükandvärav automaatikaga" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-w-mesh-1.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-w-mesh-1.webp"><img src="/img/luxaed-w-mesh-1.jpg" alt="3D-keevisvõrkaed" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-w-lippaed-1.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-w-lippaed-1.webp"><img src="/img/luxaed-w-lippaed-1.jpg" alt="Metall-lippaed" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-g1.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-g1.webp"><img src="/img/luxaed-g1.jpg" alt="Puitaed ja lükandvärav" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-w-gates-green.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-w-gates-green.webp"><img src="/img/luxaed-w-gates-green.jpg" alt="Tiibväravad keevisvõrktäitega" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-w-gates-graphite.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-w-gates-graphite.webp"><img src="/img/luxaed-w-gates-graphite.jpg" alt="Grafiithallid tiibväravad" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-w-mesh-2.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-w-mesh-2.webp"><img src="/img/luxaed-w-mesh-2.jpg" alt="Roheline 3D-võrkaed" width="600" height="400" loading="lazy"></picture></a>
    <a href="/img/luxaed-w-van.jpg" data-lb="1"><picture><source type="image/webp" srcset="/img/luxaed-w-van.webp"><img src="/img/luxaed-w-van.jpg" alt="LuxAedi buss objektil" width="600" height="400" loading="lazy"></picture></a>
  </div>
  <div style="text-align:center;margin-top:30px"><a class="gal-fb" href="{FB}/photos_by" target="_blank" rel="noopener">Rohkem fotosid meie Facebookis →</a></div></div></section>

{video_block("et")}

<section class="section section--alt svc-hide" id="piirkonnad" aria-label="Teeninduspiirkond"><div class="wrap"><span class="tag">Teeninduspiirkond</span><h2 class="big">Aedade ja väravate paigaldus Tallinnas ja Harjumaal</h2>
  <p class="lead">Aiad, väravad ja automaatika Tallinnas ja kogu Harjumaal.</p><div class="area-pills">{areas_html}</div></div></section>

<section class="section" id="kkk"><div class="wrap"><span class="tag">KKK</span><h2 class="big">Mida enne tellimist küsitakse</h2>{faqx(HOME_FAQ)}</div></section>

<section class="cta-final"><div class="wrap"><h2>Valmis arutama <em>aeda või väravat</em>?</h2>
  <p>Jätke päring või helistage. Tuleme tasuta mõõdistusele ja ütleme täpse hinna.</p>
  <div class="hero-btns"><a class="btn btn-accent" href="#form">Küsi pakkumist →</a><a class="btn btn-ghost" href="tel:{TEL}">Helista {PHONE}</a></div></div></section>'''
page("/","Aia ehitus ja väravate paigaldus Tallinnas | LuxAed","Aia ehitus ja väravate paigaldus Tallinnas ja Harjumaal: rullvõrkaed alates 25 €/jm, 3D-paneelaed alates 30 €/jm, puitaed alates 65 €/jm. Tasuta mõõdistus.", home_inner, sch=lb_schema+video_schema(home_video_items("et"),"et"))
from fence_live import apply_home; apply_home("index.html", "et")  # fence scene as the first screen (15.12.2026)

# ---------------- ET MEIST ----------------
meist=f'''<section class="hero hero--compact">
  <div class="hero-photo-bg" style="background:url('/img/luxaed-hero.webp') center 45%/cover no-repeat"></div>
  <div class="wrap"><div class="hero-grid" style="grid-template-columns:1fr;gap:0"><div>
    <div class="hero-trust"><span class="ht-stars">★★★★★</span><span class="ht-score">{RECOMMEND_PERCENT}% soovitab</span><span class="ht-sep">·</span><a class="ht-label" href="{FB}" target="_blank" rel="noopener">{REVIEW_COUNT} arvustust Facebookis</a></div>
    <h1>Artur Mustafin ja LuxAedi meeskond</h1>
    <p class="lead" style="color:#fff;font-size:16px;line-height:1.55;margin-top:16px;max-width:720px">Artur Mustafin on Tallinnas ja Harjumaal aedu ja väravaid ehitanud üle {EXPERIENCE_YEARS} aasta. Tutvuge meeskonna tööga ja vaadake fotosid valminud aedadest.</p>
    <p class="lead" style="color:#fff;font-size:16px;line-height:1.55;margin-top:12px;max-width:720px">Võtame kogu protsessi enda peale: tuleme tasuta mõõdistusele, ostame materjalid, paigaldame ja anname valmis objekti üle. Ütleme hinna ette. Ilma peidetud lisatasude ja üllatusteta.</p>
    <p class="lead" style="color:#fff;font-size:16px;line-height:1.55;margin-top:12px;max-width:720px">Uus aed suvila ümber, lükandvärav automaatikaga või terve territooriumi piire: teeme kõik ära.</p>
  </div></div>
  <div class="hero-stats"><div class="hstat"><b>{RECOMMEND_PERCENT}%</b><span>Soovitab Facebookis</span></div><div class="hstat"><b>{REVIEW_COUNT}</b><span>Arvustust</span></div><div class="hstat"><b>{EXPERIENCE_YEARS}+</b><span>Aastat kogemust</span></div></div></div>
</section>
<section class="section"><div class="wrap"><div class="equip">
  <div class="equip-head"><span class="tag">Meister</span><h2 class="big">Artur Mustafin<br>Üle {EXPERIENCE_YEARS} aasta kogemust aedade ja väravate ehitamisel</h2></div>
  <div class="equip-img"><picture><source type="image/webp" srcset="/img/luxaed-w-crew.webp"><img src="/img/luxaed-w-crew.jpg" width="1000" height="1333" alt="LuxAedi meister aeda paigaldamas" loading="lazy"></picture></div>
  <div class="equip-body"><p class="lead" style="margin-bottom:14px">Artur on üle {EXPERIENCE_YEARS} aasta ehitanud aedu ja väravaid Tallinnas ning Harjumaal. Ta aitab valida krundile sobiva lahenduse ja ennetada tarbetuid lisakulusid.</p><ul class="svc-bens">
    <li>Üle {EXPERIENCE_YEARS} aasta kogemust aedade ja väravate ehitamisel</li>
    <li>Valminud objektid Tallinnas ja Harjumaal</li>
    <li>Kvaliteedikontroll töö igas etapis</li>
  </ul></div>
</div></div></section>
<section class="section section--alt"><div class="wrap"><span class="tag">Põhimõtted</span><h2 class="big">Meie jaoks oluline</h2>
<div class="svc-cards">
<div class="svc-card"><div class="ic">1</div><h3>Kõik ühe kõnega</h3><p>Mõõdistus, materjalid, paigaldus ja remont ühest kohast. Üks kõne ja kõik on korraldatud.</p></div>
<div class="svc-card"><div class="ic">2</div><h3>Töötame aastaringselt</h3><p>Paigaldame aedu ka talvel, kui pinnas ja töötingimused seda võimaldavad. Me ei lükka töid automaatselt kevadesse.</p></div>
<div class="svc-card"><div class="ic">3</div><h3>Hoolsad käed</h3><p>Töötame puhtalt, hoiame krunti ja koristame enda järelt. Anname objekti korras üle.</p></div>
<div class="svc-card"><div class="ic">4</div><h3>Täpne hind ette</h3><p>Ütleme hinna enne algust ja peame sellest kinni. Ilma peidetud lisatasude ja üllatusteta.</p></div>
</div></div></section>
<section class="section"><div class="wrap"><span class="tag">Miks meie</span><h2 class="big">Miks LuxAed</h2>
<ul class="svc-bens"><li>Üle <b>{EXPERIENCE_YEARS} aasta</b> kogemust Tallinnas ja Harjumaal</li><li>Puit-, võrk-, paneel-, metall-lipp-, varb- ja profiilplekk-aiad</li><li>Liug- ja tiibväravad, väravaautomaatika ning läbipääsulahendused</li><li>Materjalide ostu ja kogu protsessi võtame enda peale</li><li>Tasuta mõõdistus, hind enne algust, 24-kuuline garantii tööle</li><li>Töötame aastaringselt, ka talvel</li></ul></div></section>
<section class="section section--dark" style="position:relative;overflow:hidden"><div style="position:absolute;inset:0;background:url('/img/luxaed-sunset.webp') center 40%/cover no-repeat;pointer-events:none"></div><div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(8,10,16,.95) 0%, rgba(10,12,20,.82) 40%, rgba(12,10,16,.9) 100%);pointer-events:none"></div>
<div class="wrap" style="position:relative"><span class="tag">Meid usaldatakse</span><h2 class="big big--xl">Arvustused räägivad enda eest</h2>
<p class="lead lead--lg">Kliendid kiidavad LuxAedi kiiruse, kvaliteedi ja professionaalse suhtumise eest.<br>Vaadake arvustusi meie <a href="{FB}" target="_blank" rel="noopener" style="color:var(--accent)">Facebooki</a> lehel.</p>
</div></section>
<section class="section section--alt"><div class="wrap"><div class="equip">
  <div class="equip-head"><span class="tag">Varustus</span><h2 class="big">Õige tehnika, kogenud meeskond, korralik tulemus.</h2></div>
  <div class="equip-img"><picture><source type="image/webp" srcset="/img/luxaed-w-van.webp"><img src="/img/luxaed-w-van.jpg" width="750" height="563" alt="LuxAed, väravate ja aedade paigaldus" loading="lazy"></picture></div>
  <div class="equip-body"><ul class="spec">
    <li><b>Postiaugupuur ja pinnasetihendaja</b>: postid saavad kindlalt ja loodi maasse</li>
    <li><b>Keevis- ja lõiketööd kohapeal</b>: teraskarkassid ja väravaraamid</li>
    <li><b>Loodimine ja mõõtmine</b>: sektsioonid ühes joones, ka kaldega krundil</li>
    <li><b>Automaatika ja domofonid</b>: paigaldame, ühendame ja seadistame terviklahendusena</li>
    <li><b>Puhas objekt</b>: koristame enda järelt ja anname krundi korras üle</li>
  </ul></div>
</div></div></section>
<section class="cta-final"><div class="wrap"><h2>Arutame <em>teie aeda või väravat</em>?</h2><p>Jätke päring või helistage. Tuleme tasuta mõõdistusele.</p>
<div class="hero-btns"><a class="btn btn-accent" href="/#form">Küsi pakkumist →</a><a class="btn btn-ghost" href="tel:{TEL}">Helista {PHONE}</a></div></div></section>'''
page("/meist/","Aedade ja väravate ehitaja Artur Mustafin | LuxAed","Artur Mustafin on Tallinnas ja Harjumaal aedu ja väravaid ehitanud üle 15 aasta. Tutvuge meeskonna tööga ja vaadake fotosid valminud aedadest.", meist, sch=[about_page_schema("/meist/","et","LuxAedist","Aedade ja väravate meister Artur Mustafin ja LuxAedi lugu Tallinnas ja Harjumaal."),person_artur_schema("et")])

# ---------------- ET KKK ----------------
kkk_inner=f'''{hero("KKK","Korduma kippuvad küsimused","Lugege, kuidas valmistada krunt paigalduseks ette, millal selgub töö tähtaeg ja millele kehtib 24-kuuline garantii. Vastame ka maksmise ja väravaautomaatika küsimustele.", crumb="KKK")}
<section class="section"><div class="wrap"><span class="tag">KKK</span><h2 class="big">Mida enne tellimist küsitakse</h2>{faqx(KKK_FAQ)}</div></section>
<section class="cta-final"><div class="wrap"><h2>Ei leidnud vastust?</h2><p>Helistage või kirjutage.<br>Anname nõu ja tuleme tasuta mõõdistusele.</p>
<div class="hero-btns"><a class="btn btn-accent" href="/#form">Küsi pakkumist →</a><a class="btn btn-ghost" href="tel:{TEL}">Helista {PHONE}</a></div></div></section>'''
page("/kkk/","Aia paigaldus, tähtajad ja garantii – KKK | LuxAed","Lugege, kuidas valmistada krunt paigalduseks ette, millal selgub töö tähtaeg ja millele kehtib 24-kuuline garantii. Vastame ka maksmise ja väravaautomaatika küsimustele.", kkk_inner, og="/img/luxaed-wide-wood.jpg", sch=kkk_faq_schema)

# ---------------- ET KONTAKT ----------------

# ---------------- ET LEGAL ----------------
def legal(path,title,h1,kicker,blocks,desc=None):
    inner=f'''{hero(kicker,h1,"",img="luxaed-g3",crumb=h1)}
<section class="section"><div class="wrap" style="max-width:820px">
{"".join(f"<h2 class='big' style='font-size:24px;margin-top:28px'>{t}</h2><p class='lead' style='margin-top:10px'>{b}</p>" for t,b in blocks)}
<p class="lead" style="margin-top:26px">Selle dokumendiga seotud küsimustes kirjutage <a href="mailto:{EMAIL}" style="color:var(--accent)">{EMAIL}</a>.</p></div></section>'''
    page(path,title,desc or h1+": LuxAed, aiad ja väravad Tallinnas ja Harjumaal.",inner,og="/img/luxaed-g3.jpg",sch=[webpage_schema(path,"et",title,h1)])

legal("/privaatsus/","Privaatsuspoliitika — LuxAed","Privaatsuspoliitika","Privaatsus",desc="LuxAedi privaatsuspoliitika: milliseid andmeid päringuvormi kaudu kogume, milleks neid kasutame ja kuidas saate oma õigusi kasutada.",blocks=[
 ("Vastutav töötleja","Isikuandmete vastutav töötleja on LuxAed, Tallinn, Eesti. Andmekaitseküsimustes võtke ühendust e-posti aadressil "+EMAIL+" või telefonil "+PHONE+"."),
 ("Milliseid andmeid kogume","Kui saadate päringu veebivormi, telefoni, e-posti või Facebooki kaudu, võime töödelda teie nime, telefoni, e-posti aadressi, objekti aadressi või piirkonda, teenuse soovi, sõnumit ja lisatud fotosid. Veebivormi päringule võidakse lisada ka sisenemisleht, viitaja ja reklaamikampaania parameetrid, et saaksime aru, millisest kanalist päring tuli. Veebiserver võib turvalisuse ning töökindluse tagamiseks töödelda ka tehnilisi andmeid, näiteks IP-aadressi, päringu aega, brauseri tüüpi ja logikirjeid."),
 ("Töötlemise eesmärgid ja õiguslik alus","Kasutame kontakt- ja objektandmeid päringule vastamiseks, mõõdistuse korraldamiseks, pakkumise koostamiseks ning teenuse osutamiseks. Selle õiguslik alus on lepingu sõlmimisele eelnevate sammude tegemine või lepingu täitmine. Turvalisuse, kuritarvituste vältimise ja asjaajamise jaoks võime tugineda õigustatud huvile. Google Analyticsi ja Google Adsi mõõtmist kasutame teie nõusoleku alusel."),
 ("Teenusepakkujad ja andmete edastamine","Me ei müü teie isikuandmeid. Teenuse toimimiseks võivad andmeid vajalikus ulatuses töödelda Vercel Inc. (veebisaidi majutus, serverilogid, veebivormi tehniline töötlemine ja küpsisteta külastusstatistika Vercel Web Analytics) ning Google'i teenused (Gmail päringute edastamiseks ja e-postis säilitamiseks; Tag Manager, Analytics ja Ads mõõtmiseks vastavalt teie valikule). Teenusepakkujad võivad kasutada alltöötlejaid. Kui andmeid töödeldakse väljaspool Euroopa Majanduspiirkonda, kohaldatakse teenusepakkuja dokumentatsioonis kirjeldatud edastusmehhanisme ja kaitsemeetmeid, näiteks Euroopa Komisjoni lepingu tüüptingimusi, kui need on asjakohased."),
 ("Päringu allika andmed brauseris","Saidil töötab skript, mis jätab meelde, kuidas te saidile jõudsite. Esimese külastuse andmed (sisenemisleht, viitaja, lingis olnud utm_* sildid ja reklaamiklõpsu tunnused gclid, gbraid, wbraid, fbclid, msclkid ning külastuse aeg) salvestatakse brauseri kohalikku salvestusruumi (localStorage) ainult siis, kui olete küpsiseribal valinud „Nõustun“; muul juhul hoitakse neid ainult sessioonimälus (sessionStorage), mis tühjeneb brauseri vahelehe sulgemisel. Sessioonimälus hoitakse ka praeguse külastuse andmeid ja kuni 15 viimati vaadatud lehte koos vaatamise ajaga. Küpsiseid selleks ei kasutata. Need andmed jäävad teie brauserisse ja need saadetakse meile ainult koos päringuga, mille te ise veebivormi kaudu saadate, mitte kunagi muul viisil. Koos päringuga saame ka brauseri keele, ekraani suuruse ja ajavööndi; seadme tüübi (telefon, tahvelarvuti või arvuti, operatsioonisüsteem ja brauser) määrab server saatmise hetkel brauseri User-Agent päise järgi. Eesmärk on näha, millisest kanalist päring tuli, ja päringule vastata. Päringule vastamiseks vajalikke andmeid töötleme teie soovil lepingu sõlmimisele eelnevate sammude tegemiseks, päringu allika analüüs põhineb meie õigustatud huvil. Brauseris säilivad andmed seni, kuni te need kustutate; päringu koosseisus säilitame neid sama kaua kui muid päringuandmeid (vt „Säilitamine ja turvalisus“). Kui te ei soovi neid andmeid jagada, kustutage brauserist luxaed.ee saidiandmed või ärge saatke veebivormi: ilma päringuta need andmed meieni ei jõua."),
 ("Küpsised, Google Analytics ja Google Ads","Veebisait salvestab teie valiku brauseri kohalikku salvestusruumi. Kasutame Google'i Consent Mode'i täiustatud varianti: analüütika- ja reklaamisalvestus on vaikimisi keelatud ning enne nõusolekut neid küpsiseid ei seata. Google'i mõõtmiskood võib siiski saada piiratud küpsisteta tehnilisi signaale lehevaatamise, sündmuse ja nõusolekuoleku kohta; veebivormi kontaktandmeid nendesse mõõtmissündmustesse ei lisata. Analüütika ja reklaami mõõtmise saate lubada või keelata eraldi; isikupärastatud reklaami nõusolekut veebisait ei luba. Oma valikut saate igal ajal muuta lehe jaluses oleva lingi „Küpsiste seaded“ kaudu."),
 ("Küpsiste ja valiku säilitusaeg","Nõusolekuvalik <code>luxaed_consent_v3</code> säilib brauseri kohalikus salvestusruumis kuni 6 kuud. Analüütika nõusoleku korral võivad Google Analyticsi <code>_ga</code> ja <code>_ga_*</code> küpsised säilida vaikimisi kuni 2 aastat. Reklaami nõusoleku korral võivad <code>_gcl_*</code> mõõtmisküpsised säilida kuni 90 päeva. Brauser või meie Google'i seadistus võib neid tähtaegu lühendada."),
 ("Säilitamine ja turvalisus","Säilitame päringuandmeid nii kaua, kui see on vajalik päringu menetlemiseks, pakkumise ja võimaliku lepingu täitmiseks, nõuete lahendamiseks või seadusest tuleneva kohustuse täitmiseks. Kui andmeid enam ei vajata, need kustutatakse või anonüümitakse. Piirame andmetele ligipääsu ning kasutame mõistlikke tehnilisi ja korralduslikke turvameetmeid."),
 ("Teie õigused","Teil on õigus küsida juurdepääsu oma isikuandmetele, nõuda nende parandamist või kustutamist, piirata töötlemist, esitada õigustatud huvil põhinevale töötlemisele vastuväide ning võtta nõusolek igal ajal tagasi. Kui töötlemine põhineb nõusolekul või lepingul ja tingimused on täidetud, võite taotleda andmete ülekandmist. Taotluse saatmiseks kirjutage aadressil "+EMAIL+". Samuti on teil õigus esitada kaebus Andmekaitse Inspektsioonile."),
 ("Poliitika ajakohastamine","Võime privaatsuspoliitikat muuta, kui teenused või õigusnõuded muutuvad. Kehtiv versioon avaldatakse sellel lehel. Viimati uuendatud 27.10.2026."),
])
legal("/tingimused/","Kasutustingimused — LuxAed","Kasutustingimused","Tingimused",desc="LuxAedi kasutustingimused: kuidas päringud, pakkumised ja tööd kokku lepitakse. Aiad ja väravad Tallinnas ja Harjumaal.",blocks=[
 ("Üldsätted","Käesolevad tingimused kirjeldavad LuxAedi teenuste osutamist aedade, väravate ja automaatika valmistamisel, paigaldusel ja remondil Tallinnas ja Harjumaal."),
 ("Päring ja pakkumine","Päringu saab jätta telefoni, e-posti või vormi kaudu. Hind määratakse pärast tasuta mõõdistust ja lepitakse kokku enne tööde algust."),
 ("Mõõdistus ja kokkulepped","Täpne hind, materjalid ja tähtajad lepitakse kokku pärast mõõdistust kirjalikus pakkumises. Kõik olulised tingimused lepitakse kliendiga eelnevalt kokku."),
 ("Tasumine","Tasumise kord ja viis lepitakse kokku individuaalselt enne tööde algust. Kokkulepitud hinnale ei lisandu midagi ilma teie nõusolekuta."),
 ("Garantii ja kvaliteet","Uute aedade, väravate ja automaatika paigaldustöödele ning remonttöödele anname 24-kuulise garantii. Materjalidele ja seadmetele kehtib lisaks tootja garantii, mis võib olla pikem. Garantii ei kata mehaanilisi kahjustusi (näiteks auto löök või torm), hooldamata jätmisest tulenevaid rikkeid ega kolmandate isikute tehtud muudatusi ega vähenda teie seadusest tulenevaid õigusi."),
 ("Vastutus","LuxAed ei vastuta krundil olevate varjatud tehnovõrkude kahjustuste eest, millest klient ei teavitanud, ega vääramatu jõu eest."),
 ("Kontakt","Kõigis teenuste ja tingimustega seotud küsimustes võtke ühendust telefonil "+PHONE+" või e-postil "+EMAIL+"."),
])
print("ET home + support done")
