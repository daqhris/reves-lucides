#!/usr/bin/env python3
"""Build stage/index.html (onstage laptop) from the original script page.

Source: https://github.com/daqhris/daqhris.github.io/blob/master/MASP_Script_Simulation.html
Keeps only what the 9 December piece needs: scene 1 (Fatou), role cards, event cards,
shared ledger (with the closing « +5 € » line) and projection mode. FR/EN/AR strings kept.
Usage: python3 tools/build_stage.py SOURCE.html stage/index.html
"""
import json, os, re, sys
from bs4 import BeautifulSoup


FOOTER_FR = (
 '<p data-i18n="ft729">Rêves lucides d\'une santé sans-papiers · pièce de Chris-Armel Iradukunda · Kaaistudios, Bruxelles · 9 décembre 2026</p>'
 '<p data-i18n="ft730" data-i18n-mode="html">Écrite, mise en scène et jouée par <a href="https://daqhris.com/" rel="noopener" target="_blank">Chris-Armel Iradukunda</a>, dans le cadre du festival Globe Aroma « Seeds for Story, Trees for Telling » (Kaaitheater).</p>'
 '<p data-i18n="ft731" data-i18n-mode="html">Outil adapté du script de simulation théâtrale conçu pour les ateliers de la SASP : 1ère simulation, <a href="https://bellone.be/" rel="noopener" target="_blank">La Bellone</a>, 15 mai 2026 · 2ème simulation, <a href="https://cifas.be/fr/event/2026/feral-2026/on-le-fait.html" rel="noopener" target="_blank">Feral 2026 (Cifas)</a>, Maison Pelgrims, 24 septembre 2026.</p>'
 '<p data-i18n="ft734" data-i18n-mode="html">Compagnon numérique : code ouvert, écrit par Chris-Armel Iradukunda avec Claude (Anthropic).</p>'
 '<p data-i18n="ft733" data-i18n-mode="html">Droits de publication et réutilisation de l\'outil dramaturgique &amp; interface web : <a href="https://github.com/daqhris/reves-lucides" rel="noopener" target="_blank">Open Source sur GitHub</a> · <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.en" rel="noopener" target="_blank">CC BY-NC 4.0</a> &amp; <a href="https://interoperable-europe.ec.europa.eu/sites/default/files/custom-page/attachment/2020-03/EUPL-1.2%20EN.txt" rel="noopener" target="_blank">EUPL 1.2</a></p>'
)

src, out = sys.argv[1], sys.argv[2]
html = open(src, encoding="utf-8").read()

# 1. i18n dictionary (a JSON literal on one line) -> pulled out, pruned later
m = re.search(r"const I18N = (\{.*\});\n", html)
raw = m.group(1).replace("{ en: {", '{"en": {', 1).replace("}, ar: {", '}, "ar": {', 1)
i18n = json.loads(raw)
html = html.replace(m.group(0), "const I18N = __I18N__;\n")

s = BeautifulSoup(html, "lxml")

# 2. drop the name-change banner and its script
s.find(id="notice").decompose()
for sc in s.find_all("script"):
    if sc.string and "--notice-h" in sc.string and "getElementById('notice')" in sc.string:
        sc.decompose()

# 3. sections: keep scenes (Fatou only), personnages, evenements, charte (ledger part)
for sid in ["atelier", "decor", "deroulement", "cloture", "propositions"]:
    s.find(id=sid).decompose()
for d in s.find_all("details", class_="sim1"):
    d.decompose()
for sid in ["personnages", "scenes", "evenements", "charte"]:
    sec = s.find(id=sid)
    for c in sec.find_all(["div", "p"], class_=["intro-box", "amend-box"], recursive=False):
        c.decompose()
scenes = s.find(id="scenes")
sc_list = scenes.find_all("div", class_="scene", recursive=False)
for i, sc in enumerate(sc_list):
    if i != 1:
        sc.decompose()
for b in scenes.find_all("div", class_="card-break", recursive=False):
    b.decompose()
scenes.find("h2").string = "Rêve II · Fatou"
for n in scenes.find_all(class_="scene-num"):
    n.string = "II"
