# مكتبة replicate للغة APL

تشغيل النماذج سحابيا. كلمات عربية للغة APL تلف حزمة Python الحقيقية `replicate`.

## التثبيت

```
عمار مكتبة تحميل replicate
```

أو من داخل مشروعك:

```apl
استورد replicate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `replicate`، فلازم تكون متسطبة:

```
pip install replicate
```

## الكلمات اللي بتضيفها

**152 عنصراً عربياً** (الدوال: 138، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نسخ_اكاونت_اكاونت` | `replicate.account.Account` | دالة |
| `نسخ_اكاونت_اكاونتس` | `replicate.account.Accounts` | دالة |
| `نسخ_اكاونت_اكاونتس_اسينك_كورينت` | `replicate.account.Accounts.async_current` | دالة |
| `نسخ_اكاونت_اكاونتس_كورينت` | `replicate.account.Accounts.current` | دالة |
| `نسخ_باجيناتيون_اسينك_باجينات` | `replicate.pagination.async_paginate` | دالة |
| `نسخ_باجيناتيون_باج` | `replicate.pagination.Page` | دالة |
| `نسخ_باجيناتيون_باجينات` | `replicate.pagination.paginate` | دالة |
| `نسخ_بريديكتيون_إنشاء_بريديكتيون_ريكويست_بارامس` | `replicate.prediction.CreatePredictionRequestParams` | دالة |
| `نسخ_بريديكتيون_بريديكتيون` | `replicate.prediction.Prediction` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_اسينك_انتظار` | `replicate.prediction.Prediction.async_wait` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_اسينك_اوتبوت_مكرر` | `replicate.prediction.Prediction.async_output_iterator` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_اسينك_تدفق` | `replicate.prediction.Prediction.async_stream` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_اسينك_ريلود` | `replicate.prediction.Prediction.async_reload` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_اسينك_كانسيل` | `replicate.prediction.Prediction.async_cancel` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_انتظار` | `replicate.prediction.Prediction.wait` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_اوتبوت_مكرر` | `replicate.prediction.Prediction.output_iterator` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_تدفق` | `replicate.prediction.Prediction.stream` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_ريلود` | `replicate.prediction.Prediction.reload` | دالة |
| `نسخ_بريديكتيون_بريديكتيون_كانسيل` | `replicate.prediction.Prediction.cancel` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس` | `replicate.prediction.Predictions` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_إنشاء` | `replicate.prediction.Predictions.create` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_اسينك_إنشاء` | `replicate.prediction.Predictions.async_create` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_اسينك_جلب` | `replicate.prediction.Predictions.async_get` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_اسينك_قائمة` | `replicate.prediction.Predictions.async_list` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_اسينك_كانسيل` | `replicate.prediction.Predictions.async_cancel` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_جلب` | `replicate.prediction.Predictions.get` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_قائمة` | `replicate.prediction.Predictions.list` | دالة |
| `نسخ_بريديكتيون_بريديكتيونس_كانسيل` | `replicate.prediction.Predictions.cancel` | دالة |
| `نسخ_ترينينج_ترينينج` | `replicate.training.Training` | دالة |
| `نسخ_ترينينج_ترينينج_اسينك_ريلود` | `replicate.training.Training.async_reload` | دالة |
| `نسخ_ترينينج_ترينينج_اسينك_كانسيل` | `replicate.training.Training.async_cancel` | دالة |
| `نسخ_ترينينج_ترينينج_ريلود` | `replicate.training.Training.reload` | دالة |
| `نسخ_ترينينج_ترينينج_كانسيل` | `replicate.training.Training.cancel` | دالة |
| `نسخ_ترينينج_ترينينجس` | `replicate.training.Trainings` | دالة |
| `نسخ_ترينينج_ترينينجس_إنشاء` | `replicate.training.Trainings.create` | دالة |
| `نسخ_ترينينج_ترينينجس_اسينك_إنشاء` | `replicate.training.Trainings.async_create` | دالة |
| `نسخ_ترينينج_ترينينجس_اسينك_جلب` | `replicate.training.Trainings.async_get` | دالة |
| `نسخ_ترينينج_ترينينجس_اسينك_قائمة` | `replicate.training.Trainings.async_list` | دالة |
| `نسخ_ترينينج_ترينينجس_اسينك_كانسيل` | `replicate.training.Trainings.async_cancel` | دالة |
| `نسخ_ترينينج_ترينينجس_جلب` | `replicate.training.Trainings.get` | دالة |
| `نسخ_ترينينج_ترينينجس_قائمة` | `replicate.training.Trainings.list` | دالة |
| `نسخ_ترينينج_ترينينجس_كانسيل` | `replicate.training.Trainings.cancel` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينت` | `replicate.deployment.Deployment` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينت_بريديكتيونس` | `replicate.deployment.DeploymentPredictions` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينت_بريديكتيونس_إنشاء` | `replicate.deployment.DeploymentPredictions.create` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينت_بريديكتيونس_اسينك_إنشاء` | `replicate.deployment.DeploymentPredictions.async_create` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس` | `replicate.deployment.Deployments` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_إنشاء` | `replicate.deployment.Deployments.create` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_احذف` | `replicate.deployment.Deployments.delete` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_اسينك_إنشاء` | `replicate.deployment.Deployments.async_create` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_اسينك_احذف` | `replicate.deployment.Deployments.async_delete` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_اسينك_جلب` | `replicate.deployment.Deployments.async_get` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_اسينك_حدّث` | `replicate.deployment.Deployments.async_update` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_اسينك_قائمة` | `replicate.deployment.Deployments.async_list` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_بريديكتيونس` | `replicate.deployment.DeploymentsPredictions` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_بريديكتيونس_إنشاء` | `replicate.deployment.DeploymentsPredictions.create` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_بريديكتيونس_اسينك_إنشاء` | `replicate.deployment.DeploymentsPredictions.async_create` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_جلب` | `replicate.deployment.Deployments.get` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_حدّث` | `replicate.deployment.Deployments.update` | دالة |
| `نسخ_ديبلويمينت_ديبلويمينتس_قائمة` | `replicate.deployment.Deployments.list` | دالة |
| `نسخ_ريساورك_ريساورك` | `replicate.resource.Resource` | دالة |
| `نسخ_ريساورك_ناميسباك` | `replicate.resource.Namespace` | دالة |
| `نسخ_ستشيما_فيرسيون_يملك_نو_اري_نوع` | `replicate.schema.version_has_no_array_type` | دالة |
| `نسخ_ستشيما_ماك_ستشيما_باكواردس_كومباتيبل` | `replicate.schema.make_schema_backwards_compatible` | دالة |
| `نسخ_فيرسيون_فيرسيون` | `replicate.version.Version` | دالة |
| `نسخ_فيرسيون_فيرسيونس` | `replicate.version.Versions` | دالة |
| `نسخ_فيرسيون_فيرسيونس_احذف` | `replicate.version.Versions.delete` | دالة |
| `نسخ_فيرسيون_فيرسيونس_اسينك_احذف` | `replicate.version.Versions.async_delete` | دالة |
| `نسخ_فيرسيون_فيرسيونس_اسينك_جلب` | `replicate.version.Versions.async_get` | دالة |
| `نسخ_فيرسيون_فيرسيونس_اسينك_قائمة` | `replicate.version.Versions.async_list` | دالة |
| `نسخ_فيرسيون_فيرسيونس_جلب` | `replicate.version.Versions.get` | دالة |
| `نسخ_فيرسيون_فيرسيونس_قائمة` | `replicate.version.Versions.list` | دالة |
| `نسخ_كلينت_إعادة_محاولة_ترانسبورت` | `replicate.client.RetryTransport` | دالة |
| `نسخ_كلينت_إعادة_محاولة_ترانسبورت_أغلق` | `replicate.client.RetryTransport.close` | دالة |
| `نسخ_كلينت_إعادة_محاولة_ترانسبورت_اكلوس` | `replicate.client.RetryTransport.aclose` | دالة |
| `نسخ_كلينت_إعادة_محاولة_ترانسبورت_هاندل_اسينك_ريكويست` | `replicate.client.RetryTransport.handle_async_request` | دالة |
| `نسخ_كلينت_إعادة_محاولة_ترانسبورت_هاندل_ريكويست` | `replicate.client.RetryTransport.handle_request` | دالة |
| `نسخ_كلينت_كلينت` | `replicate.client.Client` | دالة |
| `نسخ_كلينت_كلينت_اسينك_تدفق` | `replicate.client.Client.async_stream` | دالة |
| `نسخ_كلينت_كلينت_اسينك_شغّل` | `replicate.client.Client.async_run` | دالة |
| `نسخ_كلينت_كلينت_تدفق` | `replicate.client.Client.stream` | دالة |
| `نسخ_كلينت_كلينت_شغّل` | `replicate.client.Client.run` | دالة |
| `نسخ_كوليكتيون_كوليكتيون` | `replicate.collection.Collection` | دالة |
| `نسخ_كوليكتيون_كوليكتيونس` | `replicate.collection.Collections` | دالة |
| `نسخ_كوليكتيون_كوليكتيونس_اسينك_جلب` | `replicate.collection.Collections.async_get` | دالة |
| `نسخ_كوليكتيون_كوليكتيونس_اسينك_قائمة` | `replicate.collection.Collections.async_list` | دالة |
| `نسخ_كوليكتيون_كوليكتيونس_جلب` | `replicate.collection.Collections.get` | دالة |
| `نسخ_كوليكتيون_كوليكتيونس_قائمة` | `replicate.collection.Collections.list` | دالة |
| `نسخ_ملف_فيليس` | `replicate.file.Files` | دالة |
| `نسخ_ملف_فيليس_إنشاء` | `replicate.file.Files.create` | دالة |
| `نسخ_ملف_فيليس_احذف` | `replicate.file.Files.delete` | دالة |
| `نسخ_ملف_فيليس_اسينك_إنشاء` | `replicate.file.Files.async_create` | دالة |
| `نسخ_ملف_فيليس_اسينك_احذف` | `replicate.file.Files.async_delete` | دالة |
| `نسخ_ملف_فيليس_اسينك_جلب` | `replicate.file.Files.async_get` | دالة |
| `نسخ_ملف_فيليس_اسينك_قائمة` | `replicate.file.Files.async_list` | دالة |
| `نسخ_ملف_فيليس_جلب` | `replicate.file.Files.get` | دالة |
| `نسخ_ملف_فيليس_قائمة` | `replicate.file.Files.list` | دالة |
| `نسخ_ملف_ملف` | `replicate.file.File` | دالة |
| `نسخ_موديل_موديل` | `replicate.model.Model` | دالة |
| `نسخ_موديل_موديل_بريديكت` | `replicate.model.Model.predict` | دالة |
| `نسخ_موديل_موديل_ريلود` | `replicate.model.Model.reload` | دالة |
| `نسخ_موديل_موديلس` | `replicate.model.Models` | دالة |
| `نسخ_موديل_موديلس_إنشاء` | `replicate.model.Models.create` | دالة |
| `نسخ_موديل_موديلس_احذف` | `replicate.model.Models.delete` | دالة |
| `نسخ_موديل_موديلس_اسينك_إنشاء` | `replicate.model.Models.async_create` | دالة |
| `نسخ_موديل_موديلس_اسينك_احذف` | `replicate.model.Models.async_delete` | دالة |
| `نسخ_موديل_موديلس_اسينك_جلب` | `replicate.model.Models.async_get` | دالة |
| `نسخ_موديل_موديلس_اسينك_سيرتش` | `replicate.model.Models.async_search` | دالة |
| `نسخ_موديل_موديلس_اسينك_قائمة` | `replicate.model.Models.async_list` | دالة |
| `نسخ_موديل_موديلس_بريديكتيونس` | `replicate.model.ModelsPredictions` | دالة |
| `نسخ_موديل_موديلس_بريديكتيونس_إنشاء` | `replicate.model.ModelsPredictions.create` | دالة |
| `نسخ_موديل_موديلس_بريديكتيونس_اسينك_إنشاء` | `replicate.model.ModelsPredictions.async_create` | دالة |
| `نسخ_موديل_موديلس_جلب` | `replicate.model.Models.get` | دالة |
| `نسخ_موديل_موديلس_سيرتش` | `replicate.model.Models.search` | دالة |
| `نسخ_موديل_موديلس_قائمة` | `replicate.model.Models.list` | دالة |
| `نسخ_هيلبيرس_أساس_64_ينكود_ملف` | `replicate.helpers.base64_encode_file` | دالة |
| `نسخ_هيلبيرس_اسينك_ينكود_جسون` | `replicate.helpers.async_encode_json` | دالة |
| `نسخ_هيلبيرس_ترانسفورم_اوتبوت` | `replicate.helpers.transform_output` | دالة |
| `نسخ_هيلبيرس_ملف_اوتبوت` | `replicate.helpers.FileOutput` | دالة |
| `نسخ_هيلبيرس_ملف_اوتبوت_اريد` | `replicate.helpers.FileOutput.aread` | دالة |
| `نسخ_هيلبيرس_ملف_اوتبوت_اقرأ` | `replicate.helpers.FileOutput.read` | دالة |
| `نسخ_هيلبيرس_ينكود_جسون` | `replicate.helpers.encode_json` | دالة |
| `نسخ_ويبهوك_ميسينج_ويبهوك_بودي_خطأ` | `replicate.webhook.MissingWebhookBodyError` | دالة |
| `نسخ_ويبهوك_ميسينج_ويبهوك_هيدير_خطأ` | `replicate.webhook.MissingWebhookHeaderError` | دالة |
| `نسخ_ويبهوك_ويبهوك_سيجنينج_سيكريت` | `replicate.webhook.WebhookSigningSecret` | دالة |
| `نسخ_ويبهوك_ويبهوك_فاليداتيون_خطأ` | `replicate.webhook.WebhookValidationError` | دالة |
| `نسخ_ويبهوك_ويبهوكس` | `replicate.webhook.Webhooks` | دالة |
| `نسخ_ويبهوك_ويبهوكس_فاليدات` | `replicate.webhook.Webhooks.validate` | دالة |
| `نسخ_ويبهوك_ينفاليد_تيميستامب_خطأ` | `replicate.webhook.InvalidTimestampError` | دالة |
| `نسخ_ويبهوك_ينفاليد_سيجناتور_خطأ` | `replicate.webhook.InvalidSignatureError` | دالة |
| `نسخ_ويبهوك_ينفاليد_سيكريت_مفتاح_خطأ` | `replicate.webhook.InvalidSecretKeyError` | دالة |
| `نسخ_يدينتيفير_موديل_فيرسيون_يدينتيفير` | `replicate.identifier.ModelVersionIdentifier` | دالة |
| `نسخ_يدينتيفير_موديل_فيرسيون_يدينتيفير_بارس` | `replicate.identifier.ModelVersionIdentifier.parse` | دالة |
| `نسخ_يكسيبتيونس_ريبليكات_استثناء` | `replicate.exceptions.ReplicateException` | دالة |
| `نسخ_يكسيبتيونس_ريبليكات_خطأ` | `replicate.exceptions.ReplicateError` | دالة |
| `نسخ_يكسيبتيونس_ريبليكات_خطأ_إلى_قاموس` | `replicate.exceptions.ReplicateError.to_dict` | دالة |
| `نسخ_يكسيبتيونس_ريبليكات_خطأ_فروم_ريسبونس` | `replicate.exceptions.ReplicateError.from_response` | دالة |
| `نسخ_يكسيبتيونس_موديل_خطأ` | `replicate.exceptions.ModelError` | دالة |
| `نسخ_باجيناتيون_TYPE_تشيكينج` | `replicate.pagination.TYPE_CHECKING` | ثابت |
| `نسخ_بريديكتيون_TYPE_تشيكينج` | `replicate.prediction.TYPE_CHECKING` | ثابت |
| `نسخ_ترينينج_TYPE_تشيكينج` | `replicate.training.TYPE_CHECKING` | ثابت |
| `نسخ_ديبلويمينت_TYPE_تشيكينج` | `replicate.deployment.TYPE_CHECKING` | ثابت |
| `نسخ_ريساورك_TYPE_تشيكينج` | `replicate.resource.TYPE_CHECKING` | ثابت |
| `نسخ_فيرسيون_TYPE_تشيكينج` | `replicate.version.TYPE_CHECKING` | ثابت |
| `نسخ_كلينت_TYPE_تشيكينج` | `replicate.client.TYPE_CHECKING` | ثابت |
| `نسخ_كلينت_إعادة_محاولة_ترانسبورت_MAX_باكوف_WAIT` | `replicate.client.RetryTransport.MAX_BACKOFF_WAIT` | ثابت |
| `نسخ_موديل_TYPE_تشيكينج` | `replicate.model.TYPE_CHECKING` | ثابت |
| `نسخ_هيلبيرس_HAS_NUMPY` | `replicate.helpers.HAS_NUMPY` | ثابت |
| `نسخ_هيلبيرس_TYPE_تشيكينج` | `replicate.helpers.TYPE_CHECKING` | ثابت |
| `نسخ_ويبهوك_TYPE_تشيكينج` | `replicate.webhook.TYPE_CHECKING` | ثابت |
| `نسخ_يدينتيفير_TYPE_تشيكينج` | `replicate.identifier.TYPE_CHECKING` | ثابت |
| `نسخ_يكسيبتيونس_TYPE_تشيكينج` | `replicate.exceptions.TYPE_CHECKING` | ثابت |
