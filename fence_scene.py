"""Fence-builds-on-scroll scene for LuxAed (15.12.2026). Source of the transfer package luxaed-scene/ and of the two
test pages (luxaed-kodu, lux-varavad), so all three are identical.

The house stands still; the fence grows in 10 steps. Six Gemini frames from one viewpoint (house, marking, holes, posts
with concrete, finished fence, evening lights); steps 5-8 reveal rows of the finished frame over the posts frame with a
growing clip band, the gate area last. Layers only fade in; the step card never moves (fixed height, text crossfades).
All classes start with "lxf". No dependencies, no tracking.

write_package() writes luxaed-scene/fence-scene.css, fence-scene.js, snippet.html (images are made separately).
snippet(img_base, lang, overlay, hero) returns the section html for a page."""
import pathlib

HERE = pathlib.Path(__file__).parent
PKG = HERE / "luxaed-scene"

T, B = 61.3, 78.0          # fence band in % of frame height (top of slats, below the concrete strip)
GL, GR = 61.3, 93.1        # sliding gate between these x positions, %
FRAMES = ["0", "M", "H", "P", "F", "F", "F", "F", "F", "L"]
BANDS = {4: 0.3, 5: 0.58, 6: 0.84, 7: 1.0}   # steps 5-8: slats rise, gate opening left empty

STEPS = {
 "et": [("Krunt enne aeda", "Maja on valmis, krundi esikülg on lahti."),
        ("Märkimine", "Tõmbame nööri ja märgime postide kohad."),
        ("Postiaugud", "Puurime augud alla külmumissügavust."),
        ("Postid ja betoon", "Postid loodi järgi, betoon postide ümber."),
        ("Esimesed lipid", "Alumised lipid paika, vahed ühtlased."),
        ("Pool aeda", "Lipid tõusevad rida rea haaval."),
        ("Peaaegu valmis", "Viimased read, kõik samas joones."),
        ("Kõik lipid", "Aed on täis, ava jääb väravale."),
        ("Värav ja jalgvärav", "Liugvärav ja jalgvärav samas toonis."),
        ("Valmis", "Postituled ja LED-riba aia all.")],
 "ru": [("Участок до забора", "Дом готов, перед участком пусто."),
        ("Разметка", "Натягиваем шнур и отмечаем места столбов."),
        ("Ямы под столбы", "Бурим ниже глубины промерзания."),
        ("Столбы и бетон", "Столбы по уровню, вокруг бетон."),
        ("Первые ламели", "Нижние ламели на месте, зазоры ровные."),
        ("Половина забора", "Ламели растут ряд за рядом."),
        ("Почти готово", "Последние ряды, всё в одну линию."),
        ("Все ламели", "Забор готов, проём ждёт ворот."),
        ("Ворота и калитка", "Откатные ворота и калитка в тон."),
        ("Готово", "Подсветка столбов и LED-лента внизу.")],
 "en": [("The plot before", "The house is done, the front is open."),
        ("Marking out", "String line and post positions marked."),
        ("Post holes", "Drilled below the frost line."),
        ("Posts and concrete", "Posts plumb, concrete around them."),
        ("First slats", "Bottom slats on, even gaps."),
        ("Half the fence", "Slats rise row by row."),
        ("Almost there", "Last rows, all in one line."),
        ("All slats", "Fence complete, opening left for the gate."),
        ("Gate and wicket", "Sliding gate and wicket in the same colour."),
        ("Done", "Post lights and an LED strip below.")],
}


def _band(f):
    y = B - (B - T) * f
    return f"polygon(0% {y}%,{GL}% {y}%,{GL}% {B}%,{GR}% {B}%,{GR}% {y}%,100% {y}%,100% {B}%,0% {B}%)"


