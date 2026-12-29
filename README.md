Last updated: 2026-12-07

# مكتبة pytest_cov للغة APL

مكتبة pytest_cov للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_cov`.

## التثبيت

```
عمار مكتبة تحميل pytest_cov
```

أو من داخل مشروعك:

```apl
استورد pytest_cov
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_cov`، فلازم تكون متسطبة:

```
pip install pytest-cov
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 50، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_كوف_بلوجين_بيتيست_ادوبتيون` | `pytest_cov.plugin.pytest_addoption` | دالة |
| `بيتيست_كوف_بلوجين_بيتيست_حمّل_ينيتيال_كونفتيستس` | `pytest_cov.plugin.pytest_load_initial_conftests` | دالة |
| `بيتيست_كوف_بلوجين_بيتيست_كونفيجور` | `pytest_cov.plugin.pytest_configure` | دالة |
| `بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين` | `pytest_cov.plugin.TestContextPlugin` | دالة |
| `بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_بيتيست_رونتيست_استدعاء` | `pytest_cov.plugin.TestContextPlugin.pytest_runtest_call` | دالة |
| `بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_بيتيست_رونتيست_تيردون` | `pytest_cov.plugin.TestContextPlugin.pytest_runtest_teardown` | دالة |
| `بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_بيتيست_رونتيست_سيتوب` | `pytest_cov.plugin.TestContextPlugin.pytest_runtest_setup` | دالة |
| `بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_سويتش_كونتيكست` | `pytest_cov.plugin.TestContextPlugin.switch_context` | دالة |
| `بيتيست_كوف_بلوجين_ستور_ريبورت` | `pytest_cov.plugin.StoreReport` | دالة |
| `بيتيست_كوف_بلوجين_فاليدات_ريبورت` | `pytest_cov.plugin.validate_report` | دالة |
| `بيتيست_كوف_بلوجين_فاليدات_فيل_وندير` | `pytest_cov.plugin.validate_fail_under` | دالة |
| `بيتيست_كوف_بلوجين_فاليدات_كونتيكست` | `pytest_cov.plugin.validate_context` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين` | `pytest_cov.plugin.CovPlugin` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_اكتب_هيدينج` | `pytest_cov.plugin.CovPlugin.write_heading` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بدء` | `pytest_cov.plugin.CovPlugin.start` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_cov.plugin.CovPlugin.pytest_terminal_summary` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_تيستنوديدون` | `pytest_cov.plugin.CovPlugin.pytest_testnodedown` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_رونتيست_استدعاء` | `pytest_cov.plugin.CovPlugin.pytest_runtest_call` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_رونتيستلوب` | `pytest_cov.plugin.CovPlugin.pytest_runtestloop` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_سيسيونستارت` | `pytest_cov.plugin.CovPlugin.pytest_sessionstart` | دالة |
| `بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_كونفيجور_نود` | `pytest_cov.plugin.CovPlugin.pytest_configure_node` | دالة |
| `بيتيست_كوف_بيتيست_كوف_وارنينج` | `pytest_cov.PytestCovWarning` | دالة |
| `بيتيست_كوف_ديست_كوف_خطأ` | `pytest_cov.DistCovError` | دالة |
| `بيتيست_كوف_سينترال_كوف_كونتيكست_وارنينج` | `pytest_cov.CentralCovContextWarning` | دالة |
| `بيتيست_كوف_كوف_ديسابليد_وارنينج` | `pytest_cov.CovDisabledWarning` | دالة |
| `بيتيست_كوف_كوف_ريبورت_وارنينج` | `pytest_cov.CovReportWarning` | دالة |
| `بيتيست_كوف_كوفيراج_خطأ` | `pytest_cov.CoverageError` | دالة |
| `بيتيست_كوف_ينجين_بروكين_كوف_إعداد_خطأ` | `pytest_cov.engine.BrokenCovConfigError` | دالة |
| `بيتيست_كوف_ينجين_ديست_ماستير` | `pytest_cov.engine.DistMaster` | دالة |
| `بيتيست_كوف_ينجين_ديست_ماستير_بدء` | `pytest_cov.engine.DistMaster.start` | دالة |
| `بيتيست_كوف_ينجين_ديست_ماستير_تيستنوديدون` | `pytest_cov.engine.DistMaster.testnodedown` | دالة |
| `بيتيست_كوف_ينجين_ديست_ماستير_فينيش` | `pytest_cov.engine.DistMaster.finish` | دالة |
| `بيتيست_كوف_ينجين_ديست_ماستير_كونفيجور_نود` | `pytest_cov.engine.DistMaster.configure_node` | دالة |
| `بيتيست_كوف_ينجين_ديست_وركير` | `pytest_cov.engine.DistWorker` | دالة |
| `بيتيست_كوف_ينجين_ديست_وركير_بدء` | `pytest_cov.engine.DistWorker.start` | دالة |
| `بيتيست_كوف_ينجين_ديست_وركير_سوماري` | `pytest_cov.engine.DistWorker.summary` | دالة |
| `بيتيست_كوف_ينجين_ديست_وركير_فينيش` | `pytest_cov.engine.DistWorker.finish` | دالة |
| `بيتيست_كوف_ينجين_سينترال` | `pytest_cov.engine.Central` | دالة |
| `بيتيست_كوف_ينجين_سينترال_بدء` | `pytest_cov.engine.Central.start` | دالة |
| `بيتيست_كوف_ينجين_سينترال_فينيش` | `pytest_cov.engine.Central.finish` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير` | `pytest_cov.engine.CovController` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_باوس` | `pytest_cov.engine.CovController.pause` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_بدء` | `pytest_cov.engine.CovController.start` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_جلب_نود_ديسك` | `pytest_cov.engine.CovController.get_node_desc` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_جلب_ويدث` | `pytest_cov.engine.CovController.get_width` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_ريسوم` | `pytest_cov.engine.CovController.resume` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_سوماري` | `pytest_cov.engine.CovController.summary` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_سيب` | `pytest_cov.engine.CovController.sep` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_فينيش` | `pytest_cov.engine.CovController.finish` | دالة |
| `بيتيست_كوف_ينجين_كوف_كونترولير_ينسور_توبدير` | `pytest_cov.engine.CovController.ensure_topdir` | دالة |
| `بيتيست_كوف_بلوجين_TYPE_تشيكينج` | `pytest_cov.plugin.TYPE_CHECKING` | ثابت |