scenes.find("h2")["data-i18n"] = "st_scene1"
charte = s.find(id="charte")
seen_h3 = 0
for c in list(charte.find_all(recursive=False)):
    if c.name == "h3":
        seen_h3 += 1
    if seen_h3 >= 2:  # drop "la charte en un coup d'oeil"
        c.decompose()


# 3a. no discussion moments in the stage page (it is a play, not a workshop)
for d in s.find_all("div", class_="discuss"): d.decompose()
for d in s.find_all("p", class_="card-ask"): d.decompose()

# 3b. footer: the piece is Chris-Armel Iradukunda's own work; SASP is not a co-author
ft = s.find("footer"); ft.clear()
ft.append(BeautifulSoup(FOOTER_FR, "lxml").body)
ft.body.unwrap()

# 3b2. dream structure: four roles (Sam and Mohamed leave), a "Les rêves" overview, names from tools/dreams.json
TOOLS = os.path.dirname(os.path.abspath(sys.argv[0]))
DREAMS = json.load(open(os.path.join(TOOLS, "dreams.json"), encoding="utf-8"))
def tag(name, cls=None, key=None, text=None, **kw):
    el = s.new_tag(name, attrs=({"class": cls} if cls else {}))
    if key: el["data-i18n"] = key
    for k, v in kw.items(): el[k.replace("_", "-")] = v
    if text is not None: el.string = text
    return el
pers = s.find(id="personnages")
cards = pers.find_all("div", class_="role-card")
for c in cards:
    if c.find(class_="role-name").get_text() in ("Sam", "Mohamed"):
        c.decompose()
pers.find("h2").insert_after(tag("p", key="rl1", text="x", style="font-size:14px;color:var(--gray);margin:0 0 14px"))
# Dream IV: two performers, one at the office desk (Mvua), one visiting (Baobab), whatever the drawn card
for c in pers.find_all("div", class_="role-card"):
    nm = c.find(class_="role-name").get_text()
    if nm in ("Claire", "Rania"):
        pre = "rm" if nm == "Claire" else "rb"
        c.find(class_="role-badge")["data-i18n"] = pre + "_b"
        c.find(class_="role-title")["data-i18n"] = pre + "_t"
        ul = c.find("ul"); ul.clear()
        for i in (1, 2, 3): ul.append(tag("li", key=f"{pre}{i}", text="x"))
# event cards: keep four two-person cards (old n°3, 4, 6, 8), renumbered 1-4
deck = s.find(id="evenements").find_all("div", class_="event-card")
for i, c in enumerate(deck):
    if i not in (2, 3, 5, 7): c.decompose()
def dcard(color, b, n, ti, lis):
    c = tag("div", "role-card " + color)
    c.append(tag("span", "role-badge", b, text="x")); c.append(tag("div", "role-name", n, text="x")); c.append(tag("div", "role-title", ti, text="x"))
    ul = tag("ul", "role-tasks")
    for k in lis: ul.append(tag("li", key=k, text="x"))
    c.append(ul); return c