CSS = """/* LuxAed fence scene: the fence builds around a still house in 10 steps. Prefix lxf-, no dependencies. */
.lxf{position:relative;height:300vh;height:300svh;background:#1a1310}
.lxf-st{position:-webkit-sticky;position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;color:#fff;contain:paint}
.lxf-frame{position:absolute;inset:0}
.lxf-tallbg,.lxf-tint{display:none}
.lxf-box{position:absolute;left:50%;top:50%;width:max(100vw,177.8vh);width:max(100vw,177.8svh);aspect-ratio:16/9;transform:translate(-50%,-50%)}
.lxf-box img{position:absolute;inset:0;width:100%;height:100%;display:block;max-width:none;opacity:0;visibility:hidden}
.lxf-box img:first-child{opacity:1;visibility:visible}
.lxf-dusk{position:absolute;inset:0;background:#141c3c;opacity:0;pointer-events:none;will-change:opacity}
.lxf-vg{position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 90% at 50% 60%,rgba(26,19,16,0) 55%,rgba(26,19,16,.5) 100%),linear-gradient(180deg,rgba(26,19,16,.6) 0%,rgba(26,19,16,.15) 30%,rgba(26,19,16,0) 50%,rgba(26,19,16,.65) 100%)}
/* step card: fixed size and place; only the text inside crossfades */
.lxf-card{position:absolute;left:50%;bottom:32px;margin-left:-230px;width:460px;height:112px;box-sizing:border-box;border-radius:18px;background:rgba(26,19,16,.84);border:1px solid rgba(255,255,255,.16);overflow:hidden}
.lxf-cap{position:absolute;left:18px;right:18px;top:14px;opacity:0;transition:opacity 260ms cubic-bezier(.22,1,.36,1)}
.lxf-cap.lxf-on{opacity:1}
.lxf-cap span{display:block;color:#f0c9b5;font-weight:800;font-size:12px;line-height:16px;letter-spacing:.12em;font-variant-numeric:tabular-nums}
.lxf-cap b{display:block;font-size:19px;line-height:24px;margin:2px 0 4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lxf-cap i{display:block;font-style:normal;font-size:14px;line-height:19px;color:#e8ddd4;max-height:38px;overflow:hidden}
.lxf-ticks{position:absolute;left:50%;bottom:156px;margin-left:-139px;width:278px;display:flex;gap:6px;justify-content:center}
.lxf-ticks i{display:block;width:22px;height:4px;border-radius:4px;background:rgba(255,255,255,.28);transition:background 200ms}
.lxf-ticks i.lxf-on{background:#b5542e}
/* hero mode: the first screen's texts and form sit over the scene; card and ticks appear once they scroll away */
.lxf-over{position:absolute;top:0;left:0;right:0;z-index:3}
.lxf-hero .lxf-card,.lxf-hero .lxf-ticks{opacity:0;transition:opacity 260ms cubic-bezier(.22,1,.36,1)}
.lxf-hero.lxf-go .lxf-card,.lxf-hero.lxf-go .lxf-ticks{opacity:1}
@media(max-width:760px){
 .lxf{height:220vh;height:220svh}
 /* iPhone Safari: the stage takes the tallest window height (bars hidden) once, so nothing grows or shrinks when the
    bars slide away; the card, ticks and texts keep clear of the bars by the difference between the two heights */
 .lxf-st{position:absolute;top:0;left:0;right:0;height:100vh;height:100lvh;--lxf-bars:0px;transform:translateZ(0)}
 .lxf-st.lxf-fix{position:fixed}
 .lxf-st.lxf-end{top:auto;bottom:0}
 @supports (height:1lvh){.lxf-st{--lxf-bars:calc(100lvh - 100svh)}}
 .lxf-formhome{position:relative;z-index:5}
 .lxf-st>.lxf-over{position:absolute;top:0;left:0;right:0;bottom:var(--lxf-bars);z-index:3;will-change:opacity}
 .lxf-frame{inset:auto;left:50%;top:50%;width:max(100vw,56.25vh);width:max(100vw,56.25lvh);aspect-ratio:887/1577;transform:translate(-50%,-50%)}
 .lxf-tallbg{display:block;position:absolute;inset:0;width:100%;height:100%;max-width:none}
 .lxf-tint{display:block;position:absolute;inset:0;background:rgba(12,18,40,.4);opacity:0;will-change:opacity}
 .lxf-box{left:-22.77%;top:26%;width:151.52%;height:47.94%;aspect-ratio:auto;transform:none;-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 10%,#000 90%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0,#000 10%,#000 90%,transparent 100%)}
 .lxf-vg{background:linear-gradient(180deg,rgba(26,19,16,.5) 0%,rgba(26,19,16,.05) 30%,rgba(26,19,16,0) 65%,rgba(26,19,16,.45) 100%)}
 .lxf-card{left:14px;margin-left:0;width:calc(100% - 184px);height:52px;bottom:calc(16px + var(--lxf-bars) + env(safe-area-inset-bottom));border-radius:14px}
 .lxf-cap{left:14px;right:14px;top:0;height:52px;display:flex;align-items:center;gap:10px}
 .lxf-cap span{flex:none}.lxf-cap b{font-size:16px;margin:0}.lxf-cap i{display:none}
 .lxf-ticks{left:14px;margin-left:0;width:auto;justify-content:flex-start;bottom:calc(80px + var(--lxf-bars) + env(safe-area-inset-bottom))}.lxf-ticks i{width:16px}}
@media(prefers-reduced-motion:reduce){.lxf-cap{transition:none}}
"""

