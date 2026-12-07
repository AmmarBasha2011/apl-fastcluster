"""مولّد تلقائياً — مكتبة fastcluster لـ APL.

مكتبة fastcluster للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastcluster، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTCLUSTER_FUNCS = {
    "فاستكلوستير_سينترويد": "fastcluster.centroid",
    "فاستكلوستير_سينجل": "fastcluster.single",
    "فاستكلوستير_كومبليت": "fastcluster.complete",
    "فاستكلوستير_لينكاج": "fastcluster.linkage",
    "فاستكلوستير_لينكاج_فيكتور": "fastcluster.linkage_vector",
    "فاستكلوستير_متوسط": "fastcluster.average",
    "فاستكلوستير_وارد": "fastcluster.ward",
    "فاستكلوستير_وسيط": "fastcluster.median",
    "فاستكلوستير_ويغتيد": "fastcluster.weighted",
}

FASTCLUSTER_CONSTS = {
}

IMPORT_MODULES = ['fastcluster']
IMPORT_CHECK = r"(?<![\w.])(?:fastcluster)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTCLUSTER_HELP = [
    "# fastcluster - مكتبة fastcluster للغة APL",
]

_FASTCLUSTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastcluster_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTCLUSTER_CONSTS:
        return FASTCLUSTER_CONSTS[word]
    if word in FASTCLUSTER_FUNCS:
        return FASTCLUSTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTCLUSTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTCLUSTER_TOKEN.sub(_fastcluster_replace, text)
