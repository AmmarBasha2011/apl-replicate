"""مولّد تلقائياً — مكتبة replicate لـ APL.

تشغيل النماذج سحابيا.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية replicate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REPLICATE_FUNCS = {
    "نسخ_اكاونت_اكاونت": "replicate.account.Account",
    "نسخ_اكاونت_اكاونتس": "replicate.account.Accounts",
    "نسخ_اكاونت_اكاونتس_اسينك_كورينت": "replicate.account.Accounts.async_current",
    "نسخ_اكاونت_اكاونتس_كورينت": "replicate.account.Accounts.current",
    "نسخ_باجيناتيون_اسينك_باجينات": "replicate.pagination.async_paginate",
    "نسخ_باجيناتيون_باج": "replicate.pagination.Page",
    "نسخ_باجيناتيون_باجينات": "replicate.pagination.paginate",
    "نسخ_بريديكتيون_إنشاء_بريديكتيون_ريكويست_بارامس": "replicate.prediction.CreatePredictionRequestParams",
    "نسخ_بريديكتيون_بريديكتيون": "replicate.prediction.Prediction",
    "نسخ_بريديكتيون_بريديكتيون_اسينك_انتظار": "replicate.prediction.Prediction.async_wait",
    "نسخ_بريديكتيون_بريديكتيون_اسينك_اوتبوت_مكرر": "replicate.prediction.Prediction.async_output_iterator",
    "نسخ_بريديكتيون_بريديكتيون_اسينك_تدفق": "replicate.prediction.Prediction.async_stream",
    "نسخ_بريديكتيون_بريديكتيون_اسينك_ريلود": "replicate.prediction.Prediction.async_reload",
    "نسخ_بريديكتيون_بريديكتيون_اسينك_كانسيل": "replicate.prediction.Prediction.async_cancel",
    "نسخ_بريديكتيون_بريديكتيون_انتظار": "replicate.prediction.Prediction.wait",
    "نسخ_بريديكتيون_بريديكتيون_اوتبوت_مكرر": "replicate.prediction.Prediction.output_iterator",
    "نسخ_بريديكتيون_بريديكتيون_تدفق": "replicate.prediction.Prediction.stream",
    "نسخ_بريديكتيون_بريديكتيون_ريلود": "replicate.prediction.Prediction.reload",
    "نسخ_بريديكتيون_بريديكتيون_كانسيل": "replicate.prediction.Prediction.cancel",
    "نسخ_بريديكتيون_بريديكتيونس": "replicate.prediction.Predictions",
    "نسخ_بريديكتيون_بريديكتيونس_إنشاء": "replicate.prediction.Predictions.create",
    "نسخ_بريديكتيون_بريديكتيونس_اسينك_إنشاء": "replicate.prediction.Predictions.async_create",
    "نسخ_بريديكتيون_بريديكتيونس_اسينك_جلب": "replicate.prediction.Predictions.async_get",
    "نسخ_بريديكتيون_بريديكتيونس_اسينك_قائمة": "replicate.prediction.Predictions.async_list",
    "نسخ_بريديكتيون_بريديكتيونس_اسينك_كانسيل": "replicate.prediction.Predictions.async_cancel",
    "نسخ_بريديكتيون_بريديكتيونس_جلب": "replicate.prediction.Predictions.get",
    "نسخ_بريديكتيون_بريديكتيونس_قائمة": "replicate.prediction.Predictions.list",
    "نسخ_بريديكتيون_بريديكتيونس_كانسيل": "replicate.prediction.Predictions.cancel",
    "نسخ_ترينينج_ترينينج": "replicate.training.Training",
    "نسخ_ترينينج_ترينينج_اسينك_ريلود": "replicate.training.Training.async_reload",
    "نسخ_ترينينج_ترينينج_اسينك_كانسيل": "replicate.training.Training.async_cancel",
    "نسخ_ترينينج_ترينينج_ريلود": "replicate.training.Training.reload",
    "نسخ_ترينينج_ترينينج_كانسيل": "replicate.training.Training.cancel",
    "نسخ_ترينينج_ترينينجس": "replicate.training.Trainings",
    "نسخ_ترينينج_ترينينجس_إنشاء": "replicate.training.Trainings.create",
    "نسخ_ترينينج_ترينينجس_اسينك_إنشاء": "replicate.training.Trainings.async_create",
    "نسخ_ترينينج_ترينينجس_اسينك_جلب": "replicate.training.Trainings.async_get",
    "نسخ_ترينينج_ترينينجس_اسينك_قائمة": "replicate.training.Trainings.async_list",
    "نسخ_ترينينج_ترينينجس_اسينك_كانسيل": "replicate.training.Trainings.async_cancel",
    "نسخ_ترينينج_ترينينجس_جلب": "replicate.training.Trainings.get",
    "نسخ_ترينينج_ترينينجس_قائمة": "replicate.training.Trainings.list",
    "نسخ_ترينينج_ترينينجس_كانسيل": "replicate.training.Trainings.cancel",
    "نسخ_ديبلويمينت_ديبلويمينت": "replicate.deployment.Deployment",
    "نسخ_ديبلويمينت_ديبلويمينت_بريديكتيونس": "replicate.deployment.DeploymentPredictions",
    "نسخ_ديبلويمينت_ديبلويمينت_بريديكتيونس_إنشاء": "replicate.deployment.DeploymentPredictions.create",
    "نسخ_ديبلويمينت_ديبلويمينت_بريديكتيونس_اسينك_إنشاء": "replicate.deployment.DeploymentPredictions.async_create",
    "نسخ_ديبلويمينت_ديبلويمينتس": "replicate.deployment.Deployments",
    "نسخ_ديبلويمينت_ديبلويمينتس_إنشاء": "replicate.deployment.Deployments.create",
    "نسخ_ديبلويمينت_ديبلويمينتس_احذف": "replicate.deployment.Deployments.delete",
    "نسخ_ديبلويمينت_ديبلويمينتس_اسينك_إنشاء": "replicate.deployment.Deployments.async_create",
    "نسخ_ديبلويمينت_ديبلويمينتس_اسينك_احذف": "replicate.deployment.Deployments.async_delete",
    "نسخ_ديبلويمينت_ديبلويمينتس_اسينك_جلب": "replicate.deployment.Deployments.async_get",
    "نسخ_ديبلويمينت_ديبلويمينتس_اسينك_حدّث": "replicate.deployment.Deployments.async_update",
    "نسخ_ديبلويمينت_ديبلويمينتس_اسينك_قائمة": "replicate.deployment.Deployments.async_list",
    "نسخ_ديبلويمينت_ديبلويمينتس_بريديكتيونس": "replicate.deployment.DeploymentsPredictions",
    "نسخ_ديبلويمينت_ديبلويمينتس_بريديكتيونس_إنشاء": "replicate.deployment.DeploymentsPredictions.create",
    "نسخ_ديبلويمينت_ديبلويمينتس_بريديكتيونس_اسينك_إنشاء": "replicate.deployment.DeploymentsPredictions.async_create",
    "نسخ_ديبلويمينت_ديبلويمينتس_جلب": "replicate.deployment.Deployments.get",
    "نسخ_ديبلويمينت_ديبلويمينتس_حدّث": "replicate.deployment.Deployments.update",
    "نسخ_ديبلويمينت_ديبلويمينتس_قائمة": "replicate.deployment.Deployments.list",
    "نسخ_ريساورك_ريساورك": "replicate.resource.Resource",
    "نسخ_ريساورك_ناميسباك": "replicate.resource.Namespace",
    "نسخ_ستشيما_فيرسيون_يملك_نو_اري_نوع": "replicate.schema.version_has_no_array_type",
    "نسخ_ستشيما_ماك_ستشيما_باكواردس_كومباتيبل": "replicate.schema.make_schema_backwards_compatible",
    "نسخ_فيرسيون_فيرسيون": "replicate.version.Version",
    "نسخ_فيرسيون_فيرسيونس": "replicate.version.Versions",
    "نسخ_فيرسيون_فيرسيونس_احذف": "replicate.version.Versions.delete",
    "نسخ_فيرسيون_فيرسيونس_اسينك_احذف": "replicate.version.Versions.async_delete",
    "نسخ_فيرسيون_فيرسيونس_اسينك_جلب": "replicate.version.Versions.async_get",
    "نسخ_فيرسيون_فيرسيونس_اسينك_قائمة": "replicate.version.Versions.async_list",
    "نسخ_فيرسيون_فيرسيونس_جلب": "replicate.version.Versions.get",
    "نسخ_فيرسيون_فيرسيونس_قائمة": "replicate.version.Versions.list",
    "نسخ_كلينت_إعادة_محاولة_ترانسبورت": "replicate.client.RetryTransport",
    "نسخ_كلينت_إعادة_محاولة_ترانسبورت_أغلق": "replicate.client.RetryTransport.close",
    "نسخ_كلينت_إعادة_محاولة_ترانسبورت_اكلوس": "replicate.client.RetryTransport.aclose",
    "نسخ_كلينت_إعادة_محاولة_ترانسبورت_هاندل_اسينك_ريكويست": "replicate.client.RetryTransport.handle_async_request",
    "نسخ_كلينت_إعادة_محاولة_ترانسبورت_هاندل_ريكويست": "replicate.client.RetryTransport.handle_request",
    "نسخ_كلينت_كلينت": "replicate.client.Client",
    "نسخ_كلينت_كلينت_اسينك_تدفق": "replicate.client.Client.async_stream",
    "نسخ_كلينت_كلينت_اسينك_شغّل": "replicate.client.Client.async_run",
    "نسخ_كلينت_كلينت_تدفق": "replicate.client.Client.stream",
    "نسخ_كلينت_كلينت_شغّل": "replicate.client.Client.run",
    "نسخ_كوليكتيون_كوليكتيون": "replicate.collection.Collection",
    "نسخ_كوليكتيون_كوليكتيونس": "replicate.collection.Collections",
    "نسخ_كوليكتيون_كوليكتيونس_اسينك_جلب": "replicate.collection.Collections.async_get",
    "نسخ_كوليكتيون_كوليكتيونس_اسينك_قائمة": "replicate.collection.Collections.async_list",
    "نسخ_كوليكتيون_كوليكتيونس_جلب": "replicate.collection.Collections.get",
    "نسخ_كوليكتيون_كوليكتيونس_قائمة": "replicate.collection.Collections.list",
    "نسخ_ملف_فيليس": "replicate.file.Files",
    "نسخ_ملف_فيليس_إنشاء": "replicate.file.Files.create",
    "نسخ_ملف_فيليس_احذف": "replicate.file.Files.delete",
    "نسخ_ملف_فيليس_اسينك_إنشاء": "replicate.file.Files.async_create",
    "نسخ_ملف_فيليس_اسينك_احذف": "replicate.file.Files.async_delete",
    "نسخ_ملف_فيليس_اسينك_جلب": "replicate.file.Files.async_get",
    "نسخ_ملف_فيليس_اسينك_قائمة": "replicate.file.Files.async_list",
    "نسخ_ملف_فيليس_جلب": "replicate.file.Files.get",
    "نسخ_ملف_فيليس_قائمة": "replicate.file.Files.list",
    "نسخ_ملف_ملف": "replicate.file.File",
    "نسخ_موديل_موديل": "replicate.model.Model",
    "نسخ_موديل_موديل_بريديكت": "replicate.model.Model.predict",
    "نسخ_موديل_موديل_ريلود": "replicate.model.Model.reload",
    "نسخ_موديل_موديلس": "replicate.model.Models",
    "نسخ_موديل_موديلس_إنشاء": "replicate.model.Models.create",
    "نسخ_موديل_موديلس_احذف": "replicate.model.Models.delete",
    "نسخ_موديل_موديلس_اسينك_إنشاء": "replicate.model.Models.async_create",
    "نسخ_موديل_موديلس_اسينك_احذف": "replicate.model.Models.async_delete",
    "نسخ_موديل_موديلس_اسينك_جلب": "replicate.model.Models.async_get",
    "نسخ_موديل_موديلس_اسينك_سيرتش": "replicate.model.Models.async_search",
    "نسخ_موديل_موديلس_اسينك_قائمة": "replicate.model.Models.async_list",
    "نسخ_موديل_موديلس_بريديكتيونس": "replicate.model.ModelsPredictions",
    "نسخ_موديل_موديلس_بريديكتيونس_إنشاء": "replicate.model.ModelsPredictions.create",
    "نسخ_موديل_موديلس_بريديكتيونس_اسينك_إنشاء": "replicate.model.ModelsPredictions.async_create",
    "نسخ_موديل_موديلس_جلب": "replicate.model.Models.get",
    "نسخ_موديل_موديلس_سيرتش": "replicate.model.Models.search",
    "نسخ_موديل_موديلس_قائمة": "replicate.model.Models.list",
    "نسخ_هيلبيرس_أساس_64_ينكود_ملف": "replicate.helpers.base64_encode_file",
    "نسخ_هيلبيرس_اسينك_ينكود_جسون": "replicate.helpers.async_encode_json",
    "نسخ_هيلبيرس_ترانسفورم_اوتبوت": "replicate.helpers.transform_output",
    "نسخ_هيلبيرس_ملف_اوتبوت": "replicate.helpers.FileOutput",
    "نسخ_هيلبيرس_ملف_اوتبوت_اريد": "replicate.helpers.FileOutput.aread",
    "نسخ_هيلبيرس_ملف_اوتبوت_اقرأ": "replicate.helpers.FileOutput.read",
    "نسخ_هيلبيرس_ينكود_جسون": "replicate.helpers.encode_json",
    "نسخ_ويبهوك_ميسينج_ويبهوك_بودي_خطأ": "replicate.webhook.MissingWebhookBodyError",
    "نسخ_ويبهوك_ميسينج_ويبهوك_هيدير_خطأ": "replicate.webhook.MissingWebhookHeaderError",
    "نسخ_ويبهوك_ويبهوك_سيجنينج_سيكريت": "replicate.webhook.WebhookSigningSecret",
    "نسخ_ويبهوك_ويبهوك_فاليداتيون_خطأ": "replicate.webhook.WebhookValidationError",
    "نسخ_ويبهوك_ويبهوكس": "replicate.webhook.Webhooks",
    "نسخ_ويبهوك_ويبهوكس_فاليدات": "replicate.webhook.Webhooks.validate",
    "نسخ_ويبهوك_ينفاليد_تيميستامب_خطأ": "replicate.webhook.InvalidTimestampError",
    "نسخ_ويبهوك_ينفاليد_سيجناتور_خطأ": "replicate.webhook.InvalidSignatureError",
    "نسخ_ويبهوك_ينفاليد_سيكريت_مفتاح_خطأ": "replicate.webhook.InvalidSecretKeyError",
    "نسخ_يدينتيفير_موديل_فيرسيون_يدينتيفير": "replicate.identifier.ModelVersionIdentifier",
    "نسخ_يدينتيفير_موديل_فيرسيون_يدينتيفير_بارس": "replicate.identifier.ModelVersionIdentifier.parse",
    "نسخ_يكسيبتيونس_ريبليكات_استثناء": "replicate.exceptions.ReplicateException",
    "نسخ_يكسيبتيونس_ريبليكات_خطأ": "replicate.exceptions.ReplicateError",
    "نسخ_يكسيبتيونس_ريبليكات_خطأ_إلى_قاموس": "replicate.exceptions.ReplicateError.to_dict",
    "نسخ_يكسيبتيونس_ريبليكات_خطأ_فروم_ريسبونس": "replicate.exceptions.ReplicateError.from_response",
    "نسخ_يكسيبتيونس_موديل_خطأ": "replicate.exceptions.ModelError",
}

REPLICATE_CONSTS = {
    "نسخ_باجيناتيون_TYPE_تشيكينج": "replicate.pagination.TYPE_CHECKING",
    "نسخ_بريديكتيون_TYPE_تشيكينج": "replicate.prediction.TYPE_CHECKING",
    "نسخ_ترينينج_TYPE_تشيكينج": "replicate.training.TYPE_CHECKING",
    "نسخ_ديبلويمينت_TYPE_تشيكينج": "replicate.deployment.TYPE_CHECKING",
    "نسخ_ريساورك_TYPE_تشيكينج": "replicate.resource.TYPE_CHECKING",
    "نسخ_فيرسيون_TYPE_تشيكينج": "replicate.version.TYPE_CHECKING",
    "نسخ_كلينت_TYPE_تشيكينج": "replicate.client.TYPE_CHECKING",
    "نسخ_كلينت_إعادة_محاولة_ترانسبورت_MAX_باكوف_WAIT": "replicate.client.RetryTransport.MAX_BACKOFF_WAIT",
    "نسخ_موديل_TYPE_تشيكينج": "replicate.model.TYPE_CHECKING",
    "نسخ_هيلبيرس_HAS_NUMPY": "replicate.helpers.HAS_NUMPY",
    "نسخ_هيلبيرس_TYPE_تشيكينج": "replicate.helpers.TYPE_CHECKING",
    "نسخ_ويبهوك_TYPE_تشيكينج": "replicate.webhook.TYPE_CHECKING",
    "نسخ_يدينتيفير_TYPE_تشيكينج": "replicate.identifier.TYPE_CHECKING",
    "نسخ_يكسيبتيونس_TYPE_تشيكينج": "replicate.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['replicate', 'replicate.account', 'replicate.client', 'replicate.collection', 'replicate.deployment', 'replicate.exceptions', 'replicate.file', 'replicate.hardware', 'replicate.helpers', 'replicate.identifier', 'replicate.model', 'replicate.pagination', 'replicate.prediction', 'replicate.resource', 'replicate.run', 'replicate.schema', 'replicate.stream', 'replicate.training', 'replicate.version', 'replicate.webhook']
IMPORT_CHECK = r"(?<![\w.])(?:replicate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REPLICATE_HELP = [
    "# replicate - تشغيل النماذج سحابيا",
]

_REPLICATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _replicate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REPLICATE_CONSTS:
        return REPLICATE_CONSTS[word]
    if word in REPLICATE_FUNCS:
        return REPLICATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REPLICATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REPLICATE_TOKEN.sub(_replicate_replace, text)
