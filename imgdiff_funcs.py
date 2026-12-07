"""مولّد تلقائياً — مكتبة imgdiff لـ APL.

مكتبة imgdiff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية imgdiff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMGDIFF_FUNCS = {
    "يمجديف_بارس_كولور": "imgdiff.parse_color",
    "يمجديف_بروجريس": "imgdiff.Progress",
    "يمجديف_بروجريس_التالي": "imgdiff.Progress.next",
    "يمجديف_بروجريس_دون": "imgdiff.Progress.done",
    "يمجديف_بيست_ديف": "imgdiff.best_diff",
    "يمجديف_بيك_ورينتاتيون": "imgdiff.pick_orientation",
    "يمجديف_تشيك_كولور": "imgdiff.check_color",
    "يمجديف_تويك_ديف": "imgdiff.tweak_diff",
    "يمجديف_تيل_يماجيس": "imgdiff.tile_images",
    "يمجديف_ديف": "imgdiff.diff",
    "يمجديف_ديف_بادنيس": "imgdiff.diff_badness",
    "يمجديف_سباون_فيوير": "imgdiff.spawn_viewer",
    "يمجديف_سلو_هيغليغت": "imgdiff.slow_highlight",
    "يمجديف_سيمبل_هيغليغت": "imgdiff.simple_highlight",
    "يمجديف_مهلة": "imgdiff.Timeout",
    "يمجديف_مي_خيار": "imgdiff.MyOption",
    "يمجديف_مين": "imgdiff.main",
}

IMGDIFF_CONSTS = {
}

IMPORT_MODULES = ['imgdiff']
IMPORT_CHECK = r"(?<![\w.])(?:imgdiff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMGDIFF_HELP = [
    "# imgdiff - مكتبة imgdiff للغة APL",
]

_IMGDIFF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _imgdiff_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMGDIFF_CONSTS:
        return IMGDIFF_CONSTS[word]
    if word in IMGDIFF_FUNCS:
        return IMGDIFF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMGDIFF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMGDIFF_TOKEN.sub(_imgdiff_replace, text)
