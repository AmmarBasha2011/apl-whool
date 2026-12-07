"""مولّد تلقائياً — مكتبة whool لـ APL.

مكتبة whool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية whool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHOOL_FUNCS = {
    "وهول_بويلدابي_بريبار_ميتاداتا_فور_بويلد_وهيل": "whool.buildapi.prepare_metadata_for_build_wheel",
    "وهول_بويلدابي_بويلد_سديست": "whool.buildapi.build_sdist",
    "وهول_بويلدابي_بويلد_وهيل": "whool.buildapi.build_wheel",
    "وهول_بويلدابي_بويلد_يديتابل": "whool.buildapi.build_editable",
    "وهول_بويلدابي_نو_سكم_فاوند": "whool.buildapi.NoScmFound",
    "وهول_بويلدابي_ونسوبورتيد_وبيراتيون": "whool.buildapi.UnsupportedOperation",
    "وهول_بويلدابي_وهول_استثناء": "whool.buildapi.WhoolException",
    "وهول_كلي_مين": "whool.cli.main",
    "وهول_وتيلس_حمّل_بيبروجيكت_تومل": "whool.utils.load_pyproject_toml",
    "وهول_ينيت_ينيت": "whool.init.init",
    "وهول_ينيت_ينيت_ادون_دير": "whool.init.init_addon_dir",
}

WHOOL_CONSTS = {
    "وهول_بويلدابي_TAG": "whool.buildapi.TAG",
    "وهول_ينيت_BUILD_سيستيم_TOML": "whool.init.BUILD_SYSTEM_TOML",
}

IMPORT_MODULES = ['whool', 'whool.buildapi', 'whool.cli', 'whool.init', 'whool.utils']
IMPORT_CHECK = r"(?<![\w.])(?:whool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHOOL_HELP = [
    "# whool - مكتبة whool للغة APL",
]

_WHOOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHOOL_CONSTS:
        return WHOOL_CONSTS[word]
    if word in WHOOL_FUNCS:
        return WHOOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHOOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHOOL_TOKEN.sub(_whool_replace, text)
