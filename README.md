# shop_app — Onlayn do'kon (2-variant)

Kurs: **Introduction to Django** · O'qituvchi: Erkaboy Qadamboyev
Loyiha: `shop_app`, ilova: `shop`, asosiy model: `Product (name, price, stock)`.

## Ishga tushirish

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Testlar: `pytest`

## 14-hafta: loyiha rejasi

**Modellar**
- `Category` — kategoriya (name)
- `Product` — mahsulot (name, price, stock, category → FK, image)
- `Order` — buyurtma (user → FK, product → FK, quantity, status, created_at)

**Sahifalar**

| URL | Vazifasi | Himoya |
|---|---|---|
| `/products/` | Ro'yxat (FBV, `select_related`) | `@login_required` |
| `/products/cbv/` | Ro'yxat (ListView) | `LoginRequiredMixin` |
| `/products/<id>/` | Detail + buyurtma formasi | — |
| `/products/add/` | Qo'shish formasi (rasm bilan) | `@login_required` |
| `/products/<id>/edit/` | Tahrirlash formasi | `@login_required` |
| `/products/orders/` | Mening buyurtmalarim | `@login_required` |
| `/products/about/` | Static: surat, video, JDU logotipi | — |
| `/accounts/signup/`, `/accounts/login/`, `/accounts/logout/` | Autentifikatsiya | — |
| `/api/shop/`, `/api/shop/<id>/` | DRF API | — |
| `/admin/` | Admin panel | staff |

**Foydalanuvchi rollari**
- *Mehmon* — detail sahifa va API'ni ko'radi, ro'yxatdan o'ta oladi.
- *Ro'yxatdan o'tgan foydalanuvchi* — ro'yxatni ko'radi, mahsulot qo'shadi/tahrirlaydi, buyurtma beradi.
- *Admin (superuser)* — admin panel orqali hamma narsani boshqaradi.

## Haftalar bo'yicha qayerda nima bor

| Hafta | Mavzu | Fayllar |
|---|---|---|
| 1–2 | Loyiha va ilova, `LANGUAGE_CODE='uz'` | `shop_app/settings.py` |
| 3 | Model, migratsiya, admin | `shop/models.py`, `shop/admin.py` |
| 4 | FBV, template, ListView | `shop/views.py`, `shop/templates/shop/product_list.html` |
| 5 | URL, `<int:id>`, `{% url %}` | `shop/urls.py`, `product_detail.html` |
| 6 | Forma, `is_valid()`, xatolar | `shop/forms.py` (`ProductForm`), `product_form.html` |
| 7 | `Category` FK, `__str__`, `select_related` | `shop/models.py`, `shop/views.py` |
| 8 | Signup, Login/Logout, `@login_required` | `shop/views.py` (`signup`), `templates/registration/` |
| 9 | Custom middleware | `shop/middleware.py`, `MIDDLEWARE` ro'yxati |
| 10 | Static fayllar, CSS | `static/`, `STATICFILES_DIRS`, `about.html` |
| 11 | `ImageField`, `request.FILES`, MEDIA | `Product.image`, `MEDIA_URL/ROOT` |
| 12 | DRF: Serializer, ViewSet, Router | `shop/serializers.py`, `shop/api_views.py` |
| 13 | pytest | `pytest.ini`, `tests/` |
| 14 | To'liq loyiha + Git | `Order` modeli, `.gitignore` |

> **10-hafta uchun:** `static/images/me.jpg` (shaxsiy surat), `static/images/jdu_logo.png`
> (JDU logotipi) va `static/videos/video.mp4` (qisqa video) fayllarini o'zingiz joylashtiring.

---

# Nazariy savollarga javoblar

## 1-hafta
**1. Veb-freymvork nima?** Veb-freymvork — bu veb-ilova yaratish uchun tayyor vositalar va qoidalar to'plami. U URL marshrutlash, ma'lumotlar bazasi bilan ishlash, shablonlar, xavfsizlik kabi takrorlanadigan ishlarni o'z zimmasiga oladi, dasturchi esa faqat biznes-logikaga e'tibor beradi.

**2. Django xususiyatlari.** (1) "Batteries included" — admin panel, ORM, autentifikatsiya, formalar tayyor holda keladi. (2) Xavfsizlik — CSRF, XSS, SQL-injection'dan himoya o'rnatilgan. (3) MVT arxitekturasi va masshtablanuvchanlik — kodni tartibli saqlaydi, katta loyihalarda ham ishlaydi.

## 2-hafta
**1. Loyiha fayllari.** `manage.py` — boshqaruv buyruqlari (runserver, migrate). `settings.py` — sozlamalar. `urls.py` — URL marshrutlari. `wsgi.py`/`asgi.py` — serverga ulash nuqtalari. `__init__.py` — papkani Python paketi qiladi. Ilovada: `models.py`, `views.py`, `admin.py`, `apps.py`, `migrations/`.

