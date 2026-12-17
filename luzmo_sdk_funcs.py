"""مولّد تلقائياً — مكتبة luzmo_sdk لـ APL.

مكتبة luzmo_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية luzmo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LUZMO_SDK_FUNCS = {
    "لوزمو_لوزمو_لوزمو": "luzmo.luzmo.Luzmo",
    "لوزمو_لوزمو_لوزمو_إنشاء": "luzmo.luzmo.Luzmo.create",
    "لوزمو_لوزمو_لوزمو_احذف": "luzmo.luzmo.Luzmo.delete",
    "لوزمو_لوزمو_لوزمو_اسوسيات": "luzmo.luzmo.Luzmo.associate",
    "لوزمو_لوزمو_لوزمو_جلب": "luzmo.luzmo.Luzmo.get",
    "لوزمو_لوزمو_لوزمو_حدّث": "luzmo.luzmo.Luzmo.update",
    "لوزمو_لوزمو_لوزمو_ديسوسيات": "luzmo.luzmo.Luzmo.dissociate",
    "لوزمو_لوزمو_لوزمو_كويري": "luzmo.luzmo.Luzmo.query",
    "لوزمو_لوزمو_لوزمو_هيلب": "luzmo.luzmo.Luzmo.help",
}

LUZMO_SDK_CONSTS = {
}

IMPORT_MODULES = ['luzmo', 'luzmo.luzmo']
IMPORT_CHECK = r"(?<![\w.])(?:luzmo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LUZMO_SDK_HELP = [
    "# luzmo_sdk - مكتبة luzmo_sdk للغة APL",
]

_LUZMO_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _luzmo_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LUZMO_SDK_CONSTS:
        return LUZMO_SDK_CONSTS[word]
    if word in LUZMO_SDK_FUNCS:
        return LUZMO_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LUZMO_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LUZMO_SDK_TOKEN.sub(_luzmo_sdk_replace, text)