JS = """/* LuxAed fence scene behaviour. No dependencies.
   Light on the page: it works only while the scene is on screen, reads layout once per frame before writing,
   writes a value only when it changed, and hides every frame layer that is transparent or fully covered. */
(function(){var s=document.querySelector('.lxf');if(!s)return;
var L=s.querySelectorAll('.lxf-box img'),st=s.querySelector('.lxf-st'),box=s.querySelector('.lxf-box'),frame=s.querySelector('.lxf-frame'),tint=s.querySelector('.lxf-tint'),dusk=s.querySelector('.lxf-dusk'),card=s.querySelector('.lxf-card'),C=s.querySelectorAll('.lxf-cap'),K=s.querySelectorAll('.lxf-ticks i'),over=s.querySelector('.lxf-over'),fh=s.nextElementSibling,N=L.length,R=matchMedia('(prefers-reduced-motion: reduce)').matches,phone=matchMedia('(max-width:760px)'),want=0,now=0,run=false,cur=0,D=0,seen=true,go=null,last={};
if(!(fh&&fh.classList.contains('lxf-formhome')))fh=null;
var CL=[];for(var q=0;q<N;q++)CL.push(/clip-path/.test(L[q].getAttribute('style')||''));
function put(el,key,prop,val){if(last[key]!==val){last[key]=val;el.style[prop]=val}}
/* frames 2-10 load after the page, so the first screen stays fast */
function loadRest(){L.forEach(function(im){if(im.dataset.srcset){im.srcset=im.dataset.srcset;im.removeAttribute('data-srcset')}if(im.decode)im.decode().catch(function(){})});}
if(document.readyState==='complete')setTimeout(loadRest,200);else addEventListener('load',function(){setTimeout(loadRest,200)});
/* phone with the first screen on top: texts and picture are pinned together for D px (about one screen) while the
   fence is built; the form card starts rising E px before that and slides over the bottom of the still scene up to 70 % of the screen (Y px), and only then everything scrolls on */
var H=0,overH=0,pin=false;
function place(){var want=!!over&&phone.matches;if(want===pin)return;pin=want;if(pin)st.appendChild(over);else{s.appendChild(over);over.style.opacity='';over.style.visibility='';over.style.pointerEvents=''}last={}}
function size(){place();H=st.offsetHeight;overH=over?over.offsetHeight:0;if(over&&phone.matches){var Y=Math.round(H*0.30),E=Math.round(H*0.15);D=Math.round(H*0.9);s.style.height=(H+D-E+Y)+'px';if(fh)fh.style.marginTop=(-Y)+'px'}else{D=0;s.style.height='';if(fh)fh.style.marginTop=''}}
function prog(top){if(D)return Math.max(0,Math.min(1,-top/D));var h=s.offsetHeight-innerHeight;return h>0?Math.max(0,Math.min(1,-top/h)):1}
function paint(v,top,ct){var x=Math.min(N-1,v*(N-1)*(D?1.04:1.14)),op=[1],k;
 /* phone: the texts stand still with the picture and fade out (no movement) from step 3-4, gone by step 6 so the finished fence is clear */
 if(over){var to=pin?Math.max(0,Math.min(1,1-(x-2.5)/3)):1;if(pin){put(over,'oo','opacity',to.toFixed(3));put(over,'ov','visibility',to>0?'visible':'hidden');put(over,'op','pointerEvents',to>0.5?'':'none')}
  var g=pin?to<0.35:top+overH<ct-8;if(g!==go){go=g;s.classList.toggle('lxf-go',g)}}for(k=1;k<N;k++)op.push(Math.max(0,Math.min(1,(x-(k-1))/0.7)));
 /* a layer is hidden when transparent or covered: by a full opaque layer above it, or (for the growing bands of steps 5-8) by a wider band above it */
 var top1=0,band=-1;for(k=N-1;k>=0;k--){if(op[k]>=1&&!CL[k]){top1=k;break}}for(k=N-1;k>top1;k--){if(op[k]>=1&&CL[k]){band=k;break}}
 for(k=1;k<N;k++){var o=op[k],show=o>0&&k>=top1&&!(CL[k]&&band>k);put(L[k],'o'+k,'opacity',o.toFixed(3));put(L[k],'v'+k,'visibility',show?'visible':'hidden');put(L[k],'w'+k,'willChange',show?'opacity':'auto')}
 put(L[0],'v0','visibility',top1===0?'visible':'hidden');
 /* evening comes evenly: a dusk layer grows with every step, and on step 10 hands over to the lit evening frame */
 var lit=op[N-1],ev=Math.min(1,x/(N-2));if(dusk)put(dusk,'d','opacity',(0.15*ev*(1-lit)).toFixed(3));if(tint)put(tint,'t','opacity',Math.min(1,x/(N-1)).toFixed(3));
 var c=v>0.97?N-1:Math.min(N-1,Math.round(Math.max(0,x-0.35)));
 if(c!==cur){cur=c;C.forEach(function(e,j){e.classList.toggle('lxf-on',j===c)});K.forEach(function(e,j){e.classList.toggle('lxf-on',j<=c)})}}
var mode='';function pinMode(top){if(!phone.matches){if(mode){mode='';st.classList.remove('lxf-fix','lxf-end')}return}var m=top>0?'a':(top<-(s.offsetHeight-H)?'e':'f');if(m!==mode){mode=m;st.classList.toggle('lxf-fix',m==='f');st.classList.toggle('lxf-end',m==='e')}}
function tick(){var top=s.getBoundingClientRect().top,ct=over?card.getBoundingClientRect().top:0;pinMode(top);want=prog(top);if(R||phone.matches)now=want;else{now+=(want-now)*0.16;if(Math.abs(want-now)<0.0008)now=want}paint(now,top,ct);if(now!==want&&seen)requestAnimationFrame(tick);else run=false}
function on(){if(!seen||run)return;run=true;requestAnimationFrame(tick)}
if('IntersectionObserver' in window)new IntersectionObserver(function(es){seen=es[0].isIntersecting;if(seen)on()},{rootMargin:'200px 0px'}).observe(s);
var lw=innerWidth;addEventListener('resize',function(){if(innerWidth!==lw){lw=innerWidth;size()}on()});phone.addEventListener&&phone.addEventListener('change',function(){last={};size();on()});
size();addEventListener('scroll',on,{passive:true});addEventListener('load',function(){size();on()});on()})();
"""


