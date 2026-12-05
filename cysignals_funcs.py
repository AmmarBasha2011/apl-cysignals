"""مولّد تلقائياً — مكتبة cysignals لـ APL.

مكتبة cysignals للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cysignals، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CYSIGNALS_FUNCS = {
    "سيسيجنالس_بسيليكت_P_سيليكتير": "cysignals.pselect.PSelecter",
    "سيسيجنالس_بسيليكت_P_سيليكتير_بسيليكت": "cysignals.pselect.PSelecter.pselect",
    "سيسيجنالس_بسيليكت_P_سيليكتير_نوم": "cysignals.pselect.PSelecter.sleep",
    "سيسيجنالس_بيسيجنالس_تشانجيسيجنال": "cysignals.pysignals.changesignal",
    "سيسيجنالس_بيسيجنالس_سيج_اكتيون": "cysignals.pysignals.SigAction",
    "سيسيجنالس_بيسيجنالس_كونتينسيجنالس": "cysignals.pysignals.containsignals",
    "سيسيجنالس_سيجنالس_الارم_ينتيروبت": "cysignals.signals.AlarmInterrupt",
    "سيسيجنالس_سيجنالس_سيجنال_خطأ": "cysignals.signals.SignalError",
}

CYSIGNALS_CONSTS = {
}

IMPORT_MODULES = ['cysignals', 'cysignals.pselect', 'cysignals.pysignals', 'cysignals.signals']
IMPORT_CHECK = r"(?<![\w.])(?:cysignals)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CYSIGNALS_HELP = [
    "# cysignals - مكتبة cysignals للغة APL",
]

_CYSIGNALS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cysignals_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CYSIGNALS_CONSTS:
        return CYSIGNALS_CONSTS[word]
    if word in CYSIGNALS_FUNCS:
        return CYSIGNALS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CYSIGNALS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CYSIGNALS_TOKEN.sub(_cysignals_replace, text)
