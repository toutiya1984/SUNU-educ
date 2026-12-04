"""Construct an editable lesson outline without a network call."""
from datetime import date

COPY = {
    "Français": {
        "title": "Fiche pédagogique",
        "fields": ("Sujet", "Niveau", "Parcours", "Discipline", "Date"),
        "sections": (
            ("Objectif observable", "À la fin de la séance, l’élève pourra expliquer « {query} » avec ses propres mots et donner un exemple appuyé sur le support. À ajuster selon la discipline et le niveau."),
            ("Prérequis et support", "Choisir un court passage adapté à la classe. Relever deux mots ou idées à expliquer. Demander aux élèves ce qu’ils connaissent déjà du sujet."),
            ("Découverte (5 min)", "Présenter le support. Faire relever un élément lié au sujet, puis demander à un élève de montrer où il l’a trouvé."),
            ("Travail guidé (15 min)", "Faire lire ou écouter le passage. Reformuler une idée ensemble, puis demander aux élèves de proposer une autre formulation en binômes."),
            ("Application (10 min)", "Faire produire une réponse courte à partir du support : quelle idée as-tu retenue ? Sur quel élément t’appuies-tu ?"),
            ("Vérification et remédiation (5 min)", "Vérifier si l’idée est juste et si le support est cité. Si besoin, relire un passage plus court et proposer une nouvelle réponse guidée."),
        ),
        "reference": "Extrait fourni par l’enseignant (non vérifié)",
        "missing": "Aucun extrait fourni. Choisir un support avant la séance.",
        "notice": "Brouillon local à adapter et à valider. Aucun programme officiel n’a été vérifié.",
    },
    "Arabe": {
        "title": "مذكرة تربوية",
        "fields": ("الموضوع", "المستوى", "المسار", "المادة", "التاريخ"),
        "sections": (
            ("الهدف التعليمي", "في نهاية الحصة، يشرح المتعلم موضوع «{query}» بكلامه، ويعطي مثالا من السند. يضبط المعلم هذا الهدف حسب المادة والمستوى."),
            ("المكتسبات السابقة والسند", "يختار المعلم مقطعا قصيرا يناسب القسم، ويحدد كلمتين أو فكرتين تحتاجان إلى شرح. يسأل المتعلمين عما يعرفونه عن الموضوع."),
            ("التمهيد (٥ دقائق)", "يعرض المعلم السند، ويطلب من المتعلمين تحديد فكرة مرتبطة بالموضوع والإشارة إلى موضعها."),
            ("النشاط الموجّه (١٥ دقيقة)", "يقرأ المتعلمون المقطع أو يستمعون إليه، ثم يصوغون فكرة منه مع المعلم ويعيدون شرحها في مجموعات ثنائية."),
            ("التطبيق (١٠ دقائق)", "يجيب كل متعلم عن سؤالين: ما الفكرة التي فهمتها؟ وما العبارة أو المثال الذي يدعم جوابك؟"),
            ("التقويم والدعم (٥ دقائق)", "يتأكد المعلم من صحة الفكرة ومن استعمال السند. عند الحاجة، يعيد قراءة مقطع أقصر ويساعد المتعلم على تصحيح جوابه."),
        ),
        "reference": "مقتطف قدّمه المعلم ولم يُتحقّق منه",
        "missing": "لم يُرفق أي مقتطف. يختار المعلم سندا قبل الحصة.",
        "notice": "مسودة قابلة للتعديل والمراجعة. لم يُتحقّق من أي منهاج رسمي.",
    },
}

AR_UNIVERSES = {
    "Francophone": "التعليم بالفرنسية",
    "Écoles arabes classiques": "المدارس العربية التقليدية",
    "Daaras": "الكتاتيب القرآنية",
    "Franco-arabe public": "التعليم الفرنسي العربي العمومي",
    "Franco-arabe privé": "التعليم الفرنسي العربي الخاص",
}

def build_draft(data):
    copy = COPY.get(data["language"])
    if copy is None or data["type"] != "Fiche pédagogique":
        raise ValueError("Le mode local propose une fiche pédagogique en français ou en arabe.")
    query = " ".join(data["query"].split())
    universe = data.get("universe", "")
    if data["language"] == "Arabe":
        universe = AR_UNIVERSES.get(universe, universe)
    values = (query, data["level"], universe, data.get("discipline", ""), date.today().isoformat())
    lines = [copy["title"], copy["notice"], ""]
    lines.extend(f"{label} : {value}" for label, value in zip(copy["fields"], values) if value)
    for label, description in copy["sections"]:
        lines.extend(("", label, description.format(query=query)))
    reference = data.get("reference_non_verifiee")
    lines.extend(("", copy["reference"], reference or copy["missing"]))
    return {"document": "\n".join(lines), "citations": [], "status": "draft", "mode": "local"}
