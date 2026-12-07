# مكتبة tflite_runtime_nightly للغة APL

مكتبة tflite_runtime للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tflite_runtime`.

## التثبيت

```
عمار مكتبة تحميل tflite_runtime_nightly
```

أو من داخل مشروعك:

```apl
استورد tflite_runtime
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tflite_runtime`، فلازم تكون متسطبة:

```
pip install tflite-runtime-nightly
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_كونفيرتير_ميتريكس` | `tflite_runtime.metrics_portable.TFLiteConverterMetrics` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_كونفيرتير_ميتريكس_ضبط_يكسبورت_ريكويريد` | `tflite_runtime.metrics_portable.TFLiteConverterMetrics.set_export_required` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_كونفيرتير_ميتريكس_يكسبورت_ميتريكس` | `tflite_runtime.metrics_portable.TFLiteConverterMetrics.export_metrics` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس` | `tflite_runtime.metrics_portable.TFLiteMetrics` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ضبط_كونفيرتير_بارام` | `tflite_runtime.metrics_portable.TFLiteMetrics.set_converter_param` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ضبط_كونفيرتير_خطأ` | `tflite_runtime.metrics_portable.TFLiteMetrics.set_converter_error` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ضبط_كونفيرتير_لاتينسي` | `tflite_runtime.metrics_portable.TFLiteMetrics.set_converter_latency` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_ديبوجير_كريتيون` | `tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_debugger_creation` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_كونفيرتير_سوكسيس` | `tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_converter_success` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_كونفيرتير_محاولة` | `tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_converter_attempt` | دالة |
| `تفليت_رونتيم_ميتريكس_بورتابل_TF_ليت_ميتريكس_ينكريس_كاونتير_ينتيربريتير_كريتيون` | `tflite_runtime.metrics_portable.TFLiteMetrics.increase_counter_interpreter_creation` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ضبط_كونفيرتير_بارام` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.set_converter_param` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ضبط_كونفيرتير_خطأ` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.set_converter_error` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ضبط_كونفيرتير_لاتينسي` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.set_converter_latency` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_ديبوجير_كريتيون` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_debugger_creation` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_كونفيرتير_سوكسيس` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_converter_success` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_كونفيرتير_محاولة` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_converter_attempt` | دالة |
| `تفليت_رونتيم_ميتريكس_ينتيرفاك_TF_ليت_ميتريكس_ينتيرفاك_ينكريس_كاونتير_ينتيربريتير_كريتيون` | `tflite_runtime.metrics_interface.TFLiteMetricsInterface.increase_counter_interpreter_creation` | دالة |
| `تفليت_رونتيم_ينتيربريتير_حمّل_ديليجات` | `tflite_runtime.interpreter.load_delegate` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ديليجات` | `tflite_runtime.interpreter.Delegate` | دالة |
| `تفليت_رونتيم_ينتيربريتير_سيجناتور_رونير` | `tflite_runtime.interpreter.SignatureRunner` | دالة |
| `تفليت_رونتيم_ينتيربريتير_سيجناتور_رونير_جلب_اوتبوت_ديتيلس` | `tflite_runtime.interpreter.SignatureRunner.get_output_details` | دالة |
| `تفليت_رونتيم_ينتيربريتير_سيجناتور_رونير_جلب_ينبوت_ديتيلس` | `tflite_runtime.interpreter.SignatureRunner.get_input_details` | دالة |
| `تفليت_رونتيم_ينتيربريتير_وب_ريسولفير_نوع` | `tflite_runtime.interpreter.OpResolverType` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير` | `tflite_runtime.interpreter.Interpreter` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_الوكات_تينسورس` | `tflite_runtime.interpreter.Interpreter.allocate_tensors` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_تينسور` | `tflite_runtime.interpreter.Interpreter.tensor` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_اوتبوت_ديتيلس` | `tflite_runtime.interpreter.Interpreter.get_output_details` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_تينسور` | `tflite_runtime.interpreter.Interpreter.get_tensor` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_تينسور_ديتيلس` | `tflite_runtime.interpreter.Interpreter.get_tensor_details` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_سيجناتور_رونير` | `tflite_runtime.interpreter.Interpreter.get_signature_runner` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_سيجناتور_قائمة` | `tflite_runtime.interpreter.Interpreter.get_signature_list` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_جلب_ينبوت_ديتيلس` | `tflite_runtime.interpreter.Interpreter.get_input_details` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ريسيت_كل_فاريابليس` | `tflite_runtime.interpreter.Interpreter.reset_all_variables` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ريسيز_تينسور_ينبوت` | `tflite_runtime.interpreter.Interpreter.resize_tensor_input` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ضبط_تينسور` | `tflite_runtime.interpreter.Interpreter.set_tensor` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_نوم_سوبجرافس` | `tflite_runtime.interpreter.Interpreter.num_subgraphs` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ويث_كوستوم_وبس` | `tflite_runtime.interpreter.InterpreterWithCustomOps` | دالة |
| `تفليت_رونتيم_ينتيربريتير_ينتيربريتير_ينفوك` | `tflite_runtime.interpreter.Interpreter.invoke` | دالة |
