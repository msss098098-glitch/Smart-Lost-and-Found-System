# Smart Lost and Found Management System (SLFMS)

مشروع تخرج أكاديمي مبني باستخدام **Python وDjango** لإدارة المفقودات والموجودات، مع محرك مطابقة ذكي متعدد العوامل، نظام مطالبات وإثبات ملكية، لوحة إدارة، وREST API.

## أهم المزايا

- تسجيل المستخدمين وتسجيل الدخول والخروج.
- إنشاء بلاغات Lost وFound بالحقول الأكاديمية: الاسم، التصنيف، العلامة، الطراز، اللون، الوصف، الموقع، التاريخ، الوقت، الصورة، الخصائص المميزة، والوصف الخاص للتحقق.
- البحث والتصفية حسب الكلمات، التصنيف، اللون، الموقع، التاريخ، والعلامة التجارية.
- محرك Smart Matching يعتمد أوزانًا موثقة للفئة والعلامة والطراز واللون والموقع والتاريخ والوصف والصورة.
- حالات البلاغ: Pending, Approved, Possible Match, Claim Requested, Returned, Rejected, Cancelled, Expired.
- طلب Claim مع إجابة تحقق خاصة لا تظهر للعامة.
- لوحة إدارة Django Admin ولوحة تشغيل خاصة للمسؤول لمراجعة المطالبات.
- REST API للبلاغات والمطابقات عبر `/api/items/` و`/api/matches/`.
- SQLite افتراضيًا، مع إعداد PostgreSQL من خلال `.env`.
- حماية CSRF، تشفير كلمات المرور، التحقق من الصور، صلاحيات المستخدم والمسؤول، واستعلامات ORM آمنة.
- اختبارات Pytest تغطي التسجيل، إنشاء البلاغ، البحث، والمطابقة.

## التشغيل السريع

```bash
cd smart_lost_found_django
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations accounts items claims notifications
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

افتح `http://127.0.0.1:8000`.

## التشغيل على Windows PowerShell

```powershell
cd smart_lost_found_django
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations accounts items claims notifications
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```

## صفحات مهمة

| الصفحة | الرابط |
|---|---|
| الرئيسية | `/` |
| التسجيل | `/accounts/register/` |
| الدخول | `/accounts/login/` |
| البحث | `/items/` |
| بلاغ جديد | `/items/new/` |
| لوحة المستخدم | `/dashboard/` |
| لوحة الإدارة | `/dashboard/admin/` |
| Django Admin | `/admin/` |
| REST Items API | `/api/items/` |
| REST Matches API | `/api/matches/` |

## الاختبارات

```bash
pytest -q
```

## إعداد PostgreSQL

غيّر القيم في `.env`:

```env
DB_ENGINE=postgresql
DB_NAME=lost_found
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```

## السيناريو المقترح للعرض أمام لجنة التخرج

أنشئ مستخدمين. المستخدم الأول ينشر Lost Item مثل iPhone 15 أسود في Computer College. المستخدم الثاني ينشر Found Item بالبيانات نفسها. عند فتح البلاغ المفقود سيحسب النظام المطابقة ويعرض درجة التشابه. بعد ذلك يرسل المستخدم الأول Claim مع إجابة تحقق خاصة، ثم يراجع المسؤول المطالبة من `/dashboard/admin/` أو `/admin/`، ويوافق عليها لتتحول العناصر إلى Returned.

## البنية الأكاديمية

- `accounts`: المستخدمون والملفات الشخصية.
- `items`: التصنيفات والمواقع والبلاغات والمطابقات وواجهات API.
- `matching`: محرك حساب الدرجات متعددة العوامل.
- `claims`: طلبات الاستلام والتحقق وقرار المسؤول.
- `notifications`: نموذج الإشعارات.
- `dashboard`: الصفحة الرئيسية ولوحات المستخدم والإدارة.
- `docs`: وثائق المتطلبات والتصميم والاختبارات.


بعد الترحيلات، يفضل تشغيل بيانات التصنيفات والمواقع الجاهزة:

```bash
python manage.py seed_demo
```

ثم سجّل حسابًا عاديًا من `/accounts/register/` أو أنشئ مسؤولًا عبر:

```bash
python manage.py createsuperuser
```
