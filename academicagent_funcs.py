"""مولّد تلقائياً — مكتبة academicagent لـ APL.

مكتبة academicagent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية academicagent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACADEMICAGENT_FUNCS = {
    "اكاديميكاجينت_اجينت_اسك_ولاما": "academicagent.agent.ask_ollama",
    "اكاديميكاجينت_اجينت_جلب_إجمالي_ريسولتس": "academicagent.agent.get_total_results",
    "اكاديميكاجينت_اجينت_جلب_بابير_معلومات": "academicagent.agent.get_paper_info",
    "اكاديميكاجينت_اجينت_حمّل_بدف": "academicagent.agent.load_pdf",
    "اكاديميكاجينت_اجينت_دونلود_ملف": "academicagent.agent.download_file",
    "اكاديميكاجينت_اجينت_شغّل_اجينت": "academicagent.agent.run_agent",
}

ACADEMICAGENT_CONSTS = {
}

IMPORT_MODULES = ['academicagent', 'academicagent.agent']
IMPORT_CHECK = r"(?<![\w.])(?:academicagent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACADEMICAGENT_HELP = [
    "# academicagent - مكتبة academicagent للغة APL",
]

_ACADEMICAGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _academicagent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACADEMICAGENT_CONSTS:
        return ACADEMICAGENT_CONSTS[word]
    if word in ACADEMICAGENT_FUNCS:
        return ACADEMICAGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACADEMICAGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACADEMICAGENT_TOKEN.sub(_academicagent_replace, text)
