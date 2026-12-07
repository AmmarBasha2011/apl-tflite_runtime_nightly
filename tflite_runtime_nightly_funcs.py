"""مولّد تلقائياً — مكتبة tflite_runtime_nightly لـ APL.

مكتبة tflite_runtime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tflite_runtime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TFLITE_RUNTIME_NIGHTLY_FUNCS = {
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_كونفيرتير_ميتريكس": "tflite_runtime.metrics_portable.TFLiteConverterMetrics",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_كونفيرتير_ميتريكس_ضبط_يكسبورت_ريكويريد": "tflite_runtime.metrics_portable.TFLiteConverterMetrics.set_export_required",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_كونفيرتير_ميتريكس_يكسبورت_ميتريكس": "tflite_runtime.metrics_portable.TFLiteConverterMetrics.export_metrics",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس": "tflite_runtime.metrics_portable.TFLiteMetrics",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ضبط_كونفيرتير_بارام": "tflite_runtime.metrics_portable.TFLiteMetrics.set_converter_param",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ضبط_كونفيرتير_خطأ": "tflite_runtime.metrics_portable.TFLiteMetrics.set_converter_error",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ضبط_كونفيرتير_لاتينسي": "tflite_runtime.metrics_portable.TFLiteMetrics.set_converter_latency",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_ديبوجير_كريتيون": "tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_debugger_creation",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_كونفيرتير_سوكسيس": "tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_converter_success",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_كونفيرتير_محاولة": "tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_converter_attempt",
    "تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_ينتيربريتير_كريتيون": "tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_interpreter_creation",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك": "tflite_runtime.metrics_interface.TFLiteMetricsInterface",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ضبط_كونفيرتير_بارام": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.set_converter_param",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ضبط_كونفيرتير_خطأ": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.set_converter_error",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ضبط_كونفيرتير_لاتينسي": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.set_converter_latency",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_ديبوجير_كريتيون": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_debugger_creation",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_كونفيرتير_سوكسيس": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_converter_success",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_كونفيرتير_محاولة": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_converter_attempt",
    "تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_ينتيربريتير_كريتيون": "tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_interpreter_creation",
    "تفليت_رونتيم_ينتيربريتير_حمّل_ديليجات": "tflite_runtime.interpreter.load_delegate",
    "تفليت_رونتيم_ينتيربريتير_ديليجات": "tflite_runtime.interpreter.Delegate",
    "تفليت_رونتيم_ينتيربريتير_سيجناتور_رونير": "tflite_runtime.interpreter.SignatureRunner",
    "تفليت_رونتيم_ينتيربريتير_سيجناتور_رونير_جلب_اوتبوت_ديتيلس": "tflite_runtime.interpreter.SignatureRunner.get_output_details",
    "تفليت_رونتيم_ينتيربريتير_سيجناتور_رونير_جلب_ينبوت_ديتيلس": "tflite_runtime.interpreter.SignatureRunner.get_input_details",
    "تفليت_رونتيم_ينتيربريتير_وب_ريسولفير_نوع": "tflite_runtime.interpreter.OpResolverType",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير": "tflite_runtime.interpreter.Interpreter",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_الوكات_تينسورس": "tflite_runtime.interpreter.Interpreter.allocate_tensors",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_تينسور": "tflite_runtime.interpreter.Interpreter.tensor",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_اوتبوت_ديتيلس": "tflite_runtime.interpreter.Interpreter.get_output_details",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_تينسور": "tflite_runtime.interpreter.Interpreter.get_tensor",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_تينسور_ديتيلس": "tflite_runtime.interpreter.Interpreter.get_tensor_details",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_سيجناتور_رونير": "tflite_runtime.interpreter.Interpreter.get_signature_runner",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_سيجناتور_قائمة": "tflite_runtime.interpreter.Interpreter.get_signature_list",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_ينبوت_ديتيلس": "tflite_runtime.interpreter.Interpreter.get_input_details",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ريسيت_كل_فاريابليس": "tflite_runtime.interpreter.Interpreter.reset_all_variables",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ريسيز_تينسور_ينبوت": "tflite_runtime.interpreter.Interpreter.resize_tensor_input",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ضبط_تينسور": "tflite_runtime.interpreter.Interpreter.set_tensor",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_نوم_سوبجرافس": "tflite_runtime.interpreter.Interpreter.num_subgraphs",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ويث_كوستوم_وبس": "tflite_runtime.interpreter.InterpreterWithCustomOps",
    "تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ينفوك": "tflite_runtime.interpreter.Interpreter.invoke",
}

TFLITE_RUNTIME_NIGHTLY_CONSTS = {
}

IMPORT_MODULES = ['tflite_runtime', 'tflite_runtime.interpreter', 'tflite_runtime.metrics_interface', 'tflite_runtime.metrics_portable']
IMPORT_CHECK = r"(?<![\w.])(?:tflite_runtime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TFLITE_RUNTIME_NIGHTLY_HELP = [
    "# tflite_runtime_nightly - مكتبة tflite_runtime للغة APL",
]

_TFLITE_RUNTIME_NIGHTLY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tflite_runtime_nightly_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TFLITE_RUNTIME_NIGHTLY_CONSTS:
        return TFLITE_RUNTIME_NIGHTLY_CONSTS[word]
    if word in TFLITE_RUNTIME_NIGHTLY_FUNCS:
        return TFLITE_RUNTIME_NIGHTLY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TFLITE_RUNTIME_NIGHTLY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TFLITE_RUNTIME_NIGHTLY_TOKEN.sub(_tflite_runtime_nightly_replace, text)
