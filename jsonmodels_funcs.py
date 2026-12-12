"""مولّد تلقائياً — مكتبة jsonmodels لـ APL.

مكتبة jsonmodels للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonmodels، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONMODELS_FUNCS = {
    "جسونموديلس_بارسيرس_إلى_جسون_ستشيما": "jsonmodels.parsers.to_json_schema",
    "جسونموديلس_بارسيرس_إلى_ستروكت": "jsonmodels.parsers.to_struct",
    "جسونموديلس_بارسيرس_بويلد_جسون_ستشيما": "jsonmodels.parsers.build_json_schema",
    "جسونموديلس_بارسيرس_بويلد_جسون_ستشيما_بريميتيف": "jsonmodels.parsers.build_json_schema_primitive",
    "جسونموديلس_بارسيرس_بويلد_جسون_ستشيما_وبجيكت": "jsonmodels.parsers.build_json_schema_object",
    "جسونموديلس_بويلديرس_بريميتيف_بويلدير": "jsonmodels.builders.PrimitiveBuilder",
    "جسونموديلس_بويلديرس_بريميتيف_بويلدير_بويلد": "jsonmodels.builders.PrimitiveBuilder.build",
    "جسونموديلس_بويلديرس_بويلدير": "jsonmodels.builders.Builder",
    "جسونموديلس_بويلديرس_بويلدير_أضف_ديفينيتيون": "jsonmodels.builders.Builder.add_definition",
    "جسونموديلس_بويلديرس_بويلدير_جلب_بويلدير": "jsonmodels.builders.Builder.get_builder",
    "جسونموديلس_بويلديرس_بويلدير_ريجيستير_نوع": "jsonmodels.builders.Builder.register_type",
    "جسونموديلس_بويلديرس_بويلدير_عدد_نوع": "jsonmodels.builders.Builder.count_type",
    "جسونموديلس_بويلديرس_بويلدير_ميب_بويلد": "jsonmodels.builders.Builder.maybe_build",
    "جسونموديلس_بويلديرس_قائمة_بويلدير": "jsonmodels.builders.ListBuilder",
    "جسونموديلس_بويلديرس_قائمة_بويلدير_أضف_نوع_ستشيما": "jsonmodels.builders.ListBuilder.add_type_schema",
    "جسونموديلس_بويلديرس_قائمة_بويلدير_إلى_ستروكت": "jsonmodels.builders.ListBuilder.to_struct",
    "جسونموديلس_بويلديرس_قائمة_بويلدير_بويلد": "jsonmodels.builders.ListBuilder.build",
    "جسونموديلس_بويلديرس_وبجيكت_بويلدير": "jsonmodels.builders.ObjectBuilder",
    "جسونموديلس_بويلديرس_وبجيكت_بويلدير_أضف_فيلد": "jsonmodels.builders.ObjectBuilder.add_field",
    "جسونموديلس_بويلديرس_وبجيكت_بويلدير_بويلد": "jsonmodels.builders.ObjectBuilder.build",
    "جسونموديلس_بويلديرس_وبجيكت_بويلدير_بويلد_ديفينيتيون": "jsonmodels.builders.ObjectBuilder.build_definition",
    "جسونموديلس_بويلديرس_يمبيديد_بويلدير": "jsonmodels.builders.EmbeddedBuilder",
    "جسونموديلس_بويلديرس_يمبيديد_بويلدير_أضف_نوع_ستشيما": "jsonmodels.builders.EmbeddedBuilder.add_type_schema",
    "جسونموديلس_بويلديرس_يمبيديد_بويلدير_بويلد": "jsonmodels.builders.EmbeddedBuilder.build",
    "جسونموديلس_فاليداتورس_أدنى": "jsonmodels.validators.Min",
    "جسونموديلس_فاليداتورس_أدنى_فاليدات": "jsonmodels.validators.Min.validate",
    "جسونموديلس_فاليداتورس_أدنى_موديفي_ستشيما": "jsonmodels.validators.Min.modify_schema",
    "جسونموديلس_فاليداتورس_أقصى": "jsonmodels.validators.Max",
    "جسونموديلس_فاليداتورس_أقصى_فاليدات": "jsonmodels.validators.Max.validate",
    "جسونموديلس_فاليداتورس_أقصى_موديفي_ستشيما": "jsonmodels.validators.Max.modify_schema",
    "جسونموديلس_فاليداتورس_ريجيكس": "jsonmodels.validators.Regex",
    "جسونموديلس_فاليداتورس_ريجيكس_فاليدات": "jsonmodels.validators.Regex.validate",
    "جسونموديلس_فاليداتورس_ريجيكس_موديفي_ستشيما": "jsonmodels.validators.Regex.modify_schema",
    "جسونموديلس_فاليداتورس_طول": "jsonmodels.validators.Length",
    "جسونموديلس_فاليداتورس_طول_فاليدات": "jsonmodels.validators.Length.validate",
    "جسونموديلس_فاليداتورس_طول_موديفي_ستشيما": "jsonmodels.validators.Length.modify_schema",
    "جسونموديلس_فاليداتورس_ينوم": "jsonmodels.validators.Enum",
    "جسونموديلس_فاليداتورس_ينوم_فاليدات": "jsonmodels.validators.Enum.validate",
    "جسونموديلس_فاليداتورس_ينوم_موديفي_ستشيما": "jsonmodels.validators.Enum.modify_schema",
    "جسونموديلس_فيلدس_أساس_فيلد": "jsonmodels.fields.BaseField",
    "جسونموديلس_فيلدس_أساس_فيلد_إلى_ستروكت": "jsonmodels.fields.BaseField.to_struct",
    "جسونموديلس_فيلدس_أساس_فيلد_بارس_قيمة": "jsonmodels.fields.BaseField.parse_value",
    "جسونموديلس_فيلدس_أساس_فيلد_جلب_افتراضي_قيمة": "jsonmodels.fields.BaseField.get_default_value",
    "جسونموديلس_فيلدس_أساس_فيلد_ستروكتوي_اسم": "jsonmodels.fields.BaseField.structue_name",
    "جسونموديلس_فيلدس_أساس_فيلد_فاليدات": "jsonmodels.fields.BaseField.validate",
    "جسونموديلس_فيلدس_أساس_فيلد_فاليدات_فور_وبجيكت": "jsonmodels.fields.BaseField.validate_for_object",
    "جسونموديلس_فيلدس_تاريخ_فيلد": "jsonmodels.fields.DateField",
    "جسونموديلس_فيلدس_تاريخ_فيلد_إلى_ستروكت": "jsonmodels.fields.DateField.to_struct",
    "جسونموديلس_فيلدس_تاريخ_فيلد_بارس_قيمة": "jsonmodels.fields.DateField.parse_value",
    "جسونموديلس_فيلدس_تاريخ_وقت_فيلد": "jsonmodels.fields.DateTimeField",
    "جسونموديلس_فيلدس_تاريخ_وقت_فيلد_إلى_ستروكت": "jsonmodels.fields.DateTimeField.to_struct",
    "جسونموديلس_فيلدس_تاريخ_وقت_فيلد_بارس_قيمة": "jsonmodels.fields.DateTimeField.parse_value",
    "جسونموديلس_فيلدس_صحيح_فيلد": "jsonmodels.fields.IntField",
    "جسونموديلس_فيلدس_صحيح_فيلد_بارس_قيمة": "jsonmodels.fields.IntField.parse_value",
    "جسونموديلس_فيلدس_عشري_فيلد": "jsonmodels.fields.FloatField",
    "جسونموديلس_فيلدس_قائمة_فيلد": "jsonmodels.fields.ListField",
    "جسونموديلس_فيلدس_قائمة_فيلد_إلى_ستروكت": "jsonmodels.fields.ListField.to_struct",
    "جسونموديلس_فيلدس_قائمة_فيلد_بارس_قيمة": "jsonmodels.fields.ListField.parse_value",
    "جسونموديلس_فيلدس_قائمة_فيلد_جلب_افتراضي_قيمة": "jsonmodels.fields.ListField.get_default_value",
    "جسونموديلس_فيلدس_قائمة_فيلد_فاليدات": "jsonmodels.fields.ListField.validate",
    "جسونموديلس_فيلدس_قائمة_فيلد_فاليدات_سينجل_قيمة": "jsonmodels.fields.ListField.validate_single_value",
    "جسونموديلس_فيلدس_قاموس_فيلد": "jsonmodels.fields.DictField",
    "جسونموديلس_فيلدس_منطقي_فيلد": "jsonmodels.fields.BoolField",
    "جسونموديلس_فيلدس_منطقي_فيلد_بارس_قيمة": "jsonmodels.fields.BoolField.parse_value",
    "جسونموديلس_فيلدس_نص_فيلد": "jsonmodels.fields.StringField",
    "جسونموديلس_فيلدس_وقت_فيلد": "jsonmodels.fields.TimeField",
    "جسونموديلس_فيلدس_وقت_فيلد_إلى_ستروكت": "jsonmodels.fields.TimeField.to_struct",
    "جسونموديلس_فيلدس_وقت_فيلد_بارس_قيمة": "jsonmodels.fields.TimeField.parse_value",
    "جسونموديلس_فيلدس_يمبيديد_فيلد": "jsonmodels.fields.EmbeddedField",
    "جسونموديلس_فيلدس_يمبيديد_فيلد_إلى_ستروكت": "jsonmodels.fields.EmbeddedField.to_struct",
    "جسونموديلس_فيلدس_يمبيديد_فيلد_بارس_قيمة": "jsonmodels.fields.EmbeddedField.parse_value",
    "جسونموديلس_فيلدس_يمبيديد_فيلد_فاليدات": "jsonmodels.fields.EmbeddedField.validate",
    "جسونموديلس_كوليكتيونس_موديل_كوليكتيون": "jsonmodels.collections.ModelCollection",
    "جسونموديلس_كوليكتيونس_موديل_كوليكتيون_ألحق": "jsonmodels.collections.ModelCollection.append",
    "جسونموديلس_موديلس_أساس": "jsonmodels.models.Base",
    "جسونموديلس_موديلس_أساس_إلى_جسون_ستشيما": "jsonmodels.models.Base.to_json_schema",
    "جسونموديلس_موديلس_أساس_إلى_ستروكت": "jsonmodels.models.Base.to_struct",
    "جسونموديلس_موديلس_أساس_بوبولات": "jsonmodels.models.Base.populate",
    "جسونموديلس_موديلس_أساس_جلب_فيلد": "jsonmodels.models.Base.get_field",
    "جسونموديلس_موديلس_أساس_ضبط_فيلد": "jsonmodels.models.Base.set_field",
    "جسونموديلس_موديلس_أساس_فاليدات": "jsonmodels.models.Base.validate",
    "جسونموديلس_موديلس_أساس_كرر_وفير_فيلدس": "jsonmodels.models.Base.iterate_over_fields",
    "جسونموديلس_موديلس_أساس_كرر_ويث_اسم": "jsonmodels.models.Base.iterate_with_name",
    "جسونموديلس_موديلس_جسونموديل_ميتا": "jsonmodels.models.JsonmodelMeta",
    "جسونموديلس_موديلس_جسونموديل_ميتا_فاليدات_فيلدس": "jsonmodels.models.JsonmodelMeta.validate_fields",
    "جسونموديلس_وتيليتيس_بيثون_ريجيكس": "jsonmodels.utilities.PythonRegex",
    "جسونموديلس_وتيليتيس_كومبار_ستشيماس": "jsonmodels.utilities.compare_schemas",
    "جسونموديلس_وتيليتيس_كونفيرت_بيثون_ريجيكس_إلى_يكما": "jsonmodels.utilities.convert_python_regex_to_ecma",
    "جسونموديلس_وتيليتيس_كونفيرت_يكما_ريجيكس_إلى_بيثون": "jsonmodels.utilities.convert_ecma_regex_to_python",
    "جسونموديلس_وتيليتيس_هل_يكما_ريجيكس": "jsonmodels.utilities.is_ecma_regex",
    "جسونموديلس_يرورس_فاليداتيون_خطأ": "jsonmodels.errors.ValidationError",
    "جسونموديلس_يرورس_فيلد_نوت_سوبورتيد": "jsonmodels.errors.FieldNotSupported",
    "جسونموديلس_يرورس_فيلد_نوت_فاوند": "jsonmodels.errors.FieldNotFound",
}

JSONMODELS_CONSTS = {
}

IMPORT_MODULES = ['jsonmodels', 'jsonmodels.builders', 'jsonmodels.collections', 'jsonmodels.errors', 'jsonmodels.fields', 'jsonmodels.models', 'jsonmodels.parsers', 'jsonmodels.utilities', 'jsonmodels.validators']
IMPORT_CHECK = r"(?<![\w.])(?:jsonmodels)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONMODELS_HELP = [
    "# jsonmodels - مكتبة jsonmodels للغة APL",
]

_JSONMODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonmodels_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONMODELS_CONSTS:
        return JSONMODELS_CONSTS[word]
    if word in JSONMODELS_FUNCS:
        return JSONMODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONMODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONMODELS_TOKEN.sub(_jsonmodels_replace, text)
