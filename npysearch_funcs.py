"""مولّد تلقائياً — مكتبة npysearch لـ APL.

مكتبة npysearch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية npysearch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NPYSEARCH_FUNCS = {
    "مكتبة_اقرأ_فاستا": "npysearch.read_fasta",
    "مكتبة_اقرأ_كسف": "npysearch.read_csv",
    "مكتبة_اكتب_فاستا": "npysearch.write_fasta",
    "مكتبة_بلاست": "npysearch.blast",
    "مكتبة_سيجار_نص": "npysearch.cigar_string",
}

NPYSEARCH_CONSTS = {
}

IMPORT_MODULES = ['npysearch']
IMPORT_CHECK = r"(?<![\w.])(?:npysearch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NPYSEARCH_HELP = [
    "# npysearch - مكتبة npysearch للغة APL",
]

_NPYSEARCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _npysearch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NPYSEARCH_CONSTS:
        return NPYSEARCH_CONSTS[word]
    if word in NPYSEARCH_FUNCS:
        return NPYSEARCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NPYSEARCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NPYSEARCH_TOKEN.sub(_npysearch_replace, text)
