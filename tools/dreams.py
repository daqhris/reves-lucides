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
 "ch523": t("Mettre à jour le fichier", "Update the ledger", "تحديث السجل"),
 "nav_don": t("Faire un don", "Donate", "تبرّع"),
 "don1": t("Faire un don à la SASP-BXL", "Donate to SASP-BXL", "تبرّع لـ SASP-BXL"),
 "don2": t("Objectif de fin d'année : 5 000 € avant le 31 décembre, pour soigner 100 personnes au lieu de 75 (adultes et enfants).", "End-of-year goal: €5,000 before 31 December, to cover care for 100 people instead of 75 (adults and children).", "هدف نهاية العام: 5000 € قبل 31 ديسمبر، لتغطية علاج 100 شخص بدل 75 (بالغين وأطفال)."),
 "don3": t('<strong>IBAN</strong> BE65 5230 8110 3896<br/><strong>BIC</strong> TRIO BE BB<br/><strong>Bénéficiaire</strong> Fondation Marius Jacob<br/><strong>Communication</strong> SASP-BXL', '<strong>IBAN</strong> BE65 5230 8110 3896<br/><strong>BIC</strong> TRIO BE BB<br/><strong>Beneficiary</strong> Fondation Marius Jacob<br/><strong>Reference</strong> SASP-BXL', '<strong>IBAN</strong> BE65 5230 8110 3896<br/><strong>BIC</strong> TRIO BE BB<br/><strong>المستفيد</strong> Fondation Marius Jacob<br/><strong>البيان</strong> SASP-BXL'),
 "don4": t("Soutien régulier : 15 € par mois (180 € par an). Contact : sasp-bxl@bruxxel.org", "Regular support: €15 a month (€180 a year). Contact: sasp-bxl@bruxxel.org", "دعم منتظم: 15 € شهريًا (180 € سنويًا). للتواصل: sasp-bxl@bruxxel.org"),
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
 "rv20": t("On joue la carte tirée, en improvisation", "You play the drawn card, improvised", "نؤدّي البطاقة المسحوبة ارتجالًا"),
 "rv21": t("Trois mots de Monsieur LeNoir", "Three words from Monsieur LeNoir", "ثلاث كلمات من السيد لونوار"),
 "rv22": t("« En jeu » : on joue", "“En jeu”: we play", "«En jeu»: نلعب"),
 "rv23": t("« Hors-jeu » : on sort du jeu pour en parler", "“Hors-jeu”: we step out of the game to talk", "«Hors-jeu»: نخرج من اللعب لنتحدث"),
 "rv24": t("« Pause » : on s'arrête", "“Pause”: we stop", "«Pause»: نتوقف"),
 "rv25": t("Les films, ce qui les interrompt et la fin de la pièce ne sont pas décrits ici : ils se découvrent.", "The films, what interrupts them and the end of the play are not described here: they are to be discovered.", "لا تُوصَف هنا الأفلام ولا ما يقاطعها ولا نهاية المسرحية: تُكتشف."),
 # roles
 "pn58": t("Animateur·rice de permanence — Accueil & remboursements", "Session host — Welcome & reimbursements", "مضيف/ة الجلسة — الاستقبال والاسترداد"),
 "pn86": t("Alliée solidaire, puis journaliste — Don & questions", "Ally, then journalist — Donation & questions", "حليفة ثم صحفية — تبرّع وأسئلة"),
 "pn87x": t("Peut aussi jouer la journaliste d'une carte-événement", "Can also play the journalist of an event card", "يمكنها أيضًا أداء دور الصحفية في إحدى البطاقات"),
 "pn91": t("Comités", "Committees", "اللجان"),
 "pn92": t("Gestion, finances, bonne entente — Pour les cartes-événement", "Management, finance, good understanding — For the event cards", "التسيير والمالية وحسن التفاهم — لبطاقات الأحداث"),
 "pn96x": t("Tient selon la carte le rôle du comité de gestion, des finances ou de la bonne entente", "Plays, depending on the card, the management, finance or good-understanding committee", "يؤدّي، بحسب البطاقة، دور لجنة التسيير أو المالية أو حسن التفاهم"),
 # Dream IV roles and four cards
 "rl1": t("Rêve II : Nuru tient le bureau, Fatou vient en visite. Rêve IV : Mvua (« pluie ») tient le bureau, Baobab (l'arbre à palabres) vient en visite, dans le rôle que donne la carte tirée.",
          "Dream II: Nuru runs the office, Fatou visits. Dream IV: Mvua (“rain”) runs the office, Baobab (the palaver tree) visits, in the role the drawn card gives.",
          "الحلم الثاني: نورو في المكتب وفاتو تزور. الحلم الرابع: مفوا («مطر») في المكتب وباوباب (شجرة الحوار) يزور، في الدور الذي تحدده البطاقة المسحوبة."),
 "rm_b": t("Bureau · Rêve IV", "Office · Dream IV", "المكتب · الحلم الرابع"),
 "rm_t": t("Tient la permanence — Accueil & réponses", "Runs the session — Welcome & answers", "يدير الجلسة — الاستقبال والأجوبة"),
 "rm1": t("Entre la première et s'installe au bureau, l'ordinateur sert d'accessoire", "Enters first and sits at the desk; the laptop is a prop", "تدخل أولًا وتجلس إلى المكتب؛ الحاسوب مجرد أداة"),
 "rm2": t("Cherche une réponse avec ce que dit le règlement (encadré de la carte)", "Looks for an answer with what the rules say (the card's box)", "تبحث عن جواب بما ينص عليه النظام (إطار البطاقة)"),
 "rm3": t("Sort la dernière : la lumière s'éteint après sa sortie", "Leaves last: the light goes off after she leaves", "تخرج أخيرًا: يُطفأ الضوء بعد خروجها"),
 "rb_b": t("Visite · Rêve IV", "Visitor · Dream IV", "الزيارة · الحلم الرابع"),
 "rb_t": t("La personne de la carte tirée — membre, journaliste, médecin…", "The person on the drawn card — member, journalist, doctor…", "شخص البطاقة المسحوبة — عضو، صحفية، طبيبة…"),
 "rb1": t("Découvre son rôle quand la carte est lue au micro", "Learns the role when the card is read out on the mic", "يعرف دوره حين تُقرأ البطاقة في الميكروفون"),
 "rb2": t("Entre après le bureau et pose la situation de la carte", "Enters after the office and sets out the card's situation", "يدخل بعد المكتب ويعرض وضع البطاقة"),
 "rb3": t("Sort la première, à la fin du dialogue", "Leaves first, at the end of the dialogue", "يخرج أولًا، في نهاية الحوار"),
 "ev425": t("Imprimer les cartes (A4, 4 cartes, 1 page)", "Print the cards (A4, 4 cards, 1 page)", "طباعة البطاقات (A4، 4 بطاقات، صفحة واحدة)"),
 "ev447": t("Carte n°2 · Conflit interne", "Card No. 2 · Internal Conflict", "البطاقة رقم 2 · نزاع داخلي"),
 "ev461": t("Carte n°3 · Question inattendue", "Card No. 3 · Unexpected Question", "البطاقة رقم 3 · سؤال غير متوقع"),
}
def who(fr_list, en_list, ar_list): return t("<strong>Qui joue :</strong> "+fr_list, "<strong>Who plays:</strong> "+en_list, "<strong>من يلعب:</strong> "+ar_list)
W = {
 "ev429": (f"{N} + {F}", f"{N} + {F}", f"{na} + {fa}"),
 "ev436": (f"{N} + {B} (comité de gestion)", f"{N} + {B} (management committee)", f"{na} + {ba} (لجنة التسيير)"),
 "ev443": (f"{M} (bureau) + {B} (visite)", f"{M} (office) + {B} (visitor)", f"{ma} (المكتب) + {ba} (الزيارة)"),
 "ev450": (f"{M} (bureau) + {B} (visite)", f"{M} (office) + {B} (visitor)", f"{ma} (المكتب) + {ba} (الزيارة)"),
 "ev464": (f"{M} (bureau) + {B} (journaliste)", f"{M} (office) + {B} (journalist)", f"{ma} (المكتب) + {ba} (صحفي)"),
 "ev478": (f"{M} (bureau) + {B} (visite)", f"{M} (office) + {B} (visitor)", f"{ma} (المكتب) + {ba} (الزيارة)"),
}
for k, v in W.items(): D[k] = who(*v)
D.update({
 # card 1 becomes the medical emergency (first simulation), card 4 the visiting doctor
 "ev440": t("Carte n°1 · Urgence médicale", "Card No. 1 · Medical Emergency", "البطاقة رقم 1 · حالة طبية طارئة"),
 "ev441": t("Une personne arrive très malade", "Someone Arrives Very Ill", "شخص يصل وهو مريض جدًا"),
 "ev442": t("Quelqu'un entre pendant la permanence, visiblement en détresse : fièvre, fortes douleurs. La SASP n'est pas un cabinet médical. Que fait-on tout de suite ? Qui appelle qui ?", "Someone walks in during the session, clearly in distress: fever, strong pain. SASP is not a medical practice. What do you do right away? Who calls whom?", "يدخل شخص أثناء الجلسة وهو في ضيق واضح: حمّى وآلام شديدة. SASP ليست عيادة طبية. ماذا نفعل فورًا؟ ومن يتصل بمن؟"),
 "ev446": t("Le règlement ne prévoit rien pour une urgence pendant la permanence : la SASP rembourse des soins, elle n'en donne pas. En urgence, on appelle le 112.", "The rules say nothing about an emergency during a session: SASP reimburses care, it does not provide it. In an emergency, call 112.", "لا ينص النظام على شيء بشأن حالة طارئة أثناء الجلسة: SASP تسترد تكاليف العلاج ولا تقدّمه. في الحالات الطارئة نتصل بالرقم 112."),
 "ev475": t("Carte n°4 · Offre de soins", "Card No. 4 · Offer of Care", "البطاقة رقم 4 · عرض رعاية"),
 "ev476": t("Une médecin propose ses services", "A Doctor Offers Her Services", "طبيبة تعرض خدماتها"),
 "ev477": t("Une médecin agréée passe à la permanence et propose des consultations gratuites aux membres, un soir par mois. Peut-on accepter ? Comment protéger l'anonymat des membres ? Qui décide ?", "A licensed doctor drops by the session and offers free consultations to members, one evening a month. Can you accept? How do you protect members' anonymity? Who decides?", "تمرّ طبيبة مرخّصة بالجلسة وتعرض استشارات مجانية للأعضاء، أمسية في الشهر. هل نقبل؟ كيف نحمي سرّية هوية الأعضاء؟ ومن يقرر؟"),
 "ev481": t("Le règlement ne prévoit pas d'offre de soins par des bénévoles. Les décisions collectives se prennent par consentement en AG ; les comités n'ont pas de pouvoir de décision sans mandat exprès de l'AG. L'anonymat des membres reste garanti.", "The rules do not cover care offered by volunteers. Collective decisions are taken by consent at the General Assembly; committees have no decision-making power without an express mandate from it. Members' anonymity stays guaranteed.", "لا يتناول النظام الرعاية التي يقدّمها متطوعون. تُتخذ القرارات الجماعية بالتوافق في الجمعية العامة؛ ولا سلطة قرار للجان دون تفويض صريح منها. وتبقى سرّية هوية الأعضاء مضمونة."),
 "ev464": who("Mvua (bureau) + Baobab (journaliste)", "Mvua (office) + Baobab (journalist)", "مفوا (المكتب) + باوباب (صحفية)"),
 "ev478": who("Mvua (bureau) + Baobab (médecin)", "Mvua (office) + Baobab (doctor)", "مفوا (المكتب) + باوباب (طبيبة)"),
 "ev443": who("Mvua (bureau) + Baobab (visite)", "Mvua (office) + Baobab (visitor)", "مفوا (المكتب) + باوباب (الزيارة)"),
})
if __name__ == "__main__":
    json.dump({"cast": CAST, "strings": D}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dreams.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(D), "strings")
