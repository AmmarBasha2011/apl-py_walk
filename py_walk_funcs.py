"""مولّد تلقائياً — مكتبة py_walk لـ APL.

مكتبة py_walk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_walk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_WALK_FUNCS = {
    "بي_والك_موديلس_باتيرن_باتيرن": "py_walk.models.pattern.Pattern",
    "بي_والك_موديلس_باتيرن_باتيرن_طابق": "py_walk.models.pattern.Pattern.match",
    "بي_والك_موديلس_بارسير_بارسير": "py_walk.models.parser.Parser",
    "بي_والك_موديلس_بارسير_بارسير_طابق": "py_walk.models.parser.Parser.match",
    "بي_والك_يكسيبتيونس_بي_والك_استثناء": "py_walk.exceptions.PyWalkException",
    "بي_والك_يكسيبتيونس_بي_والك_خطأ": "py_walk.exceptions.PyWalkError",
    "بي_والك_يكسيبتيونس_بي_والك_ينبوت_خطأ": "py_walk.exceptions.PyWalkInputError",
    "بي_والك_يكسيبتيونس_بي_والك_ينتيرنال_خطأ": "py_walk.exceptions.PyWalkInternalError",
}

PY_WALK_CONSTS = {
}

IMPORT_MODULES = ['py_walk', 'py_walk.entrypoints.get_parser_from_file', 'py_walk.entrypoints.get_parser_from_list', 'py_walk.entrypoints.get_parser_from_text', 'py_walk.entrypoints.pattern_text_to_pattern_list', 'py_walk.entrypoints.walk', 'py_walk.exceptions', 'py_walk.models.parser', 'py_walk.models.pattern']
IMPORT_CHECK = r"(?<![\w.])(?:py_walk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_WALK_HELP = [
    "# py_walk - مكتبة py_walk للغة APL",
]

_PY_WALK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_walk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_WALK_CONSTS:
        return PY_WALK_CONSTS[word]
    if word in PY_WALK_FUNCS:
        return PY_WALK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_WALK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_WALK_TOKEN.sub(_py_walk_replace, text)
