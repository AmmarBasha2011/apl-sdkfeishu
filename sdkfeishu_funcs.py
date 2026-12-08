"""مولّد تلقائياً — مكتبة sdkfeishu لـ APL.

مكتبة SDKFeishu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية SDKFeishu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SDKFEISHU_FUNCS = {
    "SDK_فيشو_SDK_فيشو_بيتابل": "SDKFeishu.SDKFeishu.Bitable",
    "SDK_فيشو_SDK_فيشو_بيتابل_إنشاء_تابل_ريكورد": "SDKFeishu.SDKFeishu.Bitable.create_table_record",
    "SDK_فيشو_SDK_فيشو_بيتابل_احذف_تابل_ريكورد": "SDKFeishu.SDKFeishu.Bitable.delete_table_record",
    "SDK_فيشو_SDK_فيشو_بيتابل_جد_تابل_ريكورد": "SDKFeishu.SDKFeishu.Bitable.find_table_record",
    "SDK_فيشو_SDK_فيشو_بيتابل_جلب_ويكي_تشيلد_سباك_قائمة": "SDKFeishu.SDKFeishu.Bitable.get_wiki_child_space_list",
    "SDK_فيشو_SDK_فيشو_بيتابل_جلب_ويكي_سباك_قائمة": "SDKFeishu.SDKFeishu.Bitable.get_wiki_space_list",
    "SDK_فيشو_SDK_فيشو_بيتابل_جلب_ويكي_سباك_معلومات": "SDKFeishu.SDKFeishu.Bitable.get_wiki_space_info",
    "SDK_فيشو_SDK_فيشو_بيتابل_حدّث_تابل_ريكورد": "SDKFeishu.SDKFeishu.Bitable.update_table_record",
    "SDK_فيشو_SDK_فيشو_بيتابل_دونلود_ميديا_حسب_لينك": "SDKFeishu.SDKFeishu.Bitable.download_media_by_link",
    "SDK_فيشو_SDK_فيشو_بيتابل_وبلود_ميديا": "SDKFeishu.SDKFeishu.Bitable.upload_media",
    "SDK_فيشو_SDK_فيشو_جلب_اكسيس_توكين": "SDKFeishu.SDKFeishu.get_access_token",
}

SDKFEISHU_CONSTS = {
}

IMPORT_MODULES = ['SDKFeishu', 'SDKFeishu.SDKFeishu']
IMPORT_CHECK = r"(?<![\w.])(?:SDKFeishu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SDKFEISHU_HELP = [
    "# sdkfeishu - مكتبة SDKFeishu للغة APL",
]

_SDKFEISHU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sdkfeishu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SDKFEISHU_CONSTS:
        return SDKFEISHU_CONSTS[word]
    if word in SDKFEISHU_FUNCS:
        return SDKFEISHU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SDKFEISHU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SDKFEISHU_TOKEN.sub(_sdkfeishu_replace, text)
