# 📱 Phone Controller

أداة Python للتحكم الكامل في هاتف Android عبر **Termux:API**

---

## ⚡ تثبيت سريع

```bash
# 1. كلون المشروع
git clone https://github.com/YOUR_USERNAME/phone-controller.git
cd phone-controller

# 2. تشغيل سكريبت التثبيت
bash install.sh

# 3. تشغيل الأداة
python controller.py
```

---

## 📋 المتطلبات

| المتطلب | كيف تحصل عليه |
|---------|--------------|
| Termux | [F-Droid](https://f-droid.org/packages/com.termux/) |
| Termux:API App | [F-Droid](https://f-droid.org/packages/com.termux.api/) |
| Python | `pkg install python` |
| termux-api package | `pkg install termux-api` |

> ⚠️ **مهم:** يجب تثبيت **تطبيق Termux:API** من F-Droid (مش بس الحزمة)

---

## 🎯 الوظائف

### 📞 الاتصال والرسائل
- إجراء مكالمات هاتفية
- إرسال رسائل SMS
- قراءة الرسائل الواردة
- عرض سجل المكالمات
- البحث في جهات الاتصال

### 📸 الكاميرا والوسائط
- التقاط صور (أمامية / خلفية)
- تسجيل صوت من الميكروفون
- تحويل نص إلى كلام (TTS)
- تشغيل ملفات صوتية

### 📊 المعلومات والحساسات
- حالة البطارية مع شريط بصري
- معلومات الجهاز والشبكة
- الموقع الجغرافي + رابط Maps
- قراءة الحساسات المتاحة
- فحص شبكات WiFi المجاورة

### ⚙️ النظام والإعدادات
- إرسال إشعارات مخصصة
- التحكم في الاهتزاز
- تشغيل/إيقاف الفلاش
- ضبط مستوى الصوت
- القراءة/الكتابة في الحافظة

### 🛠️ أوامر مخصصة
- تنفيذ أي أمر `termux-*` مباشرة

---

## 🚀 تشغيل مباشر بدون clone

```bash
curl -sO https://raw.githubusercontent.com/YOUR_USERNAME/phone-controller/main/controller.py
python controller.py
```

---

## 📜 الرخصة

MIT License - استخدم بحرية ✌️
