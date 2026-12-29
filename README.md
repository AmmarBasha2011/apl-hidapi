Last updated: 2026-12-04

# مكتبة hidapi للغة APL

مكتبة hid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hid`.

## التثبيت

```
عمار مكتبة تحميل hidapi
```

أو من داخل مشروعك:

```apl
استورد hid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hid`، فلازم تكون متسطبة:

```
pip install hidapi
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيد_ديفيك` | `hid.device` | دالة |
| `هيد_ديفيك_أغلق` | `hid.device.close` | دالة |
| `هيد_ديفيك_افتح` | `hid.device.open` | دالة |
| `هيد_ديفيك_افتح_مسار` | `hid.device.open_path` | دالة |
| `هيد_ديفيك_اقرأ` | `hid.device.read` | دالة |
| `هيد_ديفيك_اكتب` | `hid.device.write` | دالة |
| `هيد_ديفيك_جلب_ريبورت_ديسكريبتور` | `hid.device.get_report_descriptor` | دالة |
| `هيد_ديفيك_جلب_سيريال_رقم_نص` | `hid.device.get_serial_number_string` | دالة |
| `هيد_ديفيك_جلب_ضرب_نص` | `hid.device.get_product_string` | دالة |
| `هيد_ديفيك_جلب_فيتور_ريبورت` | `hid.device.get_feature_report` | دالة |
| `هيد_ديفيك_جلب_مانوفاكتورير_نص` | `hid.device.get_manufacturer_string` | دالة |
| `هيد_ديفيك_جلب_ينبوت_ريبورت` | `hid.device.get_input_report` | دالة |
| `هيد_ديفيك_جلب_ينديكسيد_نص` | `hid.device.get_indexed_string` | دالة |
| `هيد_ديفيك_خطأ` | `hid.device.error` | دالة |
| `هيد_ديفيك_سيند_فيتور_ريبورت` | `hid.device.send_feature_report` | دالة |
| `هيد_ديفيك_ضبط_نونبلوكينج` | `hid.device.set_nonblocking` | دالة |
