"""مولّد تلقائياً — مكتبة ansiwrap لـ APL.

مكتبة ansiwrap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansiwrap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSIWRAP_FUNCS = {
    "انسيوراب_انسيستات_ANSI_حالة": "ansiwrap.ansistate.ANSIState",
    "انسيوراب_انسيستات_ANSI_حالة_استهلك": "ansiwrap.ansistate.ANSIState.consume",
    "انسيوراب_انسيستات_ANSI_حالة_كود": "ansiwrap.ansistate.ANSIState.code",
    "انسيوراب_كور_انسي_تيرمينات_أسطر": "ansiwrap.core.ansi_terminate_lines",
    "انسيوراب_كور_انسيلين": "ansiwrap.core.ansilen",
    "انسيوراب_كور_ستريب_كولور": "ansiwrap.core.strip_color",
    "انسيوراب_كور_شورتين": "ansiwrap.core.shorten",
    "انسيوراب_كور_فيل": "ansiwrap.core.fill",
    "انسيوراب_كور_وراب": "ansiwrap.core.wrap",
}

ANSIWRAP_CONSTS = {
}

IMPORT_MODULES = ['ansiwrap', 'ansiwrap.ansistate', 'ansiwrap.core']
IMPORT_CHECK = r"(?<![\w.])(?:ansiwrap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSIWRAP_HELP = [
    "# ansiwrap - مكتبة ansiwrap للغة APL",
]

_ANSIWRAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansiwrap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSIWRAP_CONSTS:
        return ANSIWRAP_CONSTS[word]
    if word in ANSIWRAP_FUNCS:
        return ANSIWRAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSIWRAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSIWRAP_TOKEN.sub(_ansiwrap_replace, text)
