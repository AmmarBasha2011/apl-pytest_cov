"""مولّد تلقائياً — مكتبة pytest_cov لـ APL.

مكتبة pytest_cov للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_cov، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_COV_FUNCS = {
    "بيتيست_كوف_بلوجين_بيتيست_ادوبتيون": "pytest_cov.plugin.pytest_addoption",
    "بيتيست_كوف_بلوجين_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_cov.plugin.pytest_load_initial_conftests",
    "بيتيست_كوف_بلوجين_بيتيست_كونفيجور": "pytest_cov.plugin.pytest_configure",
    "بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين": "pytest_cov.plugin.TestContextPlugin",
    "بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_cov.plugin.TestContextPlugin.pytest_runtest_call",
    "بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_بيتيست_رونتيست_تيردون": "pytest_cov.plugin.TestContextPlugin.pytest_runtest_teardown",
    "بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_بيتيست_رونتيست_سيتوب": "pytest_cov.plugin.TestContextPlugin.pytest_runtest_setup",
    "بيتيست_كوف_بلوجين_تيست_كونتيكست_بلوجين_سويتش_كونتيكست": "pytest_cov.plugin.TestContextPlugin.switch_context",
    "بيتيست_كوف_بلوجين_ستور_ريبورت": "pytest_cov.plugin.StoreReport",
    "بيتيست_كوف_بلوجين_فاليدات_ريبورت": "pytest_cov.plugin.validate_report",
    "بيتيست_كوف_بلوجين_فاليدات_فيل_وندير": "pytest_cov.plugin.validate_fail_under",
    "بيتيست_كوف_بلوجين_فاليدات_كونتيكست": "pytest_cov.plugin.validate_context",
    "بيتيست_كوف_بلوجين_كوف_بلوجين": "pytest_cov.plugin.CovPlugin",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_اكتب_هيدينج": "pytest_cov.plugin.CovPlugin.write_heading",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بدء": "pytest_cov.plugin.CovPlugin.start",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_cov.plugin.CovPlugin.pytest_terminal_summary",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_تيستنوديدون": "pytest_cov.plugin.CovPlugin.pytest_testnodedown",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_رونتيست_استدعاء": "pytest_cov.plugin.CovPlugin.pytest_runtest_call",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_رونتيستلوب": "pytest_cov.plugin.CovPlugin.pytest_runtestloop",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_سيسيونستارت": "pytest_cov.plugin.CovPlugin.pytest_sessionstart",
    "بيتيست_كوف_بلوجين_كوف_بلوجين_بيتيست_كونفيجور_نود": "pytest_cov.plugin.CovPlugin.pytest_configure_node",
    "بيتيست_كوف_بيتيست_كوف_وارنينج": "pytest_cov.PytestCovWarning",
    "بيتيست_كوف_ديست_كوف_خطأ": "pytest_cov.DistCovError",
    "بيتيست_كوف_سينترال_كوف_كونتيكست_وارنينج": "pytest_cov.CentralCovContextWarning",
    "بيتيست_كوف_كوف_ديسابليد_وارنينج": "pytest_cov.CovDisabledWarning",
    "بيتيست_كوف_كوف_ريبورت_وارنينج": "pytest_cov.CovReportWarning",
    "بيتيست_كوف_كوفيراج_خطأ": "pytest_cov.CoverageError",
    "بيتيست_كوف_ينجين_بروكين_كوف_إعداد_خطأ": "pytest_cov.engine.BrokenCovConfigError",
    "بيتيست_كوف_ينجين_ديست_ماستير": "pytest_cov.engine.DistMaster",
    "بيتيست_كوف_ينجين_ديست_ماستير_بدء": "pytest_cov.engine.DistMaster.start",
    "بيتيست_كوف_ينجين_ديست_ماستير_تيستنوديدون": "pytest_cov.engine.DistMaster.testnodedown",
    "بيتيست_كوف_ينجين_ديست_ماستير_فينيش": "pytest_cov.engine.DistMaster.finish",
    "بيتيست_كوف_ينجين_ديست_ماستير_كونفيجور_نود": "pytest_cov.engine.DistMaster.configure_node",
    "بيتيست_كوف_ينجين_ديست_وركير": "pytest_cov.engine.DistWorker",
    "بيتيست_كوف_ينجين_ديست_وركير_بدء": "pytest_cov.engine.DistWorker.start",
    "بيتيست_كوف_ينجين_ديست_وركير_سوماري": "pytest_cov.engine.DistWorker.summary",
    "بيتيست_كوف_ينجين_ديست_وركير_فينيش": "pytest_cov.engine.DistWorker.finish",
    "بيتيست_كوف_ينجين_سينترال": "pytest_cov.engine.Central",
    "بيتيست_كوف_ينجين_سينترال_بدء": "pytest_cov.engine.Central.start",
    "بيتيست_كوف_ينجين_سينترال_فينيش": "pytest_cov.engine.Central.finish",
    "بيتيست_كوف_ينجين_كوف_كونترولير": "pytest_cov.engine.CovController",
    "بيتيست_كوف_ينجين_كوف_كونترولير_باوس": "pytest_cov.engine.CovController.pause",
    "بيتيست_كوف_ينجين_كوف_كونترولير_بدء": "pytest_cov.engine.CovController.start",
    "بيتيست_كوف_ينجين_كوف_كونترولير_جلب_نود_ديسك": "pytest_cov.engine.CovController.get_node_desc",
    "بيتيست_كوف_ينجين_كوف_كونترولير_جلب_ويدث": "pytest_cov.engine.CovController.get_width",
    "بيتيست_كوف_ينجين_كوف_كونترولير_ريسوم": "pytest_cov.engine.CovController.resume",
    "بيتيست_كوف_ينجين_كوف_كونترولير_سوماري": "pytest_cov.engine.CovController.summary",
    "بيتيست_كوف_ينجين_كوف_كونترولير_سيب": "pytest_cov.engine.CovController.sep",
    "بيتيست_كوف_ينجين_كوف_كونترولير_فينيش": "pytest_cov.engine.CovController.finish",
    "بيتيست_كوف_ينجين_كوف_كونترولير_ينسور_توبدير": "pytest_cov.engine.CovController.ensure_topdir",
}

PYTEST_COV_CONSTS = {
    "بيتيست_كوف_بلوجين_TYPE_تشيكينج": "pytest_cov.plugin.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_cov', 'pytest_cov.engine', 'pytest_cov.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_cov)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_COV_HELP = [
    "# pytest_cov - مكتبة pytest_cov للغة APL",
]

_PYTEST_COV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_cov_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_COV_CONSTS:
        return PYTEST_COV_CONSTS[word]
    if word in PYTEST_COV_FUNCS:
        return PYTEST_COV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_COV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_COV_TOKEN.sub(_pytest_cov_replace, text)
