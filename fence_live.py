"""Fence-builds-on-scroll scene as the first screen of the ET home page (15.12.2026, Denis's go-ahead).

Called by gen_et_home.py right after it writes index.html. Texts, H1, form, schema and tracking are kept as they are;
only the hero photo is replaced by the scene (fence_scene.py, frames img/lxf-*.webp). Source of the scene and
the test copy: gravityonenew/sites/_demos/ee-trade-homes-layouts (fence_scene.py, luxaed-kodu)."""
import re
from fence_scene import CSS, JS, snippet

GLUE_CSS = """
.lxf.lxf-hero{margin-top:-72px}
.lxf-over .hero{margin-top:0!important;background:none!important}
.lxf-over .hero::before{background:linear-gradient(100deg,rgba(7,11,17,.82) 0%,rgba(8,14,24,.5) 42%,rgba(6,10,18,.12) 75%)!important}
.lxf-formhome:empty{display:none}
.mob-call{transition:opacity 220ms cubic-bezier(.22,1,.36,1),transform 220ms cubic-bezier(.22,1,.36,1)}.mob-call.lxf-off{opacity:0;transform:translateY(16px);pointer-events:none}
@media(max-width:760px){.lxf-formhome{padding:0}.lxf-formhome .form-slot{margin:0}.lxf-formhome .form-card{margin:0;border-radius:22px 22px 0 0;box-shadow:0 -18px 40px -12px rgba(0,0,0,.45)}}
@media(max-width:760px){.lxf-over .hero::before{background:linear-gradient(180deg,rgba(6,10,18,.86) 0%,rgba(6,10,18,.78) 55%,rgba(6,10,18,.55) 82%,rgba(6,10,18,0) 100%)!important}
.lxf-over .hero h1,.lxf-over .hero .hero-kicker,.lxf-over .hero .hero-claim,.lxf-over .hero .hero-trust{text-shadow:0 1px 12px rgba(0,0,0,.55)}
.lxf-over .hero-stats .hstat:nth-child(1),.lxf-over .hero-stats .hstat:nth-child(2){display:none}
.lxf-over .hero-stats .hstat:nth-child(3){flex:1 1 100%;text-align:left;padding-left:22px}}
.form-wish{display:block;margin:0 0 18px}.form-wish textarea{min-height:64px}
/* price card (in place of the old label) */
.lxp{background:#fbf7f3;border:1px solid var(--accent-line,#ecccb9);border-radius:16px;padding:12px;margin:0 0 14px}
.lxp-h{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:0 2px 10px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent-deep,#8f4022)}
.lxp-h a{letter-spacing:0;text-transform:none;font-size:13px;color:var(--accent,#b5542e);text-decoration:underline;text-underline-offset:3px;white-space:nowrap}
.lxp-g{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.lxp-c{background:#fff;border:1px solid var(--line,#e7ddd3);border-radius:12px;padding:10px 10px 11px;text-align:center;box-shadow:0 4px 14px rgba(60,30,10,.06)}
.lxp-n{font-size:13px;font-weight:600;color:var(--body-text,#2a1f18);line-height:1.25;margin-bottom:4px}
.lxp-p{font-size:16px;font-weight:800;color:var(--accent,#b5542e);font-variant-numeric:tabular-nums;white-space:nowrap}
/* benefits row under the form: phones only (on wide screens the first screen has its own row) */
.lxb{display:none}
@media(max-width:760px){
 .lxf-formhome .form-card{margin:0 12px!important;width:auto!important;max-width:none!important;box-sizing:border-box;border-radius:22px!important}
 .lxb{display:flex;margin:12px 12px 0;background:#1a1310;border-radius:18px;overflow:hidden}
 .lxb>div{flex:1 1 0;min-width:0;padding:14px 6px 15px;text-align:center;border-right:1px solid rgba(255,255,255,.12)}
 .lxb>div:last-child{border-right:0}
 .lxb b{display:block;font-size:21px;font-weight:800;line-height:1.1;color:#fff}
 .lxb span{display:block;margin-top:4px;font-size:11.5px;line-height:1.3;color:#d9c9bc}
 .lxf-formhome{padding-bottom:20px!important}
}
/* the scene only pans vertically. No overflow clipping on body or on the scene: on iPhone Safari it makes the pinned
   scene shake while scrolling (Denis's video, 15.12). Nothing on the page is wider than the screen (checked at 375/390). */
.lxf{touch-action:pan-y pinch-zoom}
"""
GLUE_JS = """(function(){var slot=document.querySelector('.lxf-over .form-slot'),grid=slot&&slot.parentNode,home=document.getElementById('lxfFormHome'),mq=matchMedia('(max-width:760px)');if(!slot)return;
var mc=document.querySelector('.mob-call');if(mc&&'IntersectionObserver' in window){new IntersectionObserver(function(es){es.forEach(function(e){mc.classList.toggle('lxf-off',e.isIntersecting)})},{rootMargin:'0px 0px -8% 0px'}).observe(slot)}
function place(){if(mq.matches){if(slot.parentNode!==home)home.appendChild(slot)}else if(slot.parentNode!==grid)grid.appendChild(slot)}place();mq.addEventListener('change',place)})();"""
PRELOAD = ('<link rel="preload" as="image" href="/img/lxf-0-1600.webp" imagesrcset="/img/lxf-0-960.webp 960w, /img/lxf-0-1600.webp 1600w" '
           'imagesizes="(max-width:760px) 180vw, 100vw" media="(min-width:761px)" fetchpriority="high">'
           '<link rel="preload" as="image" href="/img/lxf-tall-736.webp" media="(max-width:760px)" fetchpriority="high">')

