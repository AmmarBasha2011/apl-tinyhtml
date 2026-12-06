"""مولّد تلقائياً — مكتبة tinyhtml لـ APL.

مكتبة tinyhtml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tinyhtml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TINYHTML_FUNCS = {
    "تينيهتمل_راو": "tinyhtml.raw",
    "تينيهتمل_راو_ريندير_ينتو": "tinyhtml.raw.render_into",
    "تينيهتمل_ريندير": "tinyhtml.render",
    "تينيهتمل_ريندير_ينتو": "tinyhtml.render_into",
    "تينيهتمل_سوبورتس_جوبيتير_ريبر_HTML": "tinyhtml.SupportsJupyterReprHTML",
    "تينيهتمل_سوبورتس_دوندير_HTML": "tinyhtml.SupportsDunderHTML",
    "تينيهتمل_فراج": "tinyhtml.Frag",
    "تينيهتمل_فراج_2": "tinyhtml.frag",
    "تينيهتمل_فراج_ريندير": "tinyhtml.Frag.render",
    "تينيهتمل_فراج_ريندير_ينتو": "tinyhtml.Frag.render_into",
    "تينيهتمل_فراج_ريندير_ينتو_2": "tinyhtml.frag.render_into",
    "تينيهتمل_ه": "tinyhtml.h",
    "تينيهتمل_ه_ريندير_ينتو": "tinyhtml.h.render_into",
    "تينيهتمل_هتمل": "tinyhtml.html",
    "تينيهتمل_هتمل_ريندير_ينتو": "tinyhtml.html.render_into",
}

TINYHTML_CONSTS = {
}

IMPORT_MODULES = ['tinyhtml']
IMPORT_CHECK = r"(?<![\w.])(?:tinyhtml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TINYHTML_HELP = [
    "# tinyhtml - مكتبة tinyhtml للغة APL",
]

_TINYHTML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tinyhtml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TINYHTML_CONSTS:
        return TINYHTML_CONSTS[word]
    if word in TINYHTML_FUNCS:
        return TINYHTML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TINYHTML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TINYHTML_TOKEN.sub(_tinyhtml_replace, text)