def snippet(img_base="/img/", lang="et", overlay="<!-- LUXAED_HERO_CONTENT -->", hero=True):
    def srcset(k):
        return f"{img_base}lxf-{k}-960.webp 960w, {img_base}lxf-{k}-1600.webp 1600w"
    imgs = []
    for i, k in enumerate(FRAMES):
        style = f' style="clip-path:{_band(BANDS[i])}"' if i in BANDS else ""
        alt = {"et": {0: "Maja ilma aiata", 9: "Valmis aed ja värav õhtul"},
               "ru": {0: "Дом без забора", 9: "Готовый забор и ворота вечером"},
               "en": {0: "The house without a fence", 9: "The finished fence and gate in the evening"}}[lang].get(i, "")
        aria = "" if alt else ' aria-hidden="true"'
        if i == 0:
            imgs.append(f'<img src="{img_base}lxf-0-1600.webp" srcset="{srcset(k)}" sizes="(max-width:760px) 180vw, 100vw" width="1600" height="900" alt="{alt}" fetchpriority="high" decoding="async">')
        else:
            imgs.append(f'<img data-srcset="{srcset(k)}" sizes="(max-width:760px) 180vw, 100vw" width="1600" height="900" alt="{alt}"{aria} decoding="async"{style}>')
    caps = "".join(f'<div class="lxf-cap{" lxf-on" if i == 0 else ""}"><span>{i+1:02d} / 10</span><b>{h}</b><i>{t}</i></div>'
                   for i, (h, t) in enumerate(STEPS[lang]))
    ticks = "".join(f'<i class="{"lxf-on" if i == 0 else ""}"></i>' for i in range(10))
    label = {"et": "Aed ehitatakse kümne sammuga", "ru": "Забор строится за десять шагов", "en": "The fence is built in ten steps"}[lang]
    over = f'<div class="lxf-over">{overlay}</div>' if hero else ""
    return (f'<section class="lxf{" lxf-hero" if hero else ""}" aria-label="{label}"><div class="lxf-st">'
            f'<div class="lxf-frame"><picture><source media="(max-width:760px)" srcset="{img_base}lxf-tall-736.webp"><img class="lxf-tallbg" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" width="736" height="1308" alt="" aria-hidden="true" fetchpriority="high" decoding="async"></picture><div class="lxf-tint"></div><div class="lxf-box">{"".join(imgs)}<div class="lxf-dusk"></div></div></div><div class="lxf-vg"></div>'
            f'<div class="lxf-ticks">{ticks}</div><div class="lxf-card">{caps}</div></div>{over}</section>')


def write_package():
    PKG.mkdir(exist_ok=True)
    (PKG / "fence-scene.css").write_text(CSS)
    (PKG / "fence-scene.js").write_text(JS)
    (PKG / "snippet.html").write_text(
        "<!-- LuxAed fence scene as the first screen.\n"
        "     In <head>: <link rel=\"stylesheet\" href=\"/assets/fence-scene.css\">\n"
        "                <link rel=\"preload\" as=\"image\" href=\"/img/lxf-0-1600.webp\" imagesrcset=\"/img/lxf-0-960.webp 960w, /img/lxf-0-1600.webp 1600w\" imagesizes=\"(max-width:760px) 180vw, 100vw\" fetchpriority=\"high\">\n"
        "     Before </body>: <script src=\"/assets/fence-scene.js\" defer></script>\n"
        "     Replace <!-- LUXAED_HERO_CONTENT --> with the hero block of index.html as it is (see README-ru.md). -->\n"
        + snippet("/img/") + "\n")


if __name__ == "__main__":
    write_package()
    print("written", sorted(p.name for p in PKG.iterdir()))
