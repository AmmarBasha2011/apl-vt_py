"""مولّد تلقائياً — مكتبة vt_py لـ APL.

مكتبة vt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VT_PY_FUNCS = {
    "فت_خطأ_API_خطأ": "vt.error.APIError",
    "فت_خطأ_API_خطأ_فروم_قاموس": "vt.error.APIError.from_dict",
    "فت_فيد_فيد": "vt.feed.Feed",
    "فت_فيد_فيد_نوع": "vt.feed.FeedType",
    "فت_كلينت_تدفق_ريدير": "vt.client.StreamReader",
    "فت_كلينت_تدفق_ريدير_اقرأ": "vt.client.StreamReader.read",
    "فت_كلينت_تدفق_ريدير_اقرأ_اسينك": "vt.client.StreamReader.read_async",
    "فت_كلينت_تدفق_ريدير_ريداني": "vt.client.StreamReader.readany",
    "فت_كلينت_تدفق_ريدير_ريداني_اسينك": "vt.client.StreamReader.readany_async",
    "فت_كلينت_تدفق_ريدير_ريدتشونك": "vt.client.StreamReader.readchunk",
    "فت_كلينت_تدفق_ريدير_ريدتشونك_اسينك": "vt.client.StreamReader.readchunk_async",
    "فت_كلينت_تدفق_ريدير_ريدلين": "vt.client.StreamReader.readline",
    "فت_كلينت_تدفق_ريدير_ريدلين_اسينك": "vt.client.StreamReader.readline_async",
    "فت_كلينت_تدفق_ريدير_ريديكساكتلي": "vt.client.StreamReader.readexactly",
    "فت_كلينت_تدفق_ريدير_ريديكساكتلي_اسينك": "vt.client.StreamReader.readexactly_async",
    "فت_كلينت_كلينت": "vt.client.Client",
    "فت_كلينت_كلينت_أغلق": "vt.client.Client.close",
    "فت_كلينت_كلينت_أغلق_اسينك": "vt.client.Client.close_async",
    "فت_كلينت_كلينت_احذف": "vt.client.Client.delete",
    "فت_كلينت_كلينت_احذف_اسينك": "vt.client.Client.delete_async",
    "فت_كلينت_كلينت_انتظار_فور_اناليسيس_كومبليتيون": "vt.client.Client.wait_for_analysis_completion",
    "فت_كلينت_كلينت_باتش": "vt.client.Client.patch",
    "فت_كلينت_كلينت_باتش_اسينك": "vt.client.Client.patch_async",
    "فت_كلينت_كلينت_باتش_وبجيكت": "vt.client.Client.patch_object",
    "فت_كلينت_كلينت_باتش_وبجيكت_اسينك": "vt.client.Client.patch_object_async",
    "فت_كلينت_كلينت_بوست": "vt.client.Client.post",
    "فت_كلينت_كلينت_بوست_اسينك": "vt.client.Client.post_async",
    "فت_كلينت_كلينت_بوست_وبجيكت": "vt.client.Client.post_object",
    "فت_كلينت_كلينت_بوست_وبجيكت_اسينك": "vt.client.Client.post_object_async",
    "فت_كلينت_كلينت_جلب": "vt.client.Client.get",
    "فت_كلينت_كلينت_جلب_اسينك": "vt.client.Client.get_async",
    "فت_كلينت_كلينت_جلب_بيانات": "vt.client.Client.get_data",
    "فت_كلينت_كلينت_جلب_بيانات_اسينك": "vt.client.Client.get_data_async",
    "فت_كلينت_كلينت_جلب_جسون": "vt.client.Client.get_json",
    "فت_كلينت_كلينت_جلب_جسون_اسينك": "vt.client.Client.get_json_async",
    "فت_كلينت_كلينت_جلب_خطأ_اسينك": "vt.client.Client.get_error_async",
    "فت_كلينت_كلينت_جلب_وبجيكت": "vt.client.Client.get_object",
    "فت_كلينت_كلينت_جلب_وبجيكت_اسينك": "vt.client.Client.get_object_async",
    "فت_كلينت_كلينت_دونلود_اضمم_فيليس": "vt.client.Client.download_zip_files",
    "فت_كلينت_كلينت_دونلود_اضمم_فيليس_اسينك": "vt.client.Client.download_zip_files_async",
    "فت_كلينت_كلينت_دونلود_ملف": "vt.client.Client.download_file",
    "فت_كلينت_كلينت_دونلود_ملف_اسينك": "vt.client.Client.download_file_async",
    "فت_كلينت_كلينت_ريسبونس": "vt.client.ClientResponse",
    "فت_كلينت_كلينت_ريسبونس_اقرأ": "vt.client.ClientResponse.read",
    "فت_كلينت_كلينت_ريسبونس_اقرأ_اسينك": "vt.client.ClientResponse.read_async",
    "فت_كلينت_كلينت_ريسبونس_جسون": "vt.client.ClientResponse.json",
    "فت_كلينت_كلينت_ريسبونس_جسون_اسينك": "vt.client.ClientResponse.json_async",
    "فت_كلينت_كلينت_ريسبونس_نص": "vt.client.ClientResponse.text",
    "فت_كلينت_كلينت_ريسبونس_نص_اسينك": "vt.client.ClientResponse.text_async",
    "فت_كلينت_كلينت_سكان_ملف": "vt.client.Client.scan_file",
    "فت_كلينت_كلينت_سكان_ملف_اسينك": "vt.client.Client.scan_file_async",
    "فت_كلينت_كلينت_سكان_ملف_بريفات": "vt.client.Client.scan_file_private",
    "فت_كلينت_كلينت_سكان_ملف_بريفات_اسينك": "vt.client.Client.scan_file_private_async",
    "فت_كلينت_كلينت_سكان_ورل": "vt.client.Client.scan_url",
    "فت_كلينت_كلينت_سكان_ورل_اسينك": "vt.client.Client.scan_url_async",
    "فت_كلينت_كلينت_سكان_ورل_بريفات": "vt.client.Client.scan_url_private",
    "فت_كلينت_كلينت_سكان_ورل_بريفات_اسينك": "vt.client.Client.scan_url_private_async",
    "فت_كلينت_كلينت_فيد": "vt.client.Client.feed",
    "فت_كلينت_كلينت_مكرر": "vt.client.Client.iterator",
    "فت_كلينت_ورل_يد": "vt.client.url_id",
    "فت_مكرر_مكرر": "vt.iterator.Iterator",
    "فت_وبجيكت_إلى_بلين_قاموس": "vt.object.to_plain_dict",
    "فت_وبجيكت_وبجيكت": "vt.object.Object",
    "فت_وبجيكت_وبجيكت_إلى_قاموس": "vt.object.Object.to_dict",
    "فت_وبجيكت_وبجيكت_جلب": "vt.object.Object.get",
    "فت_وبجيكت_وبجيكت_ضبط_بيانات": "vt.object.Object.set_data",
    "فت_وبجيكت_وبجيكت_فروم_قاموس": "vt.object.Object.from_dict",
    "فت_وبجيكت_وهيستل_بلوير_قاموس": "vt.object.WhistleBlowerDict",
    "فت_وتيلس_ماك_تزامن": "vt.utils.make_sync",
}

VT_PY_CONSTS = {
}

IMPORT_MODULES = ['vt', 'vt.client', 'vt.error', 'vt.feed', 'vt.iterator', 'vt.object', 'vt.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VT_PY_HELP = [
    "# vt_py - مكتبة vt للغة APL",
]

_VT_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vt_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VT_PY_CONSTS:
        return VT_PY_CONSTS[word]
    if word in VT_PY_FUNCS:
        return VT_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VT_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VT_PY_TOKEN.sub(_vt_py_replace, text)
