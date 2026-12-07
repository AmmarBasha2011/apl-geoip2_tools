"""مولّد تلقائياً — مكتبة geoip2_tools لـ APL.

مكتبة geoip2_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geoip2_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOIP2_TOOLS_FUNCS = {
    "جيويب_2_تولس_داتاباس_جيويب_2_بيانات_أساس": "geoip2_tools.database.Geoip2DataBase",
    "جيويب_2_تولس_داتاباس_جيويب_2_بيانات_أساس_دونلود": "geoip2_tools.database.Geoip2DataBase.download",
    "جيويب_2_تولس_داتاباس_جيويب_2_بيانات_أساس_دونلود_بارامس": "geoip2_tools.database.Geoip2DataBase.download_params",
    "جيويب_2_تولس_داتاباس_جيويب_2_بيانات_أساس_وبداتيد_عند": "geoip2_tools.database.Geoip2DataBase.updated_at",
    "جيويب_2_تولس_داتاباس_جيويب_2_بيانات_أساس_يكسيستس": "geoip2_tools.database.Geoip2DataBase.exists",
    "جيويب_2_تولس_ماناجير_جيويب_2_بيانات_أساس_ماناجير": "geoip2_tools.manager.Geoip2DataBaseManager",
    "جيويب_2_تولس_ماناجير_جيويب_2_بيانات_أساس_ماناجير_افتح_داتاباس": "geoip2_tools.manager.Geoip2DataBaseManager.open_database",
    "جيويب_2_تولس_ماناجير_جيويب_2_بيانات_أساس_ماناجير_هل_ليسينس_مفتاح_افيلابل": "geoip2_tools.manager.Geoip2DataBaseManager.is_license_key_available",
    "جيويب_2_تولس_وتيلس_يكستراكت_ملف_إلى": "geoip2_tools.utils.extract_file_to",
    "جيويب_2_تولس_يكسيبتيونس_جيويب_2_تولس_خطأ": "geoip2_tools.exceptions.Geoip2ToolsError",
    "جيويب_2_تولس_يكسيبتيونس_داتاباس_نوت_يكسيستس": "geoip2_tools.exceptions.DatabaseNotExists",
    "جيويب_2_تولس_يكسيبتيونس_كاتش": "geoip2_tools.exceptions.catch",
}

GEOIP2_TOOLS_CONSTS = {
    "جيويب_2_تولس_داتاباس_افتراضي_جيويب2_TOOLS_ديريكتوري": "geoip2_tools.database.DEFAULT_GEOIP2_TOOLS_DIRECTORY",
    "جيويب_2_تولس_داتاباس_جيويب2_TOOLS_ديريكتوري": "geoip2_tools.database.GEOIP2_TOOLS_DIRECTORY",
    "جيويب_2_تولس_داتاباس_جيويب2_دونلود_URL": "geoip2_tools.database.GEOIP2_DOWNLOAD_URL",
    "جيويب_2_تولس_داتاباس_جيويب2_ماكسميند_ليسينس_KEY_ينفنام": "geoip2_tools.database.GEOIP2_MAXMIND_LICENSE_KEY_ENVNAME",
    "جيويب_2_تولس_داتاباس_دونلود_CHUNK_SIZE": "geoip2_tools.database.DOWNLOAD_CHUNK_SIZE",
    "جيويب_2_تولس_ماناجير_جيويب2_ماكسميند_ليسينس_KEY_ينفنام": "geoip2_tools.manager.GEOIP2_MAXMIND_LICENSE_KEY_ENVNAME",
}

IMPORT_MODULES = ['geoip2_tools', 'geoip2_tools.database', 'geoip2_tools.exceptions', 'geoip2_tools.manager', 'geoip2_tools.utils']
IMPORT_CHECK = r"(?<![\w.])(?:geoip2_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOIP2_TOOLS_HELP = [
    "# geoip2_tools - مكتبة geoip2_tools للغة APL",
]

_GEOIP2_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geoip2_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOIP2_TOOLS_CONSTS:
        return GEOIP2_TOOLS_CONSTS[word]
    if word in GEOIP2_TOOLS_FUNCS:
        return GEOIP2_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOIP2_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOIP2_TOOLS_TOKEN.sub(_geoip2_tools_replace, text)
