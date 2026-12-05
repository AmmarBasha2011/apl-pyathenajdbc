# مكتبة pyathenajdbc للغة APL

مكتبة pyathenajdbc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyathenajdbc`.

## التثبيت

```
عمار مكتبة تحميل pyathenajdbc
```

أو من داخل مشروعك:

```apl
استورد pyathenajdbc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyathenajdbc`، فلازم تكون متسطبة:

```
pip install pyathenajdbc
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 91، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بياثيناجدبك_DBAPI_نوع_وبجيكت` | `pyathenajdbc.DBAPITypeObject` | دالة |
| `بياثيناجدبك_خطأ_بروجرامينج_خطأ` | `pyathenajdbc.error.ProgrammingError` | دالة |
| `بياثيناجدبك_خطأ_بيانات_خطأ` | `pyathenajdbc.error.DataError` | دالة |
| `بياثيناجدبك_خطأ_خطأ` | `pyathenajdbc.error.Error` | دالة |
| `بياثيناجدبك_خطأ_داتاباس_خطأ` | `pyathenajdbc.error.DatabaseError` | دالة |
| `بياثيناجدبك_خطأ_نوت_سوبورتيد_خطأ` | `pyathenajdbc.error.NotSupportedError` | دالة |
| `بياثيناجدبك_خطأ_وارنينج` | `pyathenajdbc.error.Warning` | دالة |
| `بياثيناجدبك_خطأ_وبيراتيونال_خطأ` | `pyathenajdbc.error.OperationalError` | دالة |
| `بياثيناجدبك_خطأ_ينتيجريتي_خطأ` | `pyathenajdbc.error.IntegrityError` | دالة |
| `بياثيناجدبك_خطأ_ينتيرفاك_خطأ` | `pyathenajdbc.error.InterfaceError` | دالة |
| `بياثيناجدبك_خطأ_ينتيرنال_خطأ` | `pyathenajdbc.error.InternalError` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_كومبيلير` | `pyathenajdbc.sqlalchemy_athena.AthenaDDLCompiler` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_كومبيلير_بوست_إنشاء_تابل` | `pyathenajdbc.sqlalchemy_athena.AthenaDDLCompiler.post_create_table` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_كومبيلير_فيسيت_إنشاء_تابل` | `pyathenajdbc.sqlalchemy_athena.AthenaDDLCompiler.visit_create_table` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DDL_يدينتيفير_بريبارير` | `pyathenajdbc.sqlalchemy_athena.AthenaDDLIdentifierPreparer` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_DML_يدينتيفير_بريبارير` | `pyathenajdbc.sqlalchemy_athena.AthenaDMLIdentifierPreparer` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_إنشاء_كونيكت_ارجس` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.create_connect_args` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_بك_كونسترينت` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_pk_constraint` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_تابل_ناميس` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_table_names` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_ستشيما_ناميس` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_schema_names` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_فوريجن_مفاتيح` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_foreign_keys` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_كولومنس` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_columns` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_جلب_ينديكسيس` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.get_indexes` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_دبابي` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.dbapi` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_دو_رولباك` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.do_rollback` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_دياليكت_يملك_تابل` | `pyathenajdbc.sqlalchemy_athena.AthenaDialect.has_table` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_ستاتيمينت_كومبيلير` | `pyathenajdbc.sqlalchemy_athena.AthenaStatementCompiler` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_ستاتيمينت_كومبيلير_فيسيت_حرف_طول_فونك` | `pyathenajdbc.sqlalchemy_athena.AthenaStatementCompiler.visit_char_length_func` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_BLOB` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BLOB` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_CHAR` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_CHAR` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_CLOB` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_CLOB` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_DATE` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_DATE` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_FLOAT` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_FLOAT` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_NCHAR` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NCHAR` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_NCLOB` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NCLOB` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_REAL` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_REAL` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_TEXT` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_TEXT` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_TIME` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_TIME` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_بولين` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BOOLEAN` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_بيجينت` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BIGINT` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_بيناري` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_BINARY` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_تاريخ_ووقت` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_DATETIME` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_تيميستامب` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_TIMESTAMP` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_ديسيمال` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_DECIMAL` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_سمالينت` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_SMALLINT` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_فاربيناري` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_VARBINARY` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_فارتشار` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_VARCHAR` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_نفارتشار` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NVARCHAR` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_نوميريك` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_NUMERIC` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_اثينا_نوع_كومبيلير_فيسيت_ينتيجير` | `pyathenajdbc.sqlalchemy_athena.AthenaTypeCompiler.visit_INTEGER` | دالة |
| `بياثيناجدبك_سقلالتشيمي_اثينا_ونيفيرسال_ضبط` | `pyathenajdbc.sqlalchemy_athena.UniversalSet` | دالة |
| `بياثيناجدبك_فورماتير_افتراضي_باراميتير_فورماتير` | `pyathenajdbc.formatter.DefaultParameterFormatter` | دالة |
| `بياثيناجدبك_فورماتير_افتراضي_باراميتير_فورماتير_فورمات` | `pyathenajdbc.formatter.DefaultParameterFormatter.format` | دالة |
| `بياثيناجدبك_فورماتير_فورماتير` | `pyathenajdbc.formatter.Formatter` | دالة |
| `بياثيناجدبك_فورماتير_فورماتير_احذف` | `pyathenajdbc.formatter.Formatter.remove` | دالة |
| `بياثيناجدبك_فورماتير_فورماتير_جلب` | `pyathenajdbc.formatter.Formatter.get` | دالة |
| `بياثيناجدبك_فورماتير_فورماتير_حدّث` | `pyathenajdbc.formatter.Formatter.update` | دالة |
| `بياثيناجدبك_فورماتير_فورماتير_ضبط` | `pyathenajdbc.formatter.Formatter.set` | دالة |
| `بياثيناجدبك_فورماتير_فورماتير_فورمات` | `pyathenajdbc.formatter.Formatter.format` | دالة |
| `بياثيناجدبك_كورسور_كورسور` | `pyathenajdbc.cursor.Cursor` | دالة |
| `بياثيناجدبك_كورسور_كورسور_أغلق` | `pyathenajdbc.cursor.Cursor.close` | دالة |
| `بياثيناجدبك_كورسور_كورسور_التالي` | `pyathenajdbc.cursor.Cursor.next` | دالة |
| `بياثيناجدبك_كورسور_كورسور_سيتاوتبوتسيز` | `pyathenajdbc.cursor.Cursor.setoutputsize` | دالة |
| `بياثيناجدبك_كورسور_كورسور_سيتينبوتسيزيس` | `pyathenajdbc.cursor.Cursor.setinputsizes` | دالة |
| `بياثيناجدبك_كورسور_كورسور_فيتشال` | `pyathenajdbc.cursor.Cursor.fetchall` | دالة |
| `بياثيناجدبك_كورسور_كورسور_فيتشماني` | `pyathenajdbc.cursor.Cursor.fetchmany` | دالة |
| `بياثيناجدبك_كورسور_كورسور_فيتشون` | `pyathenajdbc.cursor.Cursor.fetchone` | دالة |
| `بياثيناجدبك_كورسور_كورسور_كانسيل` | `pyathenajdbc.cursor.Cursor.cancel` | دالة |
| `بياثيناجدبك_كورسور_كورسور_يكسيكوت` | `pyathenajdbc.cursor.Cursor.execute` | دالة |
| `بياثيناجدبك_كورسور_كورسور_يكسيكوتيماني` | `pyathenajdbc.cursor.Cursor.executemany` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير` | `pyathenajdbc.converter.JDBCTypeConverter` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_احذف` | `pyathenajdbc.converter.JDBCTypeConverter.remove` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_جلب` | `pyathenajdbc.converter.JDBCTypeConverter.get` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_جلب_جدبك_نوع_اسم` | `pyathenajdbc.converter.JDBCTypeConverter.get_jdbc_type_name` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_جلب_جدبك_نوع_كود` | `pyathenajdbc.converter.JDBCTypeConverter.get_jdbc_type_code` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_حدّث` | `pyathenajdbc.converter.JDBCTypeConverter.update` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_ضبط` | `pyathenajdbc.converter.JDBCTypeConverter.set` | دالة |
| `بياثيناجدبك_كونفيرتير_JDBC_نوع_كونفيرتير_كونفيرت` | `pyathenajdbc.converter.JDBCTypeConverter.convert` | دالة |
| `بياثيناجدبك_كونفيرتير_افتراضي_JDBC_نوع_كونفيرتير` | `pyathenajdbc.converter.DefaultJDBCTypeConverter` | دالة |
| `بياثيناجدبك_كونفيرتير_افتراضي_JDBC_نوع_كونفيرتير_كونفيرت` | `pyathenajdbc.converter.DefaultJDBCTypeConverter.convert` | دالة |
| `بياثيناجدبك_كونيكت` | `pyathenajdbc.connect` | دالة |
| `بياثيناجدبك_كونيكتيون_كونيكتيون` | `pyathenajdbc.connection.Connection` | دالة |
| `بياثيناجدبك_كونيكتيون_كونيكتيون_أغلق` | `pyathenajdbc.connection.Connection.close` | دالة |
| `بياثيناجدبك_كونيكتيون_كونيكتيون_رولباك` | `pyathenajdbc.connection.Connection.rollback` | دالة |
| `بياثيناجدبك_كونيكتيون_كونيكتيون_كورسور` | `pyathenajdbc.connection.Connection.cursor` | دالة |
| `بياثيناجدبك_كونيكتيون_كونيكتيون_كوميت` | `pyathenajdbc.connection.Connection.commit` | دالة |
| `بياثيناجدبك_وتيل_اتاتش_ثريد_إلى_جفم` | `pyathenajdbc.util.attach_thread_to_jvm` | دالة |
| `بياثيناجدبك_وتيل_اس_بانداس` | `pyathenajdbc.util.as_pandas` | دالة |
| `بياثيناجدبك_وتيل_سينتشرونيزيد` | `pyathenajdbc.util.synchronized` | دالة |
| `بياثيناجدبك_LOG4J_بروبيرتيس` | `pyathenajdbc.LOG4J_PROPERTIES` | ثابت |
| `بياثيناجدبك_TYPE_تشيكينج` | `pyathenajdbc.TYPE_CHECKING` | ثابت |
| `بياثيناجدبك_اثينا_JAR` | `pyathenajdbc.ATHENA_JAR` | ثابت |
| `بياثيناجدبك_اثينا_دريفير_CLASS_NAME` | `pyathenajdbc.ATHENA_DRIVER_CLASS_NAME` | ثابت |
| `بياثيناجدبك_اثينا_دريفير_دونلود_URL` | `pyathenajdbc.ATHENA_DRIVER_DOWNLOAD_URL` | ثابت |
| `بياثيناجدبك_اثينا_كونيكتيون_نص` | `pyathenajdbc.ATHENA_CONNECTION_STRING` | ثابت |
| `بياثيناجدبك_كورسور_كورسور_افتراضي_FETCH_SIZE` | `pyathenajdbc.cursor.Cursor.DEFAULT_FETCH_SIZE` | ثابت |
| `بياثيناجدبك_كونيكتيون_LOG4J_بروبيرتيس` | `pyathenajdbc.connection.LOG4J_PROPERTIES` | ثابت |
| `بياثيناجدبك_كونيكتيون_اثينا_JAR` | `pyathenajdbc.connection.ATHENA_JAR` | ثابت |
| `بياثيناجدبك_كونيكتيون_اثينا_دريفير_CLASS_NAME` | `pyathenajdbc.connection.ATHENA_DRIVER_CLASS_NAME` | ثابت |
| `بياثيناجدبك_كونيكتيون_اثينا_كونيكتيون_نص` | `pyathenajdbc.connection.ATHENA_CONNECTION_STRING` | ثابت |
| `بياثيناجدبك_وتيل_TYPE_تشيكينج` | `pyathenajdbc.util.TYPE_CHECKING` | ثابت |
