# Smart Lost and Found Management System (SLFMS)

مشروع أكاديمي مبني باستخدام Python وDjango لإدارة بلاغات المفقودات والموجودات، مع محرك مطابقة، مطالبات إثبات ملكية، إشعارات، ولوحة مراجعة للمسؤول.

## ما تم إصلاحه في هذه النسخة

1. **رفع الصور:** قبول JPG/JPEG وPNG وWEBP فقط، بحد أقصى 5MB، مع فحص الامتداد ونوع المحتوى وسلامة الصورة. يظهر الحد المسموح بجانب زر الرفع وتظهر رسالة تشرح هل المشكلة في الحجم أو النوع أو الملف التالف.
2. **التسجيل:** متطلبات كلمة المرور تظهر قبل الإرسال: 10 أحرف على الأقل، حرف كبير وصغير، رقم، رمز، وعدم استخدام كلمات شائعة. تمت إضافة Confirm Password برسالة واضحة عند عدم التطابق.
3. **البحث:** تمت إضافة date picker وبحث exact date، مع إبقاء category وlocation وبقية الفلاتر مختارة بعد البحث.
4. **المطالبات:** private_description لا يظهر في صفحة البلاغ العامة. مالك البلاغ المفقود فقط يستطيع إرسال claim، ويُطلب منه ذكر تفصيل خاص يراه المراجع فقط. توضح الرسائل ما سيحدث بعد البلاغ والمطالبة.
5. **السير الكامل:** عند إضافة البلاغ المفقود أو الموجود بأي ترتيب تُنشأ المطابقة. عند إرسال المطالبة ثم موافقة المراجع تتغير حالة البلاغين إلى Returned وتصل إشعارات للأطراف.

## التشغيل المحلي

```bash
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env           # Windows: Copy-Item .env.example .env
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
python manage.py runserver
```

افتح `http://127.0.0.1:8000/`. استخدم `/items/` للبحث، `/items/new/` لإنشاء بلاغ، `/dashboard/` للوحة المستخدم، و`/dashboard/admin/` للوحة المراجع.

## الاختبارات

```bash
pytest -q
```

الاختبارات تغطي التسجيل وكلمة المرور، التحقق من رفع الصور، البحث بالتاريخ وحفظ الفلاتر، المطابقة ثنائية الاتجاه، claim، مراجعة المسؤول، Returned، والإشعارات.

## النشر على Render.com

### الطريقة الموصى بها

1. ارفع المجلد إلى GitHub، وتأكد أن `render.yaml` و`build.sh` في جذر المستودع.
2. في Render اختر **New > Blueprint** ثم اربط مستودع GitHub واختر `render.yaml`.
3. سيُنشئ Render خدمة الويب وقاعدة PostgreSQL. وافق على إنشاء الموارد.
4. بعد النشر، افتح رابط `onrender.com` الناتج. أمر البناء يشغل `migrate` و`collectstatic`، وأمر التشغيل هو `gunicorn config.wsgi:application`.
5. من Environment تأكد من وجود `DJANGO_SECRET_KEY` و`DJANGO_DEBUG=0` و`DJANGO_ALLOWED_HOSTS=.onrender.com`. إذا استخدمت اسم نطاق مخصصًا أضفه إلى `DJANGO_ALLOWED_HOSTS`.
6. أنشئ حساب مراجع عبر Shell في Render:

```bash
python manage.py createsuperuser
```

### ملاحظة مهمة عن الصور

نظام الملفات في خدمات Render قد يكون مؤقتًا عند إعادة النشر أو إعادة التشغيل. قاعدة البيانات تحفظ البلاغات، لكن صور `media/` تحتاج تخزينًا دائمًا في الإنتاج مثل Cloudinary أو S3. يمكن تشغيل المشروع بدون ذلك لأغراض العرض الأكاديمي، لكن يجب ربط object storage قبل الاستخدام الفعلي.

## تسلسل العرض أمام الدكتورة

أنشئ حسابين عاديين وحساب مراجع. من الحساب الأول أنشئ Lost report مع `private_description`. من الحساب الثاني أنشئ Found report ببيانات متقاربة؛ ستظهر المطابقة حتى لو أُضيف البلاغ الموجود لاحقًا. افتح البلاغ المفقود بالحساب الأول، أرسل claim مع التفصيل الخاص، ثم ادخل بحساب المراجع إلى `/dashboard/admin/` وافتح private verification answer واضغط **Approve & return**. ارجع إلى لوحتي الحسابين للتأكد من الإشعارات وحالة Returned.

## هيكل المشروع

- `accounts`: التسجيل والدخول والتحقق من كلمة المرور.
- `items`: البلاغات، الصور، البحث، التاريخ، ومحرك العرض.
- `matching`: حساب المطابقات ثنائية الاتجاه.
- `claims`: claim والمراجعة والتحويل إلى Returned.
- `notifications`: إشعارات الأحداث.
- `dashboard`: الصفحة الرئيسية ولوحات المستخدم والمراجع.
- `render.yaml`, `build.sh`: إعدادات Render.
