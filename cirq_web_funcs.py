"""مولّد تلقائياً — مكتبة cirq_web لـ APL.

مكتبة cirq_web للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cirq_web، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CIRQ_WEB_FUNCS = {
    "سيرق_ويب_بلوتش_سفير_بلوتش_سفير_بلوتش_سفير": "cirq_web.bloch_sphere.bloch_sphere.BlochSphere",
    "سيرق_ويب_بلوتش_سفير_بلوتش_سفير_بلوتش_سفير_جلب_كلينت_كود": "cirq_web.bloch_sphere.bloch_sphere.BlochSphere.get_client_code",
    "سيرق_ويب_بلوتش_سفير_بلوتش_سفير_بلوتش_سفير_جلب_ويدجيت_بوندل_اسم": "cirq_web.bloch_sphere.bloch_sphere.BlochSphere.get_widget_bundle_name",
    "سيرق_ويب_سيركويتس_سيركويت_سيركويت_3_D": "cirq_web.circuits.circuit.Circuit3D",
    "سيرق_ويب_سيركويتس_سيركويت_سيركويت_3_D_جلب_كلينت_كود": "cirq_web.circuits.circuit.Circuit3D.get_client_code",
    "سيرق_ويب_سيركويتس_سيركويت_سيركويت_3_D_جلب_ويدجيت_بوندل_اسم": "cirq_web.circuits.circuit.Circuit3D.get_widget_bundle_name",
    "سيرق_ويب_سيركويتس_سيمبولس_افتراضي_ريسولفير": "cirq_web.circuits.symbols.DefaultResolver",
    "سيرق_ويب_سيركويتس_سيمبولس_افتراضي_ريسولفير_ريسولف": "cirq_web.circuits.symbols.DefaultResolver.resolve",
    "سيرق_ويب_سيركويتس_سيمبولس_ريسولف_وبيراتيون": "cirq_web.circuits.symbols.resolve_operation",
    "سيرق_ويب_سيركويتس_سيمبولس_سيمبول_ريسولفير": "cirq_web.circuits.symbols.SymbolResolver",
    "سيرق_ويب_سيركويتس_سيمبولس_سيمبول_ريسولفير_ريسولف": "cirq_web.circuits.symbols.SymbolResolver.resolve",
    "سيرق_ويب_سيركويتس_سيمبولس_سيمبول_معلومات": "cirq_web.circuits.symbols.SymbolInfo",
    "سيرق_ويب_سيركويتس_سيمبولس_سيمبول_معلومات_ونكنون_وبيراتيون": "cirq_web.circuits.symbols.SymbolInfo.unknown_operation",
    "سيرق_ويب_سيركويتس_سيمبولس_وبيراتيون_3_D_سيمبول": "cirq_web.circuits.symbols.Operation3DSymbol",
    "سيرق_ويب_سيركويتس_سيمبولس_وبيراتيون_3_D_سيمبول_إلى_تيبيسكريبت": "cirq_web.circuits.symbols.Operation3DSymbol.to_typescript",
    "سيرق_ويب_ويدجيت_تيست_احذف_وهيتيسباك": "cirq_web.widget_test.remove_whitespace",
    "سيرق_ويب_ويدجيت_تيست_تيست_جينيرات_هتمل_ملف_ويث_بروسير": "cirq_web.widget_test.test_generate_html_file_with_browser",
    "سيرق_ويب_ويدجيت_تيست_تيست_ريبر_هتمل": "cirq_web.widget_test.test_repr_html",
    "سيرق_ويب_ويدجيت_تيست_فاك_ويدجيت": "cirq_web.widget_test.FakeWidget",
    "سيرق_ويب_ويدجيت_تيست_فاك_ويدجيت_جلب_كلينت_كود": "cirq_web.widget_test.FakeWidget.get_client_code",
    "سيرق_ويب_ويدجيت_تيست_فاك_ويدجيت_جلب_ويدجيت_بوندل_اسم": "cirq_web.widget_test.FakeWidget.get_widget_bundle_name",
    "سيرق_ويب_ويدجيت_ويدجيت": "cirq_web.widget.Widget",
    "سيرق_ويب_ويدجيت_ويدجيت_جلب_كلينت_كود": "cirq_web.widget.Widget.get_client_code",
    "سيرق_ويب_ويدجيت_ويدجيت_جلب_ويدجيت_بوندل_اسم": "cirq_web.widget.Widget.get_widget_bundle_name",
    "سيرق_ويب_ويدجيت_ويدجيت_جينيرات_هتمل_ملف": "cirq_web.widget.Widget.generate_html_file",
    "سيرق_ويب_ويدجيت_ينف": "cirq_web.widget.Env",
}

CIRQ_WEB_CONSTS = {
}

IMPORT_MODULES = ['cirq_web', 'cirq_web.bloch_sphere.bloch_sphere', 'cirq_web.circuits.circuit', 'cirq_web.circuits.symbols', 'cirq_web.widget', 'cirq_web.widget_test']
IMPORT_CHECK = r"(?<![\w.])(?:cirq_web)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CIRQ_WEB_HELP = [
    "# cirq_web - مكتبة cirq_web للغة APL",
]

_CIRQ_WEB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cirq_web_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CIRQ_WEB_CONSTS:
        return CIRQ_WEB_CONSTS[word]
    if word in CIRQ_WEB_FUNCS:
        return CIRQ_WEB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CIRQ_WEB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CIRQ_WEB_TOKEN.sub(_cirq_web_replace, text)
