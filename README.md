# مكتبة pcpp للغة APL

مكتبة pcpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pcpp`.

## التثبيت

```
عمار مكتبة تحميل pcpp
```

أو من داخل مشروعك:

```apl
استورد pcpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pcpp`، فلازم تكون متسطبة:

```
pip install pcpp
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 68، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بكب_بارسير_CPP_ينتيجير` | `pcpp.parser.CPP_INTEGER` | دالة |
| `بكب_بارسير_افتراضي_ليكسير` | `pcpp.parser.default_lexer` | دالة |
| `بكب_بارسير_اكتيون` | `pcpp.parser.Action` | دالة |
| `بكب_بارسير_اوتبوت_ديريكتيف` | `pcpp.parser.OutputDirective` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس` | `pcpp.parser.PreprocessorHooks` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_بوتينتيال_تضمين_جوارد` | `pcpp.parser.PreprocessorHooks.on_potential_include_guard` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_تضمين_نوت_فاوند` | `pcpp.parser.PreprocessorHooks.on_include_not_found` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_خطأ` | `pcpp.parser.PreprocessorHooks.on_error` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_ديريكتيف_هاندل` | `pcpp.parser.PreprocessorHooks.on_directive_handle` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_ديريكتيف_ونكنون` | `pcpp.parser.PreprocessorHooks.on_directive_unknown` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_كومينت` | `pcpp.parser.PreprocessorHooks.on_comment` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_ملف_افتح` | `pcpp.parser.PreprocessorHooks.on_file_open` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_ونكنون_ماكرو_فونكتيون_ين_يكسبر` | `pcpp.parser.PreprocessorHooks.on_unknown_macro_function_in_expr` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_ونكنون_ماكرو_ين_ديفينيد_يكسبر` | `pcpp.parser.PreprocessorHooks.on_unknown_macro_in_defined_expr` | دالة |
| `بكب_بارسير_بريبروسيسور_هوكس_عند_ونكنون_ماكرو_ين_يكسبر` | `pcpp.parser.PreprocessorHooks.on_unknown_macro_in_expr` | دالة |
| `بكب_بارسير_ت_CPP_CHAR` | `pcpp.parser.t_CPP_CHAR` | دالة |
| `بكب_بارسير_ت_CPP_WS` | `pcpp.parser.t_CPP_WS` | دالة |
| `بكب_بارسير_ت_CPP_كومينت1` | `pcpp.parser.t_CPP_COMMENT1` | دالة |
| `بكب_بارسير_ت_CPP_كومينت2` | `pcpp.parser.t_CPP_COMMENT2` | دالة |
| `بكب_بارسير_ت_CPP_لينيكونت` | `pcpp.parser.t_CPP_LINECONT` | دالة |
| `بكب_بارسير_ت_CPP_نص` | `pcpp.parser.t_CPP_STRING` | دالة |
| `بكب_بارسير_ت_خطأ` | `pcpp.parser.t_error` | دالة |
| `بكب_بارسير_تريجراف` | `pcpp.parser.trigraph` | دالة |
| `بكب_بارسير_ماكرو` | `pcpp.parser.Macro` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور` | `pcpp.preprocessor.Preprocessor` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_أضف_مسار` | `pcpp.preprocessor.Preprocessor.add_path` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_اكتب` | `pcpp.preprocessor.Preprocessor.write` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_بارس` | `pcpp.preprocessor.Preprocessor.parse` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_بارسيجين` | `pcpp.preprocessor.Preprocessor.parsegen` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_تضمين` | `pcpp.preprocessor.Preprocessor.include` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_توكين` | `pcpp.preprocessor.Preprocessor.token` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_توكينستريب` | `pcpp.preprocessor.Preprocessor.tokenstrip` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_توكينيز` | `pcpp.preprocessor.Preprocessor.tokenize` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_جمّع_أسطر` | `pcpp.preprocessor.Preprocessor.group_lines` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_ديفين` | `pcpp.preprocessor.Preprocessor.define` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_كوليكت_ارجس` | `pcpp.preprocessor.Preprocessor.collect_args` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_ماكرو_بريسكان` | `pcpp.preprocessor.Preprocessor.macro_prescan` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_ماكرو_يكسباند_ارجس` | `pcpp.preprocessor.Preprocessor.macro_expand_args` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_ونديف` | `pcpp.preprocessor.Preprocessor.undef` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_يفاليكسبر` | `pcpp.preprocessor.Preprocessor.evalexpr` | دالة |
| `بكب_بريبروسيسور_بريبروسيسور_يكسباند_ماكروس` | `pcpp.preprocessor.Preprocessor.expand_macros` | دالة |
| `بكب_بريبروسيسور_ملف_ينكلوسيون_وقت` | `pcpp.preprocessor.FileInclusionTime` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور` | `pcpp.pcmd.CmdPreprocessor` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_بوتينتيال_تضمين_جوارد` | `pcpp.pcmd.CmdPreprocessor.on_potential_include_guard` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_تضمين_نوت_فاوند` | `pcpp.pcmd.CmdPreprocessor.on_include_not_found` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_ديريكتيف_هاندل` | `pcpp.pcmd.CmdPreprocessor.on_directive_handle` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_ديريكتيف_ونكنون` | `pcpp.pcmd.CmdPreprocessor.on_directive_unknown` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_كومينت` | `pcpp.pcmd.CmdPreprocessor.on_comment` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_ونكنون_ماكرو_فونكتيون_ين_يكسبر` | `pcpp.pcmd.CmdPreprocessor.on_unknown_macro_function_in_expr` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_ونكنون_ماكرو_ين_ديفينيد_يكسبر` | `pcpp.pcmd.CmdPreprocessor.on_unknown_macro_in_defined_expr` | دالة |
| `بكب_بكمد_كمد_بريبروسيسور_عند_ونكنون_ماكرو_ين_يكسبر` | `pcpp.pcmd.CmdPreprocessor.on_unknown_macro_in_expr` | دالة |
| `بكب_بكمد_ملف_اكتيون` | `pcpp.pcmd.FileAction` | دالة |
| `بكب_بكمد_مين` | `pcpp.pcmd.main` | دالة |
| `بكب_يفالواتور_ب_خطأ` | `pcpp.evaluator.p_error` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_بينوب` | `pcpp.evaluator.p_expression_binop` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_تشاراكتير` | `pcpp.evaluator.p_expression_character` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_جمّع` | `pcpp.evaluator.p_expression_group` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_رقم` | `pcpp.evaluator.p_expression_number` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_فونكتيون_استدعاء` | `pcpp.evaluator.p_expression_function_call` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_كونديتيونال` | `pcpp.evaluator.p_expression_conditional` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_نص` | `pcpp.evaluator.p_expression_string` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_وبلوس` | `pcpp.evaluator.p_expression_uplus` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_ومينوس` | `pcpp.evaluator.p_expression_uminus` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_ونوب` | `pcpp.evaluator.p_expression_unop` | دالة |
| `بكب_يفالواتور_ب_يكسبريسيون_يدينتيفير` | `pcpp.evaluator.p_expression_identifier` | دالة |
| `بكب_يفالواتور_قيمة` | `pcpp.evaluator.Value` | دالة |
| `بكب_يفالواتور_قيمة_قيمة` | `pcpp.evaluator.Value.value` | دالة |
| `بكب_يفالواتور_يفالواتور` | `pcpp.evaluator.Evaluator` | دالة |
| `بكب_يفالواتور_قيمة_INT_MASK` | `pcpp.evaluator.Value.INT_MASK` | ثابت |
| `بكب_يفالواتور_قيمة_INT_MAX` | `pcpp.evaluator.Value.INT_MAX` | ثابت |
| `بكب_يفالواتور_قيمة_INT_MIN` | `pcpp.evaluator.Value.INT_MIN` | ثابت |
| `بكب_يفالواتور_قيمة_UINT_MAX` | `pcpp.evaluator.Value.UINT_MAX` | ثابت |
| `بكب_يفالواتور_قيمة_UINT_MIN` | `pcpp.evaluator.Value.UINT_MIN` | ثابت |
| `بكب_يفالواتور_ينتماكسبيتس` | `pcpp.evaluator.INTMAXBITS` | ثابت |
