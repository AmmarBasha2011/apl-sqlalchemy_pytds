"""مولّد تلقائياً — مكتبة sqlalchemy_pytds لـ APL.

مكتبة sqlalchemy_pytds للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_pytds، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_PYTDS_FUNCS = {
    "سقلالتشيمي_بيتدس_دياليكت_MSSQL_كومبيلير_بيتدس": "sqlalchemy_pytds.dialect.MSSQLCompiler_pytds",
    "سقلالتشيمي_بيتدس_دياليكت_MSSQL_يدينتيفير_بريبارير_بيتدس": "sqlalchemy_pytds.dialect.MSSQLIdentifierPreparer_pytds",
    "سقلالتشيمي_بيتدس_دياليكت_MS_دياليكت_بيتدس": "sqlalchemy_pytds.dialect.MSDialect_pytds",
    "سقلالتشيمي_بيتدس_دياليكت_MS_دياليكت_بيتدس_دو_يكسيكوت": "sqlalchemy_pytds.dialect.MSDialect_pytds.do_execute",
    "سقلالتشيمي_بيتدس_دياليكت_MS_دياليكت_بيتدس_ضبط_يسولاتيون_ليفيل": "sqlalchemy_pytds.dialect.MSDialect_pytds.set_isolation_level",
    "سقلالتشيمي_بيتدس_دياليكت_MS_يكسيكوتيون_كونتيكست_بيتدس": "sqlalchemy_pytds.dialect.MSExecutionContext_pytds",
    "سقلالتشيمي_بيتدس_دياليكت_MS_يكسيكوتيون_كونتيكست_بيتدس_إنشاء_كورسور": "sqlalchemy_pytds.dialect.MSExecutionContext_pytds.create_cursor",
    "سقلالتشيمي_بيتدس_دياليكت_MS_يكسيكوتيون_كونتيكست_بيتدس_بر_يكسيك": "sqlalchemy_pytds.dialect.MSExecutionContext_pytds.pre_exec",
    "سقلالتشيمي_بيتدس_دياليكت_MS_يكسيكوتيون_كونتيكست_بيتدس_بوست_يكسيك": "sqlalchemy_pytds.dialect.MSExecutionContext_pytds.post_exec",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور": "sqlalchemy_pytds.dialect.SSCursor",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_أغلق": "sqlalchemy_pytds.dialect.SSCursor.close",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_جوتو": "sqlalchemy_pytds.dialect.SSCursor.goto",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_فيتشون": "sqlalchemy_pytds.dialect.SSCursor.fetchone",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_موفيبريف": "sqlalchemy_pytds.dialect.SSCursor.moveprev",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_موفيفيرست": "sqlalchemy_pytds.dialect.SSCursor.movefirst",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_موفيلاست": "sqlalchemy_pytds.dialect.SSCursor.movelast",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_موفينيكست": "sqlalchemy_pytds.dialect.SSCursor.movenext",
    "سقلالتشيمي_بيتدس_دياليكت_SS_كورسور_يكسيكوت": "sqlalchemy_pytds.dialect.SSCursor.execute",
    "سقلالتشيمي_بيتدس_ريكويريمينتس_ريكويريمينتس": "sqlalchemy_pytds.requirements.Requirements",
    "سقلالتشيمي_بيتدس_كونيكتور_بروسيس_تابنام": "sqlalchemy_pytds.connector.process_tabname",
    "سقلالتشيمي_بيتدس_كونيكتور_بروسيس_كولينفو": "sqlalchemy_pytds.connector.process_colinfo",
    "سقلالتشيمي_بيتدس_كونيكتور_بي_TDS_كونيكتور": "sqlalchemy_pytds.connector.PyTDSConnector",
    "سقلالتشيمي_بيتدس_كونيكتور_بي_TDS_كونيكتور_إنشاء_كونيكت_ارجس": "sqlalchemy_pytds.connector.PyTDSConnector.create_connect_args",
    "سقلالتشيمي_بيتدس_كونيكتور_بي_TDS_كونيكتور_هل_ديسكونيكت": "sqlalchemy_pytds.connector.PyTDSConnector.is_disconnect",
    "سقلالتشيمي_بيتدس_كونيكتور_بي_TDS_كونيكتور_يمبورت_دبابي": "sqlalchemy_pytds.connector.PyTDSConnector.import_dbapi",
    "سقلالتشيمي_بيتدس_كونيكتور_يكسيكوت": "sqlalchemy_pytds.connector.execute",
}

SQLALCHEMY_PYTDS_CONSTS = {
}

IMPORT_MODULES = ['sqlalchemy_pytds', 'sqlalchemy_pytds.connector', 'sqlalchemy_pytds.dialect', 'sqlalchemy_pytds.requirements']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_pytds)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_PYTDS_HELP = [
    "# sqlalchemy_pytds - مكتبة sqlalchemy_pytds للغة APL",
]

_SQLALCHEMY_PYTDS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_pytds_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_PYTDS_CONSTS:
        return SQLALCHEMY_PYTDS_CONSTS[word]
    if word in SQLALCHEMY_PYTDS_FUNCS:
        return SQLALCHEMY_PYTDS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_PYTDS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_PYTDS_TOKEN.sub(_sqlalchemy_pytds_replace, text)
