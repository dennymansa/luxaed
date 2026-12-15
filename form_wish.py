"""Lead form like on the home pages (Denis, 15.12.2026), for every page with the lead form.

No service buttons, no comment box at the end, no small label above the heading; the wish is asked first as one
free-text box (name="msg", optional). The question is the page's own button question when it had one (repair
pages: «Mida on vaja parandada?»), otherwise the home question in the page language; the hint keeps the page's
own comment hint. Run after the generators (apply_base.py calls it); idempotent."""
import glob, re

HOME_Q = {"et": ("Millist teenust soovite?", "valikuline"), "ru": ("Какие работы вам нужны?", "необязательно"),
          "en": ("Which services do you need?", "optional")}


def apply_html(h):
    if 'id="leadFormV2"' not in h or 'form-wish' in h:
        return h
    lang = re.search(r'id="leadFormV2"[^>]*data-lang="(et|ru|en)"', h).group(1)
    q, opt = HOME_Q[lang]
    m = re.search(r'<div class="form-question"><b>([^<]*)</b><span>[^<]*</span></div><div class="project-choices" id="projectChoices">.*?</div>', h, flags=re.S)
    if m:
        q = m.group(1)
        h = h[:m.start()] + h[m.end():]
    m = re.search(r'<label class="form-field form-comment"><span class="form-field-label">[^<]*<small>([^<]*)</small></span><textarea name="msg" placeholder="([^"]*)" maxlength="1200"></textarea></label>', h)
    assert m, "comment box"
    opt, ph = m.group(1), m.group(2)
    h = h[:m.start()] + h[m.end():]
    wish = (f'<label class="form-field form-comment form-wish"><span class="form-field-label"><b>{q}</b> <small>{opt}</small></span>'
            f'<textarea name="msg" placeholder="{ph}" maxlength="1200" rows="2"></textarea></label>')
    anchor = '<div class="form-question form-question--contact">'
    assert h.count(anchor) == 1, "contact question"
    h = h.replace(anchor, wish + anchor, 1)
    h = re.sub(r'<span class="form-tag">[^<]*</span>', '', h, count=1)
    if '.form-wish{' not in h:
        h = h.replace('</head>', '<style id="form-wish-css">.form-wish{display:block;margin:0 0 18px}.form-wish .form-field-label b{font-weight:700}.form-wish textarea{min-height:64px}</style></head>', 1)
    return h


def apply_all():
    n = 0
    for fp in glob.glob("**/index.html", recursive=True):
        if fp.startswith("reference-kit"):
            continue
        h = open(fp, encoding="utf-8").read()
        t = apply_html(h)
        if t != h:
            open(fp, "w", encoding="utf-8").write(t); n += 1
    print("form_wish: updated", n, "pages")


if __name__ == "__main__":
    apply_all()
