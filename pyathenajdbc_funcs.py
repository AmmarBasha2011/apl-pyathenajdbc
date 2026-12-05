"""مولّد تلقائياً — مكتبة pyathenajdbc لـ APL.

مكتبة pyathenajdbc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyathenajdbc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYATHENAJDBC_FUNCS = {
    "بياثيناجدبك_DBAPI_نوع_وبجيكت": "pyathenajdbc.DBAPITypeObject",
    "بياثيناجدبك_خطأ_بروجرامينج_خطأ": "pyathenajdbc.error.ProgrammingError",
    "بياثيناجدبك_خطأ_بيانات_خطأ": "pyathenajdbc.error.DataError",
    "بياثيناجدبك_خطأ_خطأ": "pyathenajdbc.error.Error",
    "بياثيناجدبك_خطأ_داتاباس_خطأ": "pyathenajdbc.error.DatabaseError",
    "بياثيناجدبك_خطأ_نوت_سوبورتيد_خطأ": "pyathenajdbc.error.NotSupportedError",
    "بياثيناجدبك_خطأ_وارنينج": "pyathenajdbc.error.Warning",
    "بياثيناجدبك_خطأ_وبيراتيونال_خطأ": "pyathenajdbc.error.OperationalError",
    "بياثيناجدبك_خطأ_ينتيجريتي_خطأ": "pyathenajdbc.error.IntegrityError",
    "بياثيناجدبك_خطأ_ينتيرفاك_خطأ": "pyathenajdbc.error.InterfaceError",
    "بياثيناجدبك_خطأ_ينتيرنال_خطأ": "pyathenajdbc.error.InternalError",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_كومبيلير": "pyathenajdbc.sqlalchemy_athena.AthenaDDLCompiler",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_كومبيلير_بوست_إنشاء_تابل": "pyathenajdbc.sqlalchemy_athena.AthenaDDLCompiler.post_create_table",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_كومبيلير_فيسيت_إنشاء_تابل": "pyathenajdbc.sqlalchemy_athena.AthenaDDLCompiler.visit_create_table",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_يدينتيفير_بريبارير": "pyathenajdbc.sqlalchemy_athena.AthenaDDLIdentifierPreparer",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DML_يدينتيفير_بريبارير": "pyathenajdbc.sqlalchemy_athena.AthenaDMLIdentifierPreparer",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت": "pyathenajdbc.sqlalchemy_athena.AthenaDialect",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_إنشاء_كونيكت_ارجس": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.create_connect_args",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_بك_كونسترينت": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_pk_constraint",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_تابل_ناميس": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_table_names",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_ستشيما_ناميس": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_schema_names",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_فوريجن_مفاتيح": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_foreign_keys",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_كولومنس": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_columns",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_ينديكسيس": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_indexes",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_دبابي": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.dbapi",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_دو_رولباك": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.do_rollback",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_يملك_تابل": "pyathenajdbc.sqlalchemy_athena.AthenaDialect.has_table",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_ستاتيمينت_كومبيلير": "pyathenajdbc.sqlalchemy_athena.AthenaStatementCompiler",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_ستاتيمينت_كومبيلير_فيسيت_حرف_طول_فونك": "pyathenajdbc.sqlalchemy_athena.AthenaStatementCompiler.visit_char_length_func",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_BLOB": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BLOB",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_CHAR": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_CHAR",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_CLOB": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_CLOB",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_DATE": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_DATE",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_FLOAT": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_FLOAT",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_NCHAR": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NCHAR",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_NCLOB": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NCLOB",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_REAL": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_REAL",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_TEXT": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_TEXT",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_TIME": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_TIME",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_بولين": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BOOLEAN",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_بيجينت": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BIGINT",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_بيناري": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BINARY",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_تاريخ_ووقت": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_DATETIME",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_تيميستامب": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_TIMESTAMP",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_ديسيمال": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_DECIMAL",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_سمالينت": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_SMALLINT",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_فاربيناري": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_VARBINARY",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_فارتشار": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_VARCHAR",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_نفارتشار": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NVARCHAR",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_نوميريك": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NUMERIC",
    "بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_ينتيجير": "pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_INTEGER",
    "بياثيناجدبك_سقلالتشيمي_اثينا_ونيفيرسال_ضبط": "pyathenajdbc.sqlalchemy_athena.UniversalSet",
    "بياثيناجدبك_فورماتير_افتراضي_باراميتير_فورماتير": "pyathenajdbc.formatter.DefaultParameterFormatter",
    "بياثيناجدبك_فورماتير_افتراضي_باراميتير_فورماتير_فورمات": "pyathenajdbc.formatter.DefaultParameterFormatter.format",
    "بياثيناجدبك_فورماتير_فورماتير": "pyathenajdbc.formatter.Formatter",
    "بياثيناجدبك_فورماتير_فورماتير_احذف": "pyathenajdbc.formatter.Formatter.remove",
    "بياثيناجدبك_فورماتير_فورماتير_جلب": "pyathenajdbc.formatter.Formatter.get",
    "بياثيناجدبك_فورماتير_فورماتير_حدّث": "pyathenajdbc.formatter.Formatter.update",
    "بياثيناجدبك_فورماتير_فورماتير_ضبط": "pyathenajdbc.formatter.Formatter.set",
    "بياثيناجدبك_فورماتير_فورماتير_فورمات": "pyathenajdbc.formatter.Formatter.format",
    "بياثيناجدبك_كورسور_كورسور": "pyathenajdbc.cursor.Cursor",
    "بياثيناجدبك_كورسور_كورسور_أغلق": "pyathenajdbc.cursor.Cursor.close",
    "بياثيناجدبك_كورسور_كورسور_التالي": "pyathenajdbc.cursor.Cursor.next",
    "بياثيناجدبك_كورسور_كورسور_سيتاوتبوتسيز": "pyathenajdbc.cursor.Cursor.setoutputsize",
    "بياثيناجدبك_كورسور_كورسور_سيتينبوتسيزيس": "pyathenajdbc.cursor.Cursor.setinputsizes",
    "بياثيناجدبك_كورسور_كورسور_فيتشال": "pyathenajdbc.cursor.Cursor.fetchall",
    "بياثيناجدبك_كورسور_كورسور_فيتشماني": "pyathenajdbc.cursor.Cursor.fetchmany",
    "بياثيناجدبك_كورسور_كورسور_فيتشون": "pyathenajdbc.cursor.Cursor.fetchone",
    "بياثيناجدبك_كورسور_كورسور_كانسيل": "pyathenajdbc.cursor.Cursor.cancel",
    "بياثيناجدبك_كورسور_كورسور_يكسيكوت": "pyathenajdbc.cursor.Cursor.execute",
    "بياثيناجدبك_كورسور_كورسور_يكسيكوتيماني": "pyathenajdbc.cursor.Cursor.executemany",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير": "pyathenajdbc.converter.JDBCTypeConverter",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_احذف": "pyathenajdbc.converter.JDBCTypeConverter.remove",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_جلب": "pyathenajdbc.converter.JDBCTypeConverter.get",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_جلب_جدبك_نوع_اسم": "pyathenajdbc.converter.JDBCTypeConverter.get_jdbc_type_name",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_جلب_جدبك_نوع_كود": "pyathenajdbc.converter.JDBCTypeConverter.get_jdbc_type_code",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_حدّث": "pyathenajdbc.converter.JDBCTypeConverter.update",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_ضبط": "pyathenajdbc.converter.JDBCTypeConverter.set",
    "بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_كونفيرت": "pyathenajdbc.converter.JDBCTypeConverter.convert",
    "بياثيناجدبك_كونفيرتير_افتراضي_JDBC_نوع_كونفيرتير": "pyathenajdbc.converter.DefaultJDBCTypeConverter",
    "بياثيناجدبك_كونفيرتير_افتراضي_JDBC_نوع_كونفيرتير_كونفيرت": "pyathenajdbc.converter.DefaultJDBCTypeConverter.convert",
    "بياثيناجدبك_كونيكت": "pyathenajdbc.connect",
    "بياثيناجدبك_كونيكتيون_كونيكتيون": "pyathenajdbc.connection.Connection",
    "بياثيناجدبك_كونيكتيون_كونيكتيون_أغلق": "pyathenajdbc.connection.Connection.close",
    "بياثيناجدبك_كونيكتيون_كونيكتيون_رولباك": "pyathenajdbc.connection.Connection.rollback",
    "بياثيناجدبك_كونيكتيون_كونيكتيون_كورسور": "pyathenajdbc.connection.Connection.cursor",
    "بياثيناجدبك_كونيكتيون_كونيكتيون_كوميت": "pyathenajdbc.connection.Connection.commit",
    "بياثيناجدبك_وتيل_اتاتش_ثريد_إلى_جفم": "pyathenajdbc.util.attach_thread_to_jvm",
    "بياثيناجدبك_وتيل_اس_بانداس": "pyathenajdbc.util.as_pandas",
    "بياثيناجدبك_وتيل_سينتشرونيزيد": "pyathenajdbc.util.synchronized",
}

PYATHENAJDBC_CONSTS = {
    "بياثيناجدبك_LOG4J_بروبيرتيس": "pyathenajdbc.LOG4J_PROPERTIES",
    "بياثيناجدبك_TYPE_تشيكينج": "pyathenajdbc.TYPE_CHECKING",
    "بياثيناجدبك_اثينا_JAR": "pyathenajdbc.ATHENA_JAR",
    "بياثيناجدبك_اثينا_دريفير_CLASS_NAME": "pyathenajdbc.ATHENA_DRIVER_CLASS_NAME",
    "بياثيناجدبك_اثينا_دريفير_دونلود_URL": "pyathenajdbc.ATHENA_DRIVER_DOWNLOAD_URL",
    "بياثيناجدبك_اثينا_كونيكتيون_نص": "pyathenajdbc.ATHENA_CONNECTION_STRING",
    "بياثيناجدبك_كورسور_كورسور_افتراضي_FETCH_SIZE": "pyathenajdbc.cursor.Cursor.DEFAULT_FETCH_SIZE",
    "بياثيناجدبك_كونيكتيون_LOG4J_بروبيرتيس": "pyathenajdbc.connection.LOG4J_PROPERTIES",
    "بياثيناجدبك_كونيكتيون_اثينا_JAR": "pyathenajdbc.connection.ATHENA_JAR",
    "بياثيناجدبك_كونيكتيون_اثينا_دريفير_CLASS_NAME": "pyathenajdbc.connection.ATHENA_DRIVER_CLASS_NAME",
    "بياثيناجدبك_كونيكتيون_اثينا_كونيكتيون_نص": "pyathenajdbc.connection.ATHENA_CONNECTION_STRING",
    "بياثيناجدبك_وتيل_TYPE_تشيكينج": "pyathenajdbc.util.TYPE_CHECKING",
}

IMPORT_MODULES = ['pyathenajdbc', 'pyathenajdbc.connection', 'pyathenajdbc.converter', 'pyathenajdbc.cursor', 'pyathenajdbc.error', 'pyathenajdbc.formatter', 'pyathenajdbc.sqlalchemy_athena', 'pyathenajdbc.util']
IMPORT_CHECK = r"(?<![\w.])(?:pyathenajdbc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYATHENAJDBC_HELP = [
    "# pyathenajdbc - مكتبة pyathenajdbc للغة APL",
]

_PYATHENAJDBC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyathenajdbc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYATHENAJDBC_CONSTS:
        return PYATHENAJDBC_CONSTS[word]
    if word in PYATHENAJDBC_FUNCS:
        return PYATHENAJDBC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYATHENAJDBC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYATHENAJDBC_TOKEN.sub(_pyathenajdbc_replace, text)