**2. Project va App farqi.** Project — butun sayt va uning umumiy sozlamalari (`shop_app`). App — aniq bir vazifani bajaruvchi mustaqil modul (`shop`). Bitta projectda bir nechta app bo'lishi mumkin, bitta appni boshqa projectlarda ham qayta ishlatish mumkin.

## 3-hafta
**1. Django ORM.** ORM (Object-Relational Mapping) — ma'lumotlar bazasi jadvallari bilan Python klasslari orqali ishlash imkonini beradi. SQL yozmasdan `Product.objects.filter(price__gt=100)` kabi so'rovlar yoziladi; kod o'qilishi oson, bazani almashtirish (SQLite → PostgreSQL) ham qulay.

**2. Migratsiyalar.** `makemigrations` — modeldagi o'zgarishlarni o'qib, migratsiya faylini (o'zgarishlar rejasini) yaratadi. `migrate` — shu fayllarni bazaga qo'llab, jadvallarni haqiqatda yaratadi/o'zgartiradi. Birinchisi reja tuzadi, ikkinchisi uni bajaradi.

## 4-hafta
**1. View va Template.** View — so'rovni qabul qilib, ma'lumotni bazadan olib, javob qaytaruvchi logika. Template — shu ma'lumotni foydalanuvchiga ko'rsatadigan HTML shablon. View "nima ko'rsatish"ni, template "qanday ko'rsatish"ni hal qiladi.

**2. FBV va CBV.** FBV — oddiy funksiya, `request` oladi va `response` qaytaradi; tushunish oson, to'liq nazorat beradi. CBV — klass ko'rinishidagi view (`ListView`, `DetailView`), tayyor funksionallikni meros orqali beradi, kamroq kod bilan ko'p ish qiladi va qayta ishlatish qulay.

## 5-hafta
**1. Path converter.** URL'dagi qismni ma'lum turga o'tkazib, view'ga argument sifatida beruvchi vosita: `<int:id>`, `<str:name>`, `<slug:slug>`. U noto'g'ri formatdagi URL'larni avtomatik rad etadi (masalan, `/products/abc/` `int` emas).

**2. Dinamik URL.** Oddiy URL doimiy: `/products/` hamisha bitta sahifa. Dinamik URL o'zgaruvchan qismga ega: `/products/1/`, `/products/2/` — bitta pattern (`<int:id>/`) va bitta view orqali har xil mahsulot ko'rsatiladi.

## 6-hafta
**1. Forms moduli.** Django forms HTML forma yaratish, kiritilgan ma'lumotni tekshirish (validatsiya), xatoliklarni ko'rsatish va tozalangan ma'lumotni olishni avtomatlashtiradi. `ModelForm` esa formani modeldan avtomatik yasaydi va `save()` bilan bazaga yozadi.

**2. GET va POST.** GET — ma'lumotni URL orqali yuboradi (`?q=olma`), sahifani olish va qidiruv uchun ishlatiladi. POST — ma'lumotni so'rov tanasida yashirin yuboradi, bazaga yozish uchun (mahsulot qo'shish formasi). Bizda forma GET'da bo'sh ko'rsatiladi, POST'da qabul qilinib `is_valid()` bilan tekshiriladi.

## 7-hafta
**1. Model bog'lanishlari.** One-to-One — bitta yozuvga faqat bitta yozuv (User ↔ Profile). One-to-Many (ForeignKey) — bitta kategoriyada ko'p mahsulot (Category → Product). Many-to-Many — har ikki tomonda ko'p (Product ↔ Tag: mahsulotda ko'p teg, tegda ko'p mahsulot).

**2. select_related.** Bog'liq ForeignKey ob'ektni asosiy so'rov bilan bitta SQL JOIN orqali oladi. Usiz har bir mahsulot uchun `product.category.name` alohida so'rov yuboradi (N+1 muammosi); `select_related('category')` bilan esa faqat 1 ta so'rov bo'ladi.

## 8-hafta
**1. Autentifikatsiya va session.** Autentifikatsiya — foydalanuvchi kimligini (login va parol orqali) tekshirish. Login qilingach, Django serverda session yaratadi va brauzerga `sessionid` cookie beradi; keyingi so'rovlarda shu cookie orqali foydalanuvchi aniqlanadi.

**2. @login_required.** Dekorator view'ni faqat tizimga kirgan foydalanuvchilar uchun ochiq qiladi. Kirmagan foydalanuvchi avtomatik `LOGIN_URL` sahifasiga (`?next=` bilan) yo'naltiriladi, shu bilan maxfiy sahifalar himoyalanadi.

