"""مولّد تلقائياً — مكتبة pcpp لـ APL.

مكتبة pcpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pcpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PCPP_FUNCS = {
    "بكب_بارسير_CPP_ينتيجير": "pcpp.parser.CPP_INTEGER",
    "بكب_بارسير_افتراضي_ليكسير": "pcpp.parser.default_lexer",
    "بكب_بارسير_اكتيون": "pcpp.parser.Action",
    "بكب_بارسير_اوتبوت_ديريكتيف": "pcpp.parser.OutputDirective",
    "بكب_بارسير_بريبروسيسور_هوكس": "pcpp.parser.PreprocessorHooks",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_بوتينتيال_تضمين_جوارد": "pcpp.parser.PreprocessorHooks.on_potential_include_guard",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_تضمين_نوت_فاوند": "pcpp.parser.PreprocessorHooks.on_include_not_found",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_خطأ": "pcpp.parser.PreprocessorHooks.on_error",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_ديريكتيف_هاندل": "pcpp.parser.PreprocessorHooks.on_directive_handle",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_ديريكتيف_ونكنون": "pcpp.parser.PreprocessorHooks.on_directive_unknown",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_كومينت": "pcpp.parser.PreprocessorHooks.on_comment",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_ملف_افتح": "pcpp.parser.PreprocessorHooks.on_file_open",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_ونكنون_ماكرو_فونكتيون_ين_يكسبر": "pcpp.parser.PreprocessorHooks.on_unknown_macro_function_in_expr",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_ونكنون_ماكرو_ين_ديفينيد_يكسبر": "pcpp.parser.PreprocessorHooks.on_unknown_macro_in_defined_expr",
    "بكب_بارسير_بريبروسيسور_هوكس_عند_ونكنون_ماكرو_ين_يكسبر": "pcpp.parser.PreprocessorHooks.on_unknown_macro_in_expr",
    "بكب_بارسير_ت_CPP_CHAR": "pcpp.parser.t_CPP_CHAR",
    "بكب_بارسير_ت_CPP_WS": "pcpp.parser.t_CPP_WS",
    "بكب_بارسير_ت_CPP_كومينت1": "pcpp.parser.t_CPP_COMMENT1",
    "بكب_بارسير_ت_CPP_كومينت2": "pcpp.parser.t_CPP_COMMENT2",
    "بكب_بارسير_ت_CPP_لينيكونت": "pcpp.parser.t_CPP_LINECONT",
    "بكب_بارسير_ت_CPP_نص": "pcpp.parser.t_CPP_STRING",
    "بكب_بارسير_ت_خطأ": "pcpp.parser.t_error",
    "بكب_بارسير_تريجراف": "pcpp.parser.trigraph",
    "بكب_بارسير_ماكرو": "pcpp.parser.Macro",
    "بكب_بريبروسيسور_بريبروسيسور": "pcpp.preprocessor.Preprocessor",
    "بكب_بريبروسيسور_بريبروسيسور_أضف_مسار": "pcpp.preprocessor.Preprocessor.add_path",
    "بكب_بريبروسيسور_بريبروسيسور_اكتب": "pcpp.preprocessor.Preprocessor.write",
    "بكب_بريبروسيسور_بريبروسيسور_بارس": "pcpp.preprocessor.Preprocessor.parse",
    "بكب_بريبروسيسور_بريبروسيسور_بارسيجين": "pcpp.preprocessor.Preprocessor.parsegen",
    "بكب_بريبروسيسور_بريبروسيسور_تضمين": "pcpp.preprocessor.Preprocessor.include",
    "بكب_بريبروسيسور_بريبروسيسور_توكين": "pcpp.preprocessor.Preprocessor.token",
    "بكب_بريبروسيسور_بريبروسيسور_توكينستريب": "pcpp.preprocessor.Preprocessor.tokenstrip",
    "بكب_بريبروسيسور_بريبروسيسور_توكينيز": "pcpp.preprocessor.Preprocessor.tokenize",
    "بكب_بريبروسيسور_بريبروسيسور_جمّع_أسطر": "pcpp.preprocessor.Preprocessor.group_lines",
    "بكب_بريبروسيسور_بريبروسيسور_ديفين": "pcpp.preprocessor.Preprocessor.define",
    "بكب_بريبروسيسور_بريبروسيسور_كوليكت_ارجس": "pcpp.preprocessor.Preprocessor.collect_args",
    "بكب_بريبروسيسور_بريبروسيسور_ماكرو_بريسكان": "pcpp.preprocessor.Preprocessor.macro_prescan",
    "بكب_بريبروسيسور_بريبروسيسور_ماكرو_يكسباند_ارجس": "pcpp.preprocessor.Preprocessor.macro_expand_args",
    "بكب_بريبروسيسور_بريبروسيسور_ونديف": "pcpp.preprocessor.Preprocessor.undef",
    "بكب_بريبروسيسور_بريبروسيسور_يفاليكسبر": "pcpp.preprocessor.Preprocessor.evalexpr",
    "بكب_بريبروسيسور_بريبروسيسور_يكسباند_ماكروس": "pcpp.preprocessor.Preprocessor.expand_macros",
    "بكب_بريبروسيسور_ملف_ينكلوسيون_وقت": "pcpp.preprocessor.FileInclusionTime",
    "بكب_بكمد_كمد_بريبروسيسور": "pcpp.pcmd.CmdPreprocessor",
    "بكب_بكمد_كمد_بريبروسيسور_عند_بوتينتيال_تضمين_جوارد": "pcpp.pcmd.CmdPreprocessor.on_potential_include_guard",
    "بكب_بكمد_كمد_بريبروسيسور_عند_تضمين_نوت_فاوند": "pcpp.pcmd.CmdPreprocessor.on_include_not_found",
    "بكب_بكمد_كمد_بريبروسيسور_عند_ديريكتيف_هاندل": "pcpp.pcmd.CmdPreprocessor.on_directive_handle",
    "بكب_بكمد_كمد_بريبروسيسور_عند_ديريكتيف_ونكنون": "pcpp.pcmd.CmdPreprocessor.on_directive_unknown",
    "بكب_بكمد_كمد_بريبروسيسور_عند_كومينت": "pcpp.pcmd.CmdPreprocessor.on_comment",
    "بكب_بكمد_كمد_بريبروسيسور_عند_ونكنون_ماكرو_فونكتيون_ين_يكسبر": "pcpp.pcmd.CmdPreprocessor.on_unknown_macro_function_in_expr",
    "بكب_بكمد_كمد_بريبروسيسور_عند_ونكنون_ماكرو_ين_ديفينيد_يكسبر": "pcpp.pcmd.CmdPreprocessor.on_unknown_macro_in_defined_expr",
    "بكب_بكمد_كمد_بريبروسيسور_عند_ونكنون_ماكرو_ين_يكسبر": "pcpp.pcmd.CmdPreprocessor.on_unknown_macro_in_expr",
    "بكب_بكمد_ملف_اكتيون": "pcpp.pcmd.FileAction",
    "بكب_بكمد_مين": "pcpp.pcmd.main",
    "بكب_يفالواتور_ب_خطأ": "pcpp.evaluator.p_error",
    "بكب_يفالواتور_ب_يكسبريسيون_بينوب": "pcpp.evaluator.p_expression_binop",
    "بكب_يفالواتور_ب_يكسبريسيون_تشاراكتير": "pcpp.evaluator.p_expression_character",
    "بكب_يفالواتور_ب_يكسبريسيون_جمّع": "pcpp.evaluator.p_expression_group",
    "بكب_يفالواتور_ب_يكسبريسيون_رقم": "pcpp.evaluator.p_expression_number",
    "بكب_يفالواتور_ب_يكسبريسيون_فونكتيون_استدعاء": "pcpp.evaluator.p_expression_function_call",
    "بكب_يفالواتور_ب_يكسبريسيون_كونديتيونال": "pcpp.evaluator.p_expression_conditional",
    "بكب_يفالواتور_ب_يكسبريسيون_نص": "pcpp.evaluator.p_expression_string",
    "بكب_يفالواتور_ب_يكسبريسيون_وبلوس": "pcpp.evaluator.p_expression_uplus",
    "بكب_يفالواتور_ب_يكسبريسيون_ومينوس": "pcpp.evaluator.p_expression_uminus",
    "بكب_يفالواتور_ب_يكسبريسيون_ونوب": "pcpp.evaluator.p_expression_unop",
    "بكب_يفالواتور_ب_يكسبريسيون_يدينتيفير": "pcpp.evaluator.p_expression_identifier",
    "بكب_يفالواتور_قيمة": "pcpp.evaluator.Value",
    "بكب_يفالواتور_قيمة_قيمة": "pcpp.evaluator.Value.value",
    "بكب_يفالواتور_يفالواتور": "pcpp.evaluator.Evaluator",
}

PCPP_CONSTS = {
    "بكب_يفالواتور_قيمة_INT_MASK": "pcpp.evaluator.Value.INT_MASK",
    "بكب_يفالواتور_قيمة_INT_MAX": "pcpp.evaluator.Value.INT_MAX",
    "بكب_يفالواتور_قيمة_INT_MIN": "pcpp.evaluator.Value.INT_MIN",
    "بكب_يفالواتور_قيمة_UINT_MAX": "pcpp.evaluator.Value.UINT_MAX",
    "بكب_يفالواتور_قيمة_UINT_MIN": "pcpp.evaluator.Value.UINT_MIN",
    "بكب_يفالواتور_ينتماكسبيتس": "pcpp.evaluator.INTMAXBITS",
}

IMPORT_MODULES = ['pcpp', 'pcpp.evaluator', 'pcpp.parser', 'pcpp.pcmd', 'pcpp.preprocessor']
IMPORT_CHECK = r"(?<![\w.])(?:pcpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PCPP_HELP = [
    "# pcpp - مكتبة pcpp للغة APL",
]

_PCPP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pcpp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PCPP_CONSTS:
        return PCPP_CONSTS[word]
    if word in PCPP_FUNCS:
        return PCPP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PCPP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PCPP_TOKEN.sub(_pcpp_replace, text)