rv = tag("section", "section", role="tabpanel", id="reves")
rv.append(tag("h2", key="rv1", text="x")); rv.append(tag("p", key="rv2", text="x", style="font-size:14px;color:var(--gray);margin:0 0 14px"))
grid = tag("div", "role-grid", style="max-width:640px;margin-bottom:16px")
grid.append(dcard("bleu", "rv3", "rv4", "rv5", ["rv6"]))
grid.append(dcard("violet", "rv7", "rv8", "rv9", ["rv10", "rv11"]))
grid.append(dcard("bleu", "rv12", "rv13", "rv14", ["rv15"]))
grid.append(dcard("amber", "rv16", "rv17", "rv18", ["rv19", "rv20"]))
rv.append(grid)
cmd = dcard("rouge", "rv21", "rv21", "rv21", ["rv22", "rv23", "rv24"])
cmd.find(class_="role-badge").decompose(); cmd.find(class_="role-name").decompose(); cmd.find(class_="role-title").string = "x"
cmd.find(class_="role-title")["data-i18n"] = "rv21"
rv.append(cmd)
rv.append(tag("p", key="rv25", text="x", style="font-size:13px;color:var(--gray);margin-top:14px;font-style:italic"))
s.find(id="scenes").insert_before(rv)
# donations tab: the end-of-year call for SASP-BXL (image in ../archive/)
dn = tag("section", "section", role="tabpanel", id="don")
dn.append(tag("h2", key="don1", text="x"))
dn.append(tag("p", key="don2", text="x", style="font-size:16px;margin:0 0 14px"))
im = tag("img", src="../archive/qa-screen-sasp-bxl-donations.png", alt="Don de Noël · SASP-BXL", style="width:100%;max-width:960px;height:auto;border-radius:10px;display:block;margin:0 0 16px")
dn.append(im)
acct = tag("p", key="don3", text="x", style="font-size:16px;line-height:1.7;margin:0 0 10px"); acct["data-i18n-mode"] = "html"; dn.append(acct)
dn.append(tag("p", key="don4", text="x", style="font-size:14px;color:var(--gray)"))
s.find(id="charte").insert_after(dn)

# 3c. update texts to the December 2026 rules (REINE) and charter: tools/reine_patch.json
import html as _html, os
PATCH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "reine_patch.json"), encoding="utf-8"))
PATCH.update(DREAMS["strings"])
for key, tr in PATCH.items():
    for el in s.find_all(attrs={"data-i18n": key}):
        el.clear()
        if el.get("data-i18n-mode") == "html":
            frag = BeautifulSoup(tr["fr"], "lxml").body
            for c in list(frag.contents):
                el.append(c)
        else:
            el.append(_html.unescape(tr["fr"]))

# 4. navigation: four tabs, scenes first
nav = s.find(id="nav")
keep = {"reves": None, "scenes": None, "personnages": None, "evenements": None, "charte": None, "don": None}
btns = {b["data-target"]: b for b in nav.find_all("button")}
nb = s.new_tag("button", attrs={"class": "nav-btn", "data-target": "reves", "onclick": "show('reves')", "role": "tab", "data-i18n": "nav_rv"}); nb.string = "Les rêves"; nav.append(nb); btns["reves"] = nb
db = s.new_tag("button", attrs={"class": "nav-btn", "data-target": "don", "onclick": "show('don')", "role": "tab", "data-i18n": "nav_don"}); db.string = "Faire un don"; nav.append(db); btns["don"] = db
for t, b in btns.items():
    if t not in keep:
        b.decompose()
order = ["reves", "scenes", "personnages", "evenements", "charte", "don"]
for t in order:
    nav.append(btns[t].extract())
for t, b in btns.items():
    if t in keep:
        on = t == "reves"
        b["class"] = ["nav-btn"] + (["active"] if on else [])
        b["aria-selected"] = "true" if on else "false"
btns["scenes"]["data-i18n"] = "st_scene1"
btns["scenes"].string = "Rêve II · Fatou"
for sec in s.find_all("section", class_="section"):
    sec["class"] = ["section"] + (["active"] if sec["id"] == "reves" else [])
# order sections like the tabs
body_secs = {sec["id"]: sec for sec in s.find_all("section", class_="section")}
anchor = body_secs["reves"]
for t in ["scenes", "personnages", "evenements", "charte", "don"]:
    anchor.insert_after(body_secs[t].extract())
    anchor = body_secs[t]

# 5. header + toolbar (sim1 buttons are hidden, not removed: the script still points at them)
s.find("span", class_="header-tag").string = "Compagnon numérique · pièce du 9 décembre 2026"
s.find("span", class_="header-tag")["data-i18n"] = "hdr1"
h1 = s.find("h1"); h1.clear(); h1["data-i18n"] = "hdr2"
h1.append(BeautifulSoup("Rêves lucides<br/>d'une santé sans-papiers", "lxml").body.contents[0] if False else "Rêves lucides")
h1.append(s.new_tag("br")); h1.append("d'une santé sans-papiers")
hp = s.find("header").find("p")
hp.clear(); hp["data-i18n"] = "hdr3"
hp.append("Les rêves, les rôles, les cartes, la caisse et la projection pour la pièce.")
back = s.new_tag("a", attrs={"class": "back-link", "href": "../"}); back.string = "← Rêves lucides"; s.find("header").insert(0, back)
for bid in ["btn-sim1-open", "btn-sim1-hide"]:
    s.find(id=bid)["hidden"] = True
