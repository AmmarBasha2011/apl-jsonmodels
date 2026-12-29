Last updated: 2026-12-12

# مكتبة jsonmodels للغة APL

مكتبة jsonmodels للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonmodels`.

## التثبيت

```
عمار مكتبة تحميل jsonmodels
```

أو من داخل مشروعك:

```apl
استورد jsonmodels
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonmodels`، فلازم تكون متسطبة:

```
pip install jsonmodels
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 93، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونموديلس_بارسيرس_إلى_جسون_ستشيما` | `jsonmodels.parsers.to_json_schema` | دالة |
| `جسونموديلس_بارسيرس_إلى_ستروكت` | `jsonmodels.parsers.to_struct` | دالة |
| `جسونموديلس_بارسيرس_بويلد_جسون_ستشيما` | `jsonmodels.parsers.build_json_schema` | دالة |
| `جسونموديلس_بارسيرس_بويلد_جسون_ستشيما_بريميتيف` | `jsonmodels.parsers.build_json_schema_primitive` | دالة |
| `جسونموديلس_بارسيرس_بويلد_جسون_ستشيما_وبجيكت` | `jsonmodels.parsers.build_json_schema_object` | دالة |
| `جسونموديلس_بويلديرس_بريميتيف_بويلدير` | `jsonmodels.builders.PrimitiveBuilder` | دالة |
| `جسونموديلس_بويلديرس_بريميتيف_بويلدير_بويلد` | `jsonmodels.builders.PrimitiveBuilder.build` | دالة |
| `جسونموديلس_بويلديرس_بويلدير` | `jsonmodels.builders.Builder` | دالة |
| `جسونموديلس_بويلديرس_بويلدير_أضف_ديفينيتيون` | `jsonmodels.builders.Builder.add_definition` | دالة |
| `جسونموديلس_بويلديرس_بويلدير_جلب_بويلدير` | `jsonmodels.builders.Builder.get_builder` | دالة |
| `جسونموديلس_بويلديرس_بويلدير_ريجيستير_نوع` | `jsonmodels.builders.Builder.register_type` | دالة |
| `جسونموديلس_بويلديرس_بويلدير_عدد_نوع` | `jsonmodels.builders.Builder.count_type` | دالة |
| `جسونموديلس_بويلديرس_بويلدير_ميب_بويلد` | `jsonmodels.builders.Builder.maybe_build` | دالة |
| `جسونموديلس_بويلديرس_قائمة_بويلدير` | `jsonmodels.builders.ListBuilder` | دالة |
| `جسونموديلس_بويلديرس_قائمة_بويلدير_أضف_نوع_ستشيما` | `jsonmodels.builders.ListBuilder.add_type_schema` | دالة |
| `جسونموديلس_بويلديرس_قائمة_بويلدير_إلى_ستروكت` | `jsonmodels.builders.ListBuilder.to_struct` | دالة |
| `جسونموديلس_بويلديرس_قائمة_بويلدير_بويلد` | `jsonmodels.builders.ListBuilder.build` | دالة |
| `جسونموديلس_بويلديرس_وبجيكت_بويلدير` | `jsonmodels.builders.ObjectBuilder` | دالة |
| `جسونموديلس_بويلديرس_وبجيكت_بويلدير_أضف_فيلد` | `jsonmodels.builders.ObjectBuilder.add_field` | دالة |
| `جسونموديلس_بويلديرس_وبجيكت_بويلدير_بويلد` | `jsonmodels.builders.ObjectBuilder.build` | دالة |
| `جسونموديلس_بويلديرس_وبجيكت_بويلدير_بويلد_ديفينيتيون` | `jsonmodels.builders.ObjectBuilder.build_definition` | دالة |
| `جسونموديلس_بويلديرس_يمبيديد_بويلدير` | `jsonmodels.builders.EmbeddedBuilder` | دالة |
| `جسونموديلس_بويلديرس_يمبيديد_بويلدير_أضف_نوع_ستشيما` | `jsonmodels.builders.EmbeddedBuilder.add_type_schema` | دالة |
| `جسونموديلس_بويلديرس_يمبيديد_بويلدير_بويلد` | `jsonmodels.builders.EmbeddedBuilder.build` | دالة |
| `جسونموديلس_فاليداتورس_أدنى` | `jsonmodels.validators.Min` | دالة |
| `جسونموديلس_فاليداتورس_أدنى_فاليدات` | `jsonmodels.validators.Min.validate` | دالة |
| `جسونموديلس_فاليداتورس_أدنى_موديفي_ستشيما` | `jsonmodels.validators.Min.modify_schema` | دالة |
| `جسونموديلس_فاليداتورس_أقصى` | `jsonmodels.validators.Max` | دالة |
| `جسونموديلس_فاليداتورس_أقصى_فاليدات` | `jsonmodels.validators.Max.validate` | دالة |
| `جسونموديلس_فاليداتورس_أقصى_موديفي_ستشيما` | `jsonmodels.validators.Max.modify_schema` | دالة |
| `جسونموديلس_فاليداتورس_ريجيكس` | `jsonmodels.validators.Regex` | دالة |
| `جسونموديلس_فاليداتورس_ريجيكس_فاليدات` | `jsonmodels.validators.Regex.validate` | دالة |
| `جسونموديلس_فاليداتورس_ريجيكس_موديفي_ستشيما` | `jsonmodels.validators.Regex.modify_schema` | دالة |
| `جسونموديلس_فاليداتورس_طول` | `jsonmodels.validators.Length` | دالة |
| `جسونموديلس_فاليداتورس_طول_فاليدات` | `jsonmodels.validators.Length.validate` | دالة |
| `جسونموديلس_فاليداتورس_طول_موديفي_ستشيما` | `jsonmodels.validators.Length.modify_schema` | دالة |
| `جسونموديلس_فاليداتورس_ينوم` | `jsonmodels.validators.Enum` | دالة |
| `جسونموديلس_فاليداتورس_ينوم_فاليدات` | `jsonmodels.validators.Enum.validate` | دالة |
| `جسونموديلس_فاليداتورس_ينوم_موديفي_ستشيما` | `jsonmodels.validators.Enum.modify_schema` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد` | `jsonmodels.fields.BaseField` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد_إلى_ستروكت` | `jsonmodels.fields.BaseField.to_struct` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد_بارس_قيمة` | `jsonmodels.fields.BaseField.parse_value` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد_جلب_افتراضي_قيمة` | `jsonmodels.fields.BaseField.get_default_value` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد_ستروكتوي_اسم` | `jsonmodels.fields.BaseField.structue_name` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد_فاليدات` | `jsonmodels.fields.BaseField.validate` | دالة |
| `جسونموديلس_فيلدس_أساس_فيلد_فاليدات_فور_وبجيكت` | `jsonmodels.fields.BaseField.validate_for_object` | دالة |
| `جسونموديلس_فيلدس_تاريخ_فيلد` | `jsonmodels.fields.DateField` | دالة |
| `جسونموديلس_فيلدس_تاريخ_فيلد_إلى_ستروكت` | `jsonmodels.fields.DateField.to_struct` | دالة |
| `جسونموديلس_فيلدس_تاريخ_فيلد_بارس_قيمة` | `jsonmodels.fields.DateField.parse_value` | دالة |
| `جسونموديلس_فيلدس_تاريخ_وقت_فيلد` | `jsonmodels.fields.DateTimeField` | دالة |
| `جسونموديلس_فيلدس_تاريخ_وقت_فيلد_إلى_ستروكت` | `jsonmodels.fields.DateTimeField.to_struct` | دالة |
| `جسونموديلس_فيلدس_تاريخ_وقت_فيلد_بارس_قيمة` | `jsonmodels.fields.DateTimeField.parse_value` | دالة |
| `جسونموديلس_فيلدس_صحيح_فيلد` | `jsonmodels.fields.IntField` | دالة |
| `جسونموديلس_فيلدس_صحيح_فيلد_بارس_قيمة` | `jsonmodels.fields.IntField.parse_value` | دالة |
| `جسونموديلس_فيلدس_عشري_فيلد` | `jsonmodels.fields.FloatField` | دالة |
| `جسونموديلس_فيلدس_قائمة_فيلد` | `jsonmodels.fields.ListField` | دالة |
| `جسونموديلس_فيلدس_قائمة_فيلد_إلى_ستروكت` | `jsonmodels.fields.ListField.to_struct` | دالة |
| `جسونموديلس_فيلدس_قائمة_فيلد_بارس_قيمة` | `jsonmodels.fields.ListField.parse_value` | دالة |
| `جسونموديلس_فيلدس_قائمة_فيلد_جلب_افتراضي_قيمة` | `jsonmodels.fields.ListField.get_default_value` | دالة |
| `جسونموديلس_فيلدس_قائمة_فيلد_فاليدات` | `jsonmodels.fields.ListField.validate` | دالة |
| `جسونموديلس_فيلدس_قائمة_فيلد_فاليدات_سينجل_قيمة` | `jsonmodels.fields.ListField.validate_single_value` | دالة |
| `جسونموديلس_فيلدس_قاموس_فيلد` | `jsonmodels.fields.DictField` | دالة |
| `جسونموديلس_فيلدس_منطقي_فيلد` | `jsonmodels.fields.BoolField` | دالة |
| `جسونموديلس_فيلدس_منطقي_فيلد_بارس_قيمة` | `jsonmodels.fields.BoolField.parse_value` | دالة |
| `جسونموديلس_فيلدس_نص_فيلد` | `jsonmodels.fields.StringField` | دالة |
| `جسونموديلس_فيلدس_وقت_فيلد` | `jsonmodels.fields.TimeField` | دالة |
| `جسونموديلس_فيلدس_وقت_فيلد_إلى_ستروكت` | `jsonmodels.fields.TimeField.to_struct` | دالة |
| `جسونموديلس_فيلدس_وقت_فيلد_بارس_قيمة` | `jsonmodels.fields.TimeField.parse_value` | دالة |
| `جسونموديلس_فيلدس_يمبيديد_فيلد` | `jsonmodels.fields.EmbeddedField` | دالة |
| `جسونموديلس_فيلدس_يمبيديد_فيلد_إلى_ستروكت` | `jsonmodels.fields.EmbeddedField.to_struct` | دالة |
| `جسونموديلس_فيلدس_يمبيديد_فيلد_بارس_قيمة` | `jsonmodels.fields.EmbeddedField.parse_value` | دالة |
| `جسونموديلس_فيلدس_يمبيديد_فيلد_فاليدات` | `jsonmodels.fields.EmbeddedField.validate` | دالة |
| `جسونموديلس_كوليكتيونس_موديل_كوليكتيون` | `jsonmodels.collections.ModelCollection` | دالة |
| `جسونموديلس_كوليكتيونس_موديل_كوليكتيون_ألحق` | `jsonmodels.collections.ModelCollection.append` | دالة |
| `جسونموديلس_موديلس_أساس` | `jsonmodels.models.Base` | دالة |
| `جسونموديلس_موديلس_أساس_إلى_جسون_ستشيما` | `jsonmodels.models.Base.to_json_schema` | دالة |
| `جسونموديلس_موديلس_أساس_إلى_ستروكت` | `jsonmodels.models.Base.to_struct` | دالة |
| `جسونموديلس_موديلس_أساس_بوبولات` | `jsonmodels.models.Base.populate` | دالة |
| `جسونموديلس_موديلس_أساس_جلب_فيلد` | `jsonmodels.models.Base.get_field` | دالة |
| `جسونموديلس_موديلس_أساس_ضبط_فيلد` | `jsonmodels.models.Base.set_field` | دالة |
| `جسونموديلس_موديلس_أساس_فاليدات` | `jsonmodels.models.Base.validate` | دالة |
| `جسونموديلس_موديلس_أساس_كرر_وفير_فيلدس` | `jsonmodels.models.Base.iterate_over_fields` | دالة |
| `جسونموديلس_موديلس_أساس_كرر_ويث_اسم` | `jsonmodels.models.Base.iterate_with_name` | دالة |
| `جسونموديلس_موديلس_جسونموديل_ميتا` | `jsonmodels.models.JsonmodelMeta` | دالة |
| `جسونموديلس_موديلس_جسونموديل_ميتا_فاليدات_فيلدس` | `jsonmodels.models.JsonmodelMeta.validate_fields` | دالة |
| `جسونموديلس_وتيليتيس_بيثون_ريجيكس` | `jsonmodels.utilities.PythonRegex` | دالة |
| `جسونموديلس_وتيليتيس_كومبار_ستشيماس` | `jsonmodels.utilities.compare_schemas` | دالة |
| `جسونموديلس_وتيليتيس_كونفيرت_بيثون_ريجيكس_إلى_يكما` | `jsonmodels.utilities.convert_python_regex_to_ecma` | دالة |
| `جسونموديلس_وتيليتيس_كونفيرت_يكما_ريجيكس_إلى_بيثون` | `jsonmodels.utilities.convert_ecma_regex_to_python` | دالة |
| `جسونموديلس_وتيليتيس_هل_يكما_ريجيكس` | `jsonmodels.utilities.is_ecma_regex` | دالة |
| `جسونموديلس_يرورس_فاليداتيون_خطأ` | `jsonmodels.errors.ValidationError` | دالة |
| `جسونموديلس_يرورس_فيلد_نوت_سوبورتيد` | `jsonmodels.errors.FieldNotSupported` | دالة |
| `جسونموديلس_يرورس_فيلد_نوت_فاوند` | `jsonmodels.errors.FieldNotFound` | دالة |