# Denis 15.12: price card in place of the «Tasuta konsultatsioon» label (figures only from /hinnad/), and a row of
# benefits under the form on phones (facts already on the site)
PRICES = {"et": ("Hinnad koos tavapaigaldusega", "Kõik hinnad →", "/hinnad/",
                 [("Rullvõrkaed", "alates 25 €/jm"), ("3D-paneelaed", "alates 30 €/jm"),
                  ("Puitaed", "alates 65 €/jm"), ("Liugvärav automaatikaga", "2 100–3 000 €")])}
PERKS = {"et": [("Tasuta", "mõõdistus"), ("1 päev", "vastame tööpäeva jooksul"), ("15+", "aastat kogemust")],
         "ru": [("Бесплатно", "замер"), ("1 день", "ответим в течение рабочего дня"), ("15+", "лет опыта мастеров")],
         "en": [("Free", "site measurement"), ("1 day", "we reply within a working day"), ("15+", "years of experience")]}
WISH = {"et": ("Millist teenust soovite?", "valikuline", "Kirjeldage oma soovi.", "Jätke kontaktid. Ülejäänu täpsustame telefoni teel."),
        "ru": ("Какие работы вам нужны?", "необязательно", "Опишите пожелания.", "Оставьте контакты. Остальное уточним по телефону."),
        "en": ("Which services do you need?", "optional", "Describe your request.", "Leave your contact details. We'll confirm the rest by phone.")}


def home_form(h, lang):
    """Home form (Denis 15.12.2026): no service buttons, no comment at the end; the wish is asked first, in words."""
    q, opt, ph, sub = WISH[lang]
    h, n = re.subn(r'<div class="form-question"><b>[^<]*</b><span>[^<]*</span></div><div class="project-choices" id="projectChoices">.*?</div>', '', h, count=1, flags=re.S)
    assert n == 1, "choices"
    h, n = re.subn(r'<label class="form-field form-comment">.*?</label>', '', h, count=1, flags=re.S)
    assert n == 1, "comment"
    wish = (f'<label class="form-field form-comment form-wish"><span class="form-field-label"><b>{q}</b> <small>{opt}</small></span>'
            f'<textarea name="msg" placeholder="{ph}" maxlength="1200" rows="2"></textarea></label>')
    anchor = '<div class="form-question form-question--contact">'
    assert h.count(anchor) == 1
    h = h.replace(anchor, wish + anchor, 1)
    h, n = re.subn(r'<p class="form-sub">[^<]*</p>', f'<p class="form-sub">{sub}</p>', h, count=1)
    assert n == 1, "sub"
    # Denis 15.12: the price card is removed again; the old label stays out too, nothing in its place
    h, n = re.subn(r'<span class="form-tag">[^<]*</span>', '', h, count=1)
    assert n == 1, "tag"
    perks = '<div class="lxb">' + "".join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in PERKS[lang]) + '</div>'
    end = '</form>\n</div></div>\n<!-- LEAD_FORM_END -->'
    assert h.count(end) == 1, "form end"
    h = h.replace(end, '</form>\n</div>' + perks + '</div>\n<!-- LEAD_FORM_END -->', 1)
    return h


def apply_home(fp, lang="et"):
    h = open(fp, encoding="utf-8").read()
    if 'class="lxf ' in h:
        return
    i = h.index('<section class="hero">'); j = h.index('<section class="info-strip">')
    hero = h[i:j]
    inner = hero[len('<section class="hero">'):hero.rindex('</section>')]
    assert inner.count('<div class="hero-photo-bg"></div>') == 1
    inner = inner.replace('<div class="hero-photo-bg"></div>', '', 1)
    scene = snippet("/img/", lang=lang, overlay=f'<div class="hero">{inner}</div>') + '<div class="lxf-formhome" id="lxfFormHome"></div>'
    h = h[:i] + scene + h[j:]
    h = home_form(h, lang)
    # the old hero photo is no longer shown: drop its preloads and the phone background override
    h, n = re.subn(r'<link rel="preload" as="image" href="/img/luxaed-hero(?:-mobile)?\.webp"[^>]*>', '', h)
    assert n == 2, n
    h, n = re.subn(r"<style>@media\(max-width:760px\)\{\.hero-photo-bg\{background-image:url\('/img/luxaed-hero-mobile\.webp'\)!important\}\}</style>", '', h)
    assert n == 1, n
    # before apply_base the stylesheet is a <link>; in a built page it is already inlined as <style id="lux-css">
    css_link = '<link rel="stylesheet" href="/assets/luxaed.css">'
    if css_link not in h:
        m = re.search(r'<style id="lux-css">.*?</style>', h, flags=re.S)
        assert m
        css_link = m.group(0)
    assert h.count(css_link) == 1
    h = h.replace(css_link, PRELOAD + '\n' + css_link + '\n<style id="lxf-css">' + CSS + GLUE_CSS + '</style>', 1)
    assert h.count('</body>') == 1
    # the glue moves the form under the scene on phones first; the scene then measures the hero without it
    h = h.replace('</body>', '<script>' + GLUE_JS + '</script>\n<script>' + JS + '</script>\n</body>', 1)
    open(fp, "w", encoding="utf-8").write(h)
    print("fence scene ->", fp)