## 9-hafta
**1. Middleware nima.** Middleware — har bir so'rov view'ga yetib borishidan oldin va javob foydalanuvchiga qaytishidan oldin ishlaydigan qatlam. So'rov `MIDDLEWARE` ro'yxati bo'yicha yuqoridan pastga, javob esa pastdan yuqoriga o'tadi. Loglash, autentifikatsiya, xavfsizlik uchun ishlatiladi.

**2. CsrfViewMiddleware.** POST so'rovlarda maxsus CSRF tokenni tekshiradi. Token formaga `{% csrf_token %}` orqali qo'shiladi; boshqa saytdan yuborilgan soxta so'rovda token bo'lmaydi va u 403 xato bilan rad etiladi (CSRF hujumidan himoya).

`settings.py` dagi `MIDDLEWARE` ro'yxati:
- `SecurityMiddleware` — HTTPS, xavfsizlik sarlavhalari.
- `SessionMiddleware` — sessiyalarni yoqadi.
- `CommonMiddleware` — URL oxiriga `/` qo'shish va h.k.
- `CsrfViewMiddleware` — CSRF himoyasi.
- `AuthenticationMiddleware` — `request.user` ni qo'shadi.
- `MessageMiddleware` — flash-xabarlar (`messages`).
- `XFrameOptionsMiddleware` — clickjacking'dan himoya (iframe taqiqlash).
- `shop.middleware.RequestTimingMiddleware` — bizning middleware: yo'l va vaqtni konsolga chiqaradi.

## 10-hafta
**1. Static fayllar.** CSS, JavaScript, rasm, shrift, video kabi o'zgarmaydigan fayllar. Ular sahifa dizayni va interaktivligi uchun kerak; Django ularni `{% static %}` tegi orqali to'g'ri manzil bilan ulaydi.

**2. STATICFILES_DIRS.** Ilovalardagi `static/` papkalardan tashqari, loyiha darajasidagi qo'shimcha static papkalarni ko'rsatadi (bizda `BASE_DIR / 'static'`). Shu orqali umumiy CSS/rasmlar bir joyda saqlanadi.

## 11-hafta
**1. FileField va ImageField.** `FileField` — istalgan faylni (PDF, hujjat) yuklash uchun. `ImageField` — `FileField` ning kengaytmasi, faqat rasmlarni qabul qiladi va Pillow orqali haqiqiy rasm ekanini tekshiradi, kenglik/balandlikni ham saqlashi mumkin.

**2. MEDIA sozlamalari.** `MEDIA_ROOT` — yuklangan fayllar diskda saqlanadigan papka. `MEDIA_URL` — shu fayllarga brauzerdan murojaat qilinadigan URL prefiks (`/media/...`). Ular static fayllardan farqli ravishda foydalanuvchi yuklagan fayllar uchun.

## 12-hafta
**1. API nima.** API — dasturlar bir-biri bilan ma'lumot almashadigan interfeys. Bizning API (`/api/shop/`) orqali mobil ilova yoki frontend mahsulotlarni JSON ko'rinishida olishi, qo'shishi va o'zgartirishi mumkin.

**2. Serializer.** Serializer model ob'ektlarini JSON'ga aylantiradi (serializatsiya) va kelgan JSON'ni tekshirib, model ob'ektiga aylantiradi (deserializatsiya). `ModelSerializer` buni model maydonlari asosida avtomatik qiladi.

## 13-hafta
**1. Nima uchun test yozamiz.** (1) Xatolarni erta, foydalanuvchiga yetib bormasdan topish. (2) Kodni o'zgartirganda eski funksionallik buzilmaganiga ishonch (regressiyadan himoya). (3) Testlar kod qanday ishlashi kerakligini hujjatlashtiradi.

**2. pytest asoslari.** `@pytest.mark.django_db` — testga ma'lumotlar bazasidan foydalanishga ruxsat beradi (har test uchun toza test bazasi). `assert` — shartni tekshiradi; shart noto'g'ri bo'lsa test FAILED bo'ladi.

## 14-hafta
**1. Git branch.** Branch — asosiy koddan ajralgan mustaqil ish chizig'i. Yangi funksiyani alohida branchda ishlab, asosiy (`main`) kodni buzmasdan sinab ko'rish, keyin merge qilish mumkin; jamoada parallel ishlashni osonlashtiradi.

**2. .gitignore.** Git kuzatmasligi kerak bo'lgan fayllar ro'yxati (`.venv/`, `__pycache__/`, `db.sqlite3`, `.env`, `media/`). U bo'lmasa repozitoriyga yuzlab MB virtual muhit, maxfiy kalitlar/parollar va shaxsiy ma'lumotlar bazasi tushib qoladi, boshqa kompyuterda konfliktlar paydo bo'ladi.