s.title.string = "Rêves lucides · ordinateur de scène"
del s.title["data-i18n-key"]

# 6. ledger section: drop the unspecified-by-the-rules lists (not needed onstage)
for pp in s.find_all("p", class_="repere-open"):
    nxt = pp.find_next_sibling()
    if nxt is not None and nxt.name == "ul": nxt.decompose()
    pp.decompose()

html = str(s).replace(" (dans le rôle du comité des finances)", "")
for old, nw in DREAMS["cast"].items():
    html = re.sub(r"\b%s\b" % old, nw["n"], html)

# 7. neutral names for storage keys; MASP -> SASP in text (not in the source URL)
html = html.replace("masp-sim2-lang", "sasp-reves-lang").replace("masp-sim2-fichier-v1", "sasp-reves-fichier-v1")
html = re.sub(r"MASP(?!_Script)", "SASP", html)
html = html.replace("--notice-h: 5.5rem;", "--notice-h: 0px;")
THEME = open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "theme.css"), encoding="utf-8").read()
html = html.replace("</head>", "<style>\n" + THEME + "</style>\n</head>", 1)

# 8. closing-line behaviour + prune i18n to the keys still referenced
html = re.sub(r"[ \t]*\$\('props-(open|close)'\)\.addEventListener[^\n]*\n", "", html)

used = set(re.findall(r'data-i18n(?:-[a-z-]+)?="([^"]+)"', html))
new = {
    "en": {"ft734": "Digital companion: open source, written by Chris-Armel Iradukunda with Claude (Anthropic).", "ft729": "Lucid Dreams of a Health Without Papers · a play by Chris-Armel Iradukunda · Kaaistudios, Brussels · 9 December 2026",
           "ft730": "Written, directed and performed by <a href=\"https://daqhris.com/\" rel=\"noopener\" target=\"_blank\">Chris-Armel Iradukunda</a>, as part of the Globe Aroma festival \"Seeds for Story, Trees for Telling\" (Kaaitheater).",
           "ft731": "Tool adapted from the theatrical simulation script made for SASP workshops: 1st simulation, <a href=\"https://bellone.be/\" rel=\"noopener\" target=\"_blank\">La Bellone</a>, 15 May 2026 · 2nd simulation, <a href=\"https://cifas.be/fr/event/2026/feral-2026/on-le-fait.html\" rel=\"noopener\" target=\"_blank\">Feral 2026 (Cifas)</a>, Maison Pelgrims, 24 September 2026.",
           "st_scene1": "Scene 1", "hdr1": "Digital companion · play of 9 December 2026",
           "hdr2": "Lucid Dreams<br/>of a Health Without Papers",
           "hdr3": "The dreams, roles, cards, common fund and projection for the play."},
    "ar": {"ft734": "الرفيق الرقمي: مفتوح المصدر، كتبه Chris-Armel Iradukunda بمساعدة Claude (Anthropic).", "ft729": "أحلام واعية عن صحة بلا أوراق · عمل لكريس-أرمل إيرادوكوندا · كايستوديوس، بروكسل · 9 ديسمبر 2026",
           "ft730": "كتبه وأخرجه وأدّاه <a href=\"https://daqhris.com/\" rel=\"noopener\" target=\"_blank\">Chris-Armel Iradukunda</a> ضمن مهرجان Globe Aroma «Seeds for Story, Trees for Telling» (Kaaitheater).",
           "ft731": "أداة مقتبسة من نص المحاكاة المسرحية المُعدّ لورش SASP: المحاكاة الأولى، <a href=\"https://bellone.be/\" rel=\"noopener\" target=\"_blank\">La Bellone</a>، 15 ماي 2026 · المحاكاة الثانية، <a href=\"https://cifas.be/fr/event/2026/feral-2026/on-le-fait.html\" rel=\"noopener\" target=\"_blank\">Feral 2026 (Cifas)</a>، Maison Pelgrims، 24 سبتمبر 2026.",
           "st_scene1": "المشهد 1", "hdr1": "الرفيق الرقمي · عرض 9 ديسمبر 2026",
           "hdr2": "أحلام واعية<br/>عن صحة بلا أوراق",
           "hdr3": "الأحلام والأدوار والبطاقات والصندوق والعرض الخاص بالمسرحية."},
}
pruned = {}
for lang, d in i18n.items():
    pruned[lang] = {k: v for k, v in d.items() if k in used or k.startswith(("ttl_", "aria_", "ph_"))}
    pruned[lang].update(new[lang])
