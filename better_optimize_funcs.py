"""مولّد تلقائياً — مكتبة better_optimize لـ APL.

مكتبة better_optimize للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية better_optimize، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BETTER_OPTIMIZE_FUNCS = {
    "بيتير_وبتيميز_غلاف_بويلد_بروجريس_بار": "better_optimize.wrapper.build_progress_bar",
    "بيتير_وبتيميز_غلاف_وبتيميزير_يرلي_ستوبينج_غلاف": "better_optimize.wrapper.optimizer_early_stopping_wrapper",
    "بيتير_وبتيميز_غلاف_وبجيكتيف_غلاف": "better_optimize.wrapper.ObjectiveWrapper",
    "بيتير_وبتيميز_غلاف_وبجيكتيف_غلاف_حدّث_بروجريسبار": "better_optimize.wrapper.ObjectiveWrapper.update_progressbar",
    "بيتير_وبتيميز_غلاف_وبجيكتيف_غلاف_رد_نداء": "better_optimize.wrapper.ObjectiveWrapper.callback",
    "بيتير_وبتيميز_غلاف_وبجيكتيف_غلاف_ستيب": "better_optimize.wrapper.ObjectiveWrapper.step",
    "بيتير_وبتيميز_غلاف_وبجيكتيف_غلاف_ينيتياليز_بروجريس_بار": "better_optimize.wrapper.ObjectiveWrapper.initialize_progress_bar",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1": "better_optimize.utilities.LRUCache1",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1_امسح_ذاكرة_مؤقتة": "better_optimize.utilities.LRUCache1.clear_cache",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1_جراد": "better_optimize.utilities.LRUCache1.grad",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1_ريبورت": "better_optimize.utilities.LRUCache1.report",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1_قيمة": "better_optimize.utilities.LRUCache1.value",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1_قيمة_اند_جراد": "better_optimize.utilities.LRUCache1.value_and_grad",
    "بيتير_وبتيميز_وتيليتيس_LRU_ذاكرة_مؤقتة_1_هيس": "better_optimize.utilities.LRUCache1.hess",
    "بيتير_وبتيميز_وتيليتيس_تشيك_ف_هل_فوسيد_روت": "better_optimize.utilities.check_f_is_fused_root",
    "بيتير_وبتيميز_وتيليتيس_تشيك_ف_هل_فوسيد_مينيميز": "better_optimize.utilities.check_f_is_fused_minimize",
    "بيتير_وبتيميز_وتيليتيس_توجليبل_بروجريس": "better_optimize.utilities.ToggleableProgress",
    "بيتير_وبتيميز_وتيليتيس_توجليبل_بروجريس_أضف_تاسك": "better_optimize.utilities.ToggleableProgress.add_task",
    "بيتير_وبتيميز_وتيليتيس_توجليبل_بروجريس_ادفانك": "better_optimize.utilities.ToggleableProgress.advance",
    "بيتير_وبتيميز_وتيليتيس_توجليبل_بروجريس_حدّث": "better_optimize.utilities.ToggleableProgress.update",
    "بيتير_وبتيميز_وتيليتيس_توجليبل_بروجريس_ماك_تاسكس_تابل": "better_optimize.utilities.ToggleableProgress.make_tasks_table",
    "بيتير_وبتيميز_وتيليتيس_جلب_خيار_كوارجس": "better_optimize.utilities.get_option_kwargs",
    "بيتير_وبتيميز_وتيليتيس_ديتيرمين_توليرانك": "better_optimize.utilities.determine_tolerance",
    "بيتير_وبتيميز_وتيليتيس_ديتيرمين_ماكسيتير": "better_optimize.utilities.determine_maxiter",
    "بيتير_وبتيميز_وتيليتيس_فاليدات_بروفيديد_فونكتيونس_روت": "better_optimize.utilities.validate_provided_functions_root",
    "بيتير_وبتيميز_وتيليتيس_فاليدات_بروفيديد_فونكتيونس_مينيميز": "better_optimize.utilities.validate_provided_functions_minimize",
    "بيتير_وبتيميز_وتيليتيس_كوارجس_إلى_جاك_خيارات": "better_optimize.utilities.kwargs_to_jac_options",
    "بيتير_وبتيميز_وتيليتيس_كوارجس_إلى_خيارات": "better_optimize.utilities.kwargs_to_options",
}

BETTER_OPTIMIZE_CONSTS = {
    "بيتير_وبتيميز_غلاف_كونسول_WIDTH": "better_optimize.wrapper.CONSOLE_WIDTH",
    "بيتير_وبتيميز_كونستانتس_كونسول_WIDTH": "better_optimize.constants.CONSOLE_WIDTH",
}

IMPORT_MODULES = ['better_optimize', 'better_optimize.basinhopping', 'better_optimize.constants', 'better_optimize.minimize', 'better_optimize.multi_optimize', 'better_optimize.root', 'better_optimize.utilities', 'better_optimize.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:better_optimize)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BETTER_OPTIMIZE_HELP = [
    "# better_optimize - مكتبة better_optimize للغة APL",
]

_BETTER_OPTIMIZE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _better_optimize_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BETTER_OPTIMIZE_CONSTS:
        return BETTER_OPTIMIZE_CONSTS[word]
    if word in BETTER_OPTIMIZE_FUNCS:
        return BETTER_OPTIMIZE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BETTER_OPTIMIZE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BETTER_OPTIMIZE_TOKEN.sub(_better_optimize_replace, text)
