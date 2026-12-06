"""مولّد تلقائياً — مكتبة mo_future لـ APL.

مكتبة mo_future للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mo_future، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MO_FUTURE_FUNCS = {
    "مو_فوتور_NEXT": "mo_future.NEXT",
    "مو_فوتور_أول": "mo_future.first",
    "مو_فوتور_التالي": "mo_future.next",
    "مو_فوتور_بدّل": "mo_future.transpose",
    "مو_فوتور_جلب_فونكتيون_ارجومينتس": "mo_future.get_function_arguments",
    "مو_فوتور_جلب_فونكتيون_اسم": "mo_future.get_function_name",
    "مو_فوتور_جلب_فونكتيون_ديفاولتس": "mo_future.get_function_defaults",
    "مو_فوتور_جلب_فونكتيون_كود": "mo_future.get_function_code",
    "مو_فوتور_ديكورات": "mo_future.decorate",
    "مو_فوتور_رتّب_وسينج_كمب": "mo_future.sort_using_cmp",
    "مو_فوتور_رتّب_وسينج_مفتاح": "mo_future.sort_using_key",
    "مو_فوتور_سطّح": "mo_future.flatten",
    "مو_فوتور_عناصر": "mo_future.items",
    "مو_فوتور_مدّد": "mo_future.extend",
    "مو_فوتور_موكابل": "mo_future.Mockable",
    "مو_فوتور_موكابل_2": "mo_future.mockable",
    "مو_فوتور_هل_بيناري": "mo_future.is_binary",
    "مو_فوتور_هل_نص": "mo_future.is_text",
    "مو_فوتور_وتكفرومتيميستامب": "mo_future.utcfromtimestamp",
    "مو_فوتور_يتيريتيمس": "mo_future.iteritems",
}

MO_FUTURE_CONSTS = {
    "مو_فوتور_POS_INF": "mo_future.POS_INF",
    "مو_فوتور_PY2": "mo_future.PY2",
    "مو_فوتور_PY3": "mo_future.PY3",
    "مو_فوتور_PYPY": "mo_future.PYPY",
}

IMPORT_MODULES = ['mo_future']
IMPORT_CHECK = r"(?<![\w.])(?:mo_future)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MO_FUTURE_HELP = [
    "# mo_future - مكتبة mo_future للغة APL",
]

_MO_FUTURE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mo_future_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MO_FUTURE_CONSTS:
        return MO_FUTURE_CONSTS[word]
    if word in MO_FUTURE_FUNCS:
        return MO_FUTURE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MO_FUTURE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MO_FUTURE_TOKEN.sub(_mo_future_replace, text)