for lang in ("en", "ar"):
    for k, tr in PATCH.items():
        if k in used: pruned[lang][k] = tr[lang]
for lang in ("en", "ar"):
    for k, v in pruned[lang].items():
        for old, nw in DREAMS["cast"].items():
            v = v.replace(old, nw["n"]) if lang == "en" else v.replace({"Alex": "أليكس", "Claire": "كلير", "Rania": "رانيا"}[old], nw["ar"])
        pruned[lang][k] = v
for lang, rx in (("en", " (playing the finance committee)"), ("ar", " (بدور اللجنة المالية)")):
    for k, v in pruned[lang].items(): pruned[lang][k] = v.replace(rx, "")
NL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), "nl.json"), encoding="utf-8"))
pruned["nl"] = {k: v for k, v in NL.items() if k in used or k.startswith(("ttl_", "aria_", "ph_"))}
missing = [k for k in pruned["en"] if k not in pruned["nl"] and not k.startswith(("meta_",))]
print("missing NL keys:", missing)
for k in ("st_scene1",):
    pruned["en"][k] = PATCH[k]["en"]; pruned["ar"][k] = PATCH[k]["ar"]
html = html.replace("__I18N__", json.dumps(pruned, ensure_ascii=False))
UI_NL = """  nl: {
    fundsLabel: 'Gesimuleerd fonds · saldo', membresLabel: 'leden', reserveLabel: 'minimumreserve',
    manque: 'tekort', marge: 'marge', admissionsClosed: '\\u2014 geen nieuwe toelatingen meer',
    place1: 'plaats', places: 'plaatsen', voirFichier: 'Het register bekijken',
    sousReserve: 'Onder de reserve: geen nieuwe toelatingen',
    placesPour: 'voor nieuwe leden', ceSoir: 'vanavond',
    sim1Hide: 'De 1e simulatie verbergen', sim1Show: 'De 1e simulatie tonen',
    sim1Open: 'De 1e simulatie uitklappen', sim1Close: 'De 1e simulatie inklappen',
    op: { cotisation: 'Bijdrage', soutien: 'Steunbijdrage', don: 'Eenmalige gift', remboursement: 'Terugbetaling' }
  },
"""
html = html.replace("  ar: {\n    fundsLabel", UI_NL + "  ar: {\n    fundsLabel", 1)
html = html.replace('data-lang="ar" type="button">العربية</button>', 'data-lang="ar" type="button">العربية</button><button aria-pressed="false" class="tool-btn lang-btn" data-lang="nl" type="button">Nederlands</button>', 1)
html = html.replace("saved === 'en' || saved === 'ar'", "saved === 'en' || saved === 'ar' || saved === 'nl'").replace("const LANG_CYCLE = ['fr', 'en', 'ar'];", "const LANG_CYCLE = ['fr', 'en', 'nl', 'ar'];").replace("Language / Langue / اللغة", "Language / Langue / Taal / اللغة")
open(out, "w", encoding="utf-8").write("<!doctype html>\n" + html if not html.lstrip().startswith("<!") else html)
print(out, len(html), "bytes;", {k: len(v) for k, v in pruned.items()}, "keys")
