"""مولّد تلقائياً — مكتبة hidapi لـ APL.

مكتبة hid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIDAPI_FUNCS = {
    "هيد_ديفيك": "hid.device",
    "هيد_ديفيك_أغلق": "hid.device.close",
    "هيد_ديفيك_افتح": "hid.device.open",
    "هيد_ديفيك_افتح_مسار": "hid.device.open_path",
    "هيد_ديفيك_اقرأ": "hid.device.read",
    "هيد_ديفيك_اكتب": "hid.device.write",
    "هيد_ديفيك_جلب_ريبورت_ديسكريبتور": "hid.device.get_report_descriptor",
    "هيد_ديفيك_جلب_سيريال_رقم_نص": "hid.device.get_serial_number_string",
    "هيد_ديفيك_جلب_ضرب_نص": "hid.device.get_product_string",
    "هيد_ديفيك_جلب_فيتور_ريبورت": "hid.device.get_feature_report",
    "هيد_ديفيك_جلب_مانوفاكتورير_نص": "hid.device.get_manufacturer_string",
    "هيد_ديفيك_جلب_ينبوت_ريبورت": "hid.device.get_input_report",
    "هيد_ديفيك_جلب_ينديكسيد_نص": "hid.device.get_indexed_string",
    "هيد_ديفيك_خطأ": "hid.device.error",
    "هيد_ديفيك_سيند_فيتور_ريبورت": "hid.device.send_feature_report",
    "هيد_ديفيك_ضبط_نونبلوكينج": "hid.device.set_nonblocking",
}

HIDAPI_CONSTS = {
}

IMPORT_MODULES = ['hid']
IMPORT_CHECK = r"(?<![\w.])(?:hid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIDAPI_HELP = [
    "# hidapi - مكتبة hid للغة APL",
]

_HIDAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hidapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIDAPI_CONSTS:
        return HIDAPI_CONSTS[word]
    if word in HIDAPI_FUNCS:
        return HIDAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIDAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIDAPI_TOKEN.sub(_hidapi_replace, text)
