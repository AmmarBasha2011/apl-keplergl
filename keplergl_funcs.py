"""مولّد تلقائياً — مكتبة keplergl لـ APL.

مكتبة keplergl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية keplergl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KEPLERGL_FUNCS = {
    "كيبليرجل_سيرياليزيرس_بيانات_إلى_جسون": "keplergl.serializers.data_to_json",
    "كيبليرجل_سيرياليزيرس_بيانات_فروم_جسون": "keplergl.serializers.data_from_json",
    "كيبليرجل_سيرياليزيرس_سيرياليز_جيوداتافرام": "keplergl.serializers.serialize_geodataframe",
    "كيبليرجل_سيرياليزيرس_سيرياليز_داتاسيت": "keplergl.serializers.serialize_dataset",
    "كيبليرجل_سيرياليزيرس_سيرياليز_داتافرام": "keplergl.serializers.serialize_dataframe",
    "كيبليرجل_ويدجيت_كيبلير_جل": "keplergl.widget.KeplerGl",
    "كيبليرجل_ويدجيت_كيبلير_جل_أضف_بيانات": "keplergl.widget.KeplerGl.add_data",
    "كيبليرجل_ويدجيت_كيبلير_جل_ساف_إلى_هتمل": "keplergl.widget.KeplerGl.save_to_html",
}

KEPLERGL_CONSTS = {
    "كيبليرجل_سيرياليزيرس_DEBUG": "keplergl.serializers.DEBUG",
    "كيبليرجل_ويدجيت_افتراضي_كيبلير_GL_CDN_فيرسيون": "keplergl.widget.DEFAULT_KEPLER_GL_CDN_VERSION",
}

IMPORT_MODULES = ['keplergl', 'keplergl.serializers', 'keplergl.widget']
IMPORT_CHECK = r"(?<![\w.])(?:keplergl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KEPLERGL_HELP = [
    "# keplergl - مكتبة keplergl للغة APL",
]

_KEPLERGL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _keplergl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KEPLERGL_CONSTS:
        return KEPLERGL_CONSTS[word]
    if word in KEPLERGL_FUNCS:
        return KEPLERGL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KEPLERGL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KEPLERGL_TOKEN.sub(_keplergl_replace, text)
