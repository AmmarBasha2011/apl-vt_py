# مكتبة vt_py للغة APL

مكتبة vt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vt`.

## التثبيت

```
عمار مكتبة تحميل vt_py
```

أو من داخل مشروعك:

```apl
استورد vt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vt`، فلازم تكون متسطبة:

```
pip install vt-py
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 69، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فت_خطأ_API_خطأ` | `vt.error.APIError` | دالة |
| `فت_خطأ_API_خطأ_فروم_قاموس` | `vt.error.APIError.from_dict` | دالة |
| `فت_فيد_فيد` | `vt.feed.Feed` | دالة |
| `فت_فيد_فيد_نوع` | `vt.feed.FeedType` | دالة |
| `فت_كلينت_تدفق_ريدير` | `vt.client.StreamReader` | دالة |
| `فت_كلينت_تدفق_ريدير_اقرأ` | `vt.client.StreamReader.read` | دالة |
| `فت_كلينت_تدفق_ريدير_اقرأ_اسينك` | `vt.client.StreamReader.read_async` | دالة |
| `فت_كلينت_تدفق_ريدير_ريداني` | `vt.client.StreamReader.readany` | دالة |
| `فت_كلينت_تدفق_ريدير_ريداني_اسينك` | `vt.client.StreamReader.readany_async` | دالة |
| `فت_كلينت_تدفق_ريدير_ريدتشونك` | `vt.client.StreamReader.readchunk` | دالة |
| `فت_كلينت_تدفق_ريدير_ريدتشونك_اسينك` | `vt.client.StreamReader.readchunk_async` | دالة |
| `فت_كلينت_تدفق_ريدير_ريدلين` | `vt.client.StreamReader.readline` | دالة |
| `فت_كلينت_تدفق_ريدير_ريدلين_اسينك` | `vt.client.StreamReader.readline_async` | دالة |
| `فت_كلينت_تدفق_ريدير_ريديكساكتلي` | `vt.client.StreamReader.readexactly` | دالة |
| `فت_كلينت_تدفق_ريدير_ريديكساكتلي_اسينك` | `vt.client.StreamReader.readexactly_async` | دالة |
| `فت_كلينت_كلينت` | `vt.client.Client` | دالة |
| `فت_كلينت_كلينت_أغلق` | `vt.client.Client.close` | دالة |
| `فت_كلينت_كلينت_أغلق_اسينك` | `vt.client.Client.close_async` | دالة |
| `فت_كلينت_كلينت_احذف` | `vt.client.Client.delete` | دالة |
| `فت_كلينت_كلينت_احذف_اسينك` | `vt.client.Client.delete_async` | دالة |
| `فت_كلينت_كلينت_انتظار_فور_اناليسيس_كومبليتيون` | `vt.client.Client.wait_for_analysis_completion` | دالة |
| `فت_كلينت_كلينت_باتش` | `vt.client.Client.patch` | دالة |
| `فت_كلينت_كلينت_باتش_اسينك` | `vt.client.Client.patch_async` | دالة |
| `فت_كلينت_كلينت_باتش_وبجيكت` | `vt.client.Client.patch_object` | دالة |
| `فت_كلينت_كلينت_باتش_وبجيكت_اسينك` | `vt.client.Client.patch_object_async` | دالة |
| `فت_كلينت_كلينت_بوست` | `vt.client.Client.post` | دالة |
| `فت_كلينت_كلينت_بوست_اسينك` | `vt.client.Client.post_async` | دالة |
| `فت_كلينت_كلينت_بوست_وبجيكت` | `vt.client.Client.post_object` | دالة |
| `فت_كلينت_كلينت_بوست_وبجيكت_اسينك` | `vt.client.Client.post_object_async` | دالة |
| `فت_كلينت_كلينت_جلب` | `vt.client.Client.get` | دالة |
| `فت_كلينت_كلينت_جلب_اسينك` | `vt.client.Client.get_async` | دالة |
| `فت_كلينت_كلينت_جلب_بيانات` | `vt.client.Client.get_data` | دالة |
| `فت_كلينت_كلينت_جلب_بيانات_اسينك` | `vt.client.Client.get_data_async` | دالة |
| `فت_كلينت_كلينت_جلب_جسون` | `vt.client.Client.get_json` | دالة |
| `فت_كلينت_كلينت_جلب_جسون_اسينك` | `vt.client.Client.get_json_async` | دالة |
| `فت_كلينت_كلينت_جلب_خطأ_اسينك` | `vt.client.Client.get_error_async` | دالة |
| `فت_كلينت_كلينت_جلب_وبجيكت` | `vt.client.Client.get_object` | دالة |
| `فت_كلينت_كلينت_جلب_وبجيكت_اسينك` | `vt.client.Client.get_object_async` | دالة |
| `فت_كلينت_كلينت_دونلود_اضمم_فيليس` | `vt.client.Client.download_zip_files` | دالة |
| `فت_كلينت_كلينت_دونلود_اضمم_فيليس_اسينك` | `vt.client.Client.download_zip_files_async` | دالة |
| `فت_كلينت_كلينت_دونلود_ملف` | `vt.client.Client.download_file` | دالة |
| `فت_كلينت_كلينت_دونلود_ملف_اسينك` | `vt.client.Client.download_file_async` | دالة |
| `فت_كلينت_كلينت_ريسبونس` | `vt.client.ClientResponse` | دالة |
| `فت_كلينت_كلينت_ريسبونس_اقرأ` | `vt.client.ClientResponse.read` | دالة |
| `فت_كلينت_كلينت_ريسبونس_اقرأ_اسينك` | `vt.client.ClientResponse.read_async` | دالة |
| `فت_كلينت_كلينت_ريسبونس_جسون` | `vt.client.ClientResponse.json` | دالة |
| `فت_كلينت_كلينت_ريسبونس_جسون_اسينك` | `vt.client.ClientResponse.json_async` | دالة |
| `فت_كلينت_كلينت_ريسبونس_نص` | `vt.client.ClientResponse.text` | دالة |
| `فت_كلينت_كلينت_ريسبونس_نص_اسينك` | `vt.client.ClientResponse.text_async` | دالة |
| `فت_كلينت_كلينت_سكان_ملف` | `vt.client.Client.scan_file` | دالة |
| `فت_كلينت_كلينت_سكان_ملف_اسينك` | `vt.client.Client.scan_file_async` | دالة |
| `فت_كلينت_كلينت_سكان_ملف_بريفات` | `vt.client.Client.scan_file_private` | دالة |
| `فت_كلينت_كلينت_سكان_ملف_بريفات_اسينك` | `vt.client.Client.scan_file_private_async` | دالة |
| `فت_كلينت_كلينت_سكان_ورل` | `vt.client.Client.scan_url` | دالة |
| `فت_كلينت_كلينت_سكان_ورل_اسينك` | `vt.client.Client.scan_url_async` | دالة |
| `فت_كلينت_كلينت_سكان_ورل_بريفات` | `vt.client.Client.scan_url_private` | دالة |
| `فت_كلينت_كلينت_سكان_ورل_بريفات_اسينك` | `vt.client.Client.scan_url_private_async` | دالة |
| `فت_كلينت_كلينت_فيد` | `vt.client.Client.feed` | دالة |
| `فت_كلينت_كلينت_مكرر` | `vt.client.Client.iterator` | دالة |
| `فت_كلينت_ورل_يد` | `vt.client.url_id` | دالة |
| `فت_مكرر_مكرر` | `vt.iterator.Iterator` | دالة |
| `فت_وبجيكت_إلى_بلين_قاموس` | `vt.object.to_plain_dict` | دالة |
| `فت_وبجيكت_وبجيكت` | `vt.object.Object` | دالة |
| `فت_وبجيكت_وبجيكت_إلى_قاموس` | `vt.object.Object.to_dict` | دالة |
| `فت_وبجيكت_وبجيكت_جلب` | `vt.object.Object.get` | دالة |
| `فت_وبجيكت_وبجيكت_ضبط_بيانات` | `vt.object.Object.set_data` | دالة |
| `فت_وبجيكت_وبجيكت_فروم_قاموس` | `vt.object.Object.from_dict` | دالة |
| `فت_وبجيكت_وهيستل_بلوير_قاموس` | `vt.object.WhistleBlowerDict` | دالة |
| `فت_وتيلس_ماك_تزامن` | `vt.utils.make_sync` | دالة |
