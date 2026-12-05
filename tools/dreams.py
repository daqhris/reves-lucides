#!/usr/bin/env python3
"""Regenerates tools/dreams.json: the strings of the dream-based structure (FR/EN/AR).
Names live in CAST so they can be changed in one place, then: python3 tools/dreams.py
"""
import json, os
CAST = {  # old script name -> {fr/en name, ar name}
 "Alex": {"n": "Nuru", "ar": "نورو"},
 "Claire": {"n": "Mvua", "ar": "مفوا"},
 "Rania": {"n": "Baobab", "ar": "باوباب"},
}
N, M, B, F = "Nuru", "Mvua", "Baobab", "Fatou"
A = {k: v["ar"] for k, v in CAST.items()}
na, ma, ba, fa = A["Alex"], A["Claire"], A["Rania"], "فاتو"
def t(fr, en, ar): return {"fr": fr, "en": en, "ar": ar}
D = {
 # tabs and headings
 "nav_rv": t("Les rêves", "The dreams", "الأحلام"),
 "nav8": t("Les rôles", "The roles", "الأدوار"),
 "st_scene1": t("Rêve II · Fatou", "Dream II · Fatou", "الحلم الثاني · فاتو"),
 "nav12": t("Rêve IV · La carte", "Dream IV · The card", "الحلم الرابع · البطاقة"),
 "nav13": t("La caisse", "The common fund", "الصندوق"),
 "pn54": t("Les rôles", "The roles", "الأدوار"),
 "ev423": t("Rêve IV · La carte tirée", "Dream IV · The drawn card", "الحلم الرابع · البطاقة المسحوبة"),
 "ch511": t("La caisse commune", "The common fund", "الصندوق المشترك"),
 "sc261": t("Rêve II · Le guichet", "Dream II · The counter", "الحلم الثاني · الشباك"),
 "ch514": t("La caisse est ouverte à toutes et tous : le solde et les virements se consultent pendant les permanences et les AG. Seuls les montants apparaissent, avec des codes à la place des noms. Ici, le solde de départ est de <span data-sim=\"solde\">4 200 €</span>.",
            "The fund is open to all: the balance and transfers can be viewed during sessions and General Assemblies. Only amounts appear, with codes instead of names. Here, the starting balance is <span data-sim=\"solde\">4 200 €</span>.",
            "الصندوق مفتوح للجميع: يمكن الاطلاع على الرصيد والتحويلات أثناء الجلسات والجمعيات العامة. تظهر المبالغ فقط، مع رموز بدل الأسماء. هنا، الرصيد الأولي هو <span data-sim=\"solde\">4 200 €</span>."),
 # overview
 "rv1": t("Les rêves", "The dreams", "الأحلام"),
 "rv2": t("Ce soir, quatre rêves se suivent : deux films, deux scènes jouées en direct. Entre eux, le sommeil de Monsieur LeNoir. Cette page ne contient que ce dont les interprètes ont besoin.",
          "Tonight four dreams follow one another: two films, two scenes played live. Between them, Monsieur LeNoir's sleep. This page holds only what the performers need.",
          "الليلة تتتابع أربعة أحلام: فيلمان ومشهدان يُؤدَّيان مباشرة. وبينها نوم السيد لونوار. تحوي هذه الصفحة ما يحتاجه المؤدّون فقط."),
 "rv3": t("Film", "Film", "فيلم"), "rv4": t("Rêve I", "Dream I", "الحلم الأول"), "rv5": t("10 min 14 s", "10 min 14 s", "10 د 14 ث"),
 "rv6": t("Projeté. Rien à jouer.", "Projected. Nothing to play.", "يُعرض. لا شيء لتأديته."),
 "rv7": t("Scène écrite", "Scripted scene", "مشهد مكتوب"), "rv8": t("Rêve II", "Dream II", "الحلم الثاني"), "rv9": t("≈ 25 min · Fatou", "≈ 25 min · Fatou", "≈ 25 د · فاتو"),
 "rv10": t("Le texte est à l'onglet « Rêve II · Fatou »", "The text is in the tab “Dream II · Fatou”", "النص في تبويب «الحلم الثاني · فاتو»"),
 "rv11": t("On entre en jeu au signal « En jeu », dit par Monsieur LeNoir", "You start on the cue “En jeu”, spoken by Monsieur LeNoir", "نبدأ عند إشارة «En jeu» التي ينطق بها السيد لونوار"),
 "rv12": t("Film", "Film", "فيلم"), "rv13": t("Rêve III", "Dream III", "الحلم الثالث"), "rv14": t("10 min 34 s", "10 min 34 s", "10 د 34 ث"),
 "rv15": t("Projeté. Rien à jouer.", "Projected. Nothing to play.", "يُعرض. لا شيء لتأديته."),
 "rv16": t("Scène improvisée", "Improvised scene", "مشهد مرتجل"), "rv17": t("Rêve IV", "Dream IV", "الحلم الرابع"), "rv18": t("≈ 25 min · une carte tirée", "≈ 25 min · one drawn card", "≈ 25 د · بطاقة تُسحب"),
 "rv19": t("Les cartes sont à l'onglet « Rêve IV · La carte »", "The cards are in the tab “Dream IV · The card”", "البطاقات في تبويب «الحلم الرابع · البطاقة»"),
 "rv20": t("On joue la carte tirée ; le public peut interrompre et rejouer (théâtre-forum)", "You play the drawn card; the audience may interrupt and replay (forum theatre)", "نؤدّي البطاقة المسحوبة؛ ويمكن للجمهور أن يقاطع ويعيد (مسرح المنتدى)"),
 "rv21": t("Trois mots de Monsieur LeNoir", "Three words from Monsieur LeNoir", "ثلاث كلمات من السيد لونوار"),
 "rv22": t("« En jeu » : on joue", "“En jeu”: we play", "«En jeu»: نلعب"),
 "rv23": t("« Hors-jeu » : on sort du jeu pour en parler", "“Hors-jeu”: we step out of the game to talk", "«Hors-jeu»: نخرج من اللعب لنتحدث"),
 "rv24": t("« Pause » : on s'arrête", "“Pause”: we stop", "«Pause»: نتوقف"),
 "rv25": t("Les films, ce qui les interrompt et la fin de la pièce ne sont pas décrits ici : ils se découvrent.", "The films, what interrupts them and the end of the play are not described here: they are to be discovered.", "لا تُوصَف هنا الأفلام ولا ما يقاطعها ولا نهاية المسرحية: تُكتشف."),
 # roles
 "rl1": t("Quatre rôles, quatre interprètes : Nuru (« lumière »), Fatou, Mvua (« pluie ») et Baobab, l'arbre à palabres. Les noms sont ceux du rêve.",
          "Four roles, four performers: Nuru (“light”), Fatou, Mvua (“rain”) and Baobab, the palaver tree. The names are the dream's.",
          "أربعة أدوار وأربعة مؤدّين: نورو («نور»)، فاتو، مفوا («مطر») وباوباب، شجرة الحوار. الأسماء هي أسماء الحلم."),
 "pn58": t("Animateur·rice de permanence — Accueil & remboursements", "Session host — Welcome & reimbursements", "مضيف/ة الجلسة — الاستقبال والاسترداد"),
 "pn86": t("Alliée solidaire, puis journaliste — Don & questions", "Ally, then journalist — Donation & questions", "حليفة ثم صحفية — تبرّع وأسئلة"),
 "pn87x": t("Peut aussi jouer la journaliste d'une carte-événement", "Can also play the journalist of an event card", "يمكنها أيضًا أداء دور الصحفية في إحدى البطاقات"),
 "pn91": t("Comités", "Committees", "اللجان"),
 "pn92": t("Gestion, finances, bonne entente — Pour les cartes-événement", "Management, finance, good understanding — For the event cards", "التسيير والمالية وحسن التفاهم — لبطاقات الأحداث"),
 "pn96x": t("Tient selon la carte le rôle du comité de gestion, des finances ou de la bonne entente", "Plays, depending on the card, the management, finance or good-understanding committee", "يؤدّي، بحسب البطاقة، دور لجنة التسيير أو المالية أو حسن التفاهم"),
}
def who(fr_list, en_list, ar_list): return t("<strong>Qui joue :</strong> "+fr_list, "<strong>Who plays:</strong> "+en_list, "<strong>من يلعب:</strong> "+ar_list)
W = {
 "ev429": (f"{N} + {F}", f"{N} + {F}", f"{na} + {fa}"),
 "ev436": (f"{N} + {B} (comité de gestion)", f"{N} + {B} (management committee)", f"{na} + {ba} (لجنة التسيير)"),
 "ev443": (f"{N}, {F} + {B}", f"{N}, {F} + {B}", f"{na}، {fa} + {ba}"),
 "ev450": (f"{N}, {F} + {B} (comité de la bonne entente)", f"{N}, {F} + {B} (good-understanding committee)", f"{na}، {fa} + {ba} (لجنة حسن التفاهم)"),
 "ev457": (f"{M}, {N} + {B} (comité des finances)", f"{M}, {N} + {B} (finance committee)", f"{ma}، {na} + {ba} (اللجنة المالية)"),
 "ev464": (f"{N} + {M} (en journaliste)", f"{N} + {M} (as the journalist)", f"{na} + {ma} (في دور الصحفية)"),
 "ev471": (f"{N}, {F} + {B}", f"{N}, {F} + {B}", f"{na}، {fa} + {ba}"),
 "ev478": (f"{N} + {F}", f"{N} + {F}", f"{na} + {fa}"),
}
for k, v in W.items(): D[k] = who(*v)
if __name__ == "__main__":
    json.dump({"cast": CAST, "strings": D}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dreams.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(D), "strings")
