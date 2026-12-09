# UyTop — Flask loyiha

## Ishga tushirish
```
pip install -r requirements.txt
python app.py
```
So‘ng brauzerda http://127.0.0.1:5000 ni oching. Birinchi ishga tushishda `uytop.db` (SQLite) avtomatik yaratilib, 28 e‘lon, 10 tuman va 13 xizmat bilan to‘ldiriladi. Ma‘lumotlarni qayta boshlash uchun `uytop.db` ni o‘chiring.

## Fayllar
- `app.py` — Flask va REST API (`/api/listings`, `/api/listings/<id>`, `/api/listings/post`, `/api/favorites`, `/api/compare`, `/api/services`, `/api/services/order`, `/api/applications`)
- `database.py`, `models.py`, `seed.py` — ulanish, sxema, boshlang‘ich ma‘lumotlar
- `templates/Index.html`, `static/style.css`, `static/app.js` — interfeys
- `static/images/logo.png` — ko‘k rangga o‘tkazilgan logotip (favicon ham shu)

## Rasmlar (SIZ qo‘yishingiz kerak)
Men rasmlarni yuklab loyihaga qo‘ya olmadim va o‘ylab topilgan havola yozmadim. Quyidagi fayllarni `static/images/listings/` ga qo‘ying (16:10 nisbatli JPG, kengligi kamida 800 px). Fayl bo‘lmasa, sayt avtomatik zaxira rasm ko‘rsatadi va sinmaydi. Yangi joylangan e‘lon `uy-new.jpg` ni ishlatadi.

| Fayl | E‘lon | Qanday rasm kerak |
|---|---|---|
| `static/images/listings/uy-1.jpg` | Tashkent City rezidensiyasi (Mirobod) | zamonaviy rezidensiya / yuqori qavatli bino fasadi |
| `static/images/listings/uy-2.jpg` | Yunusobod 4-kvartal, 2 xona (Yunusobod) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-3.jpg` | Minor metro yaqinida yangi uy (Shayxontohur) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-4.jpg` | Chilonzor, Novza metro yonida (Chilonzor) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-5.jpg` | Buyuk Ipak Yo‘li, 3 xonali (Mirzo Ulug‘bek) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-6.jpg` | Yakkasaroy hovli-uy (Yakkasaroy) | hovli-uy tashqi ko‘rinishi |
| `static/images/listings/uy-7.jpg` | Sergeli yangi turar joy (Sergeli) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-8.jpg` | Mirobod studiyasi (Mirobod) | studiya xona interyeri |
| `static/images/listings/uy-9.jpg` | Chilonzor 3 xonali (Chilonzor) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-10.jpg` | Yunusobod, Ming O‘rik (Yunusobod) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-11.jpg` | Amir Temur Xiyoboni, 2 xona (Yakkasaroy) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-12.jpg` | Shayxontohur, Oybek yaqinida (Shayxontohur) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-13.jpg` | Olmazor, Beruniy metro (Olmazor) | studiya xona interyeri |
| `static/images/listings/uy-14.jpg` | Olmazor 3 xonali oilaviy (Olmazor) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-15.jpg` | Uchtepa, Bodomzor yaqinida (Uchtepa) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-16.jpg` | Yashnobod yangi rezidensiya (Yashnobod) | zamonaviy rezidensiya / yuqori qavatli bino fasadi |
| `static/images/listings/uy-17.jpg` | Mirzo Ulug‘bek, IT Park yaqinida (Mirzo Ulug‘bek) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-18.jpg` | Yunusobod hovli-uy, bog‘li (Yunusobod) | hovli-uy tashqi ko‘rinishi |
| `static/images/listings/uy-19.jpg` | Chilonzor studiya, Novza (Chilonzor) | studiya xona interyeri |
| `static/images/listings/uy-20.jpg` | Sergeli 3 xona, yangi dom (Sergeli) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-21.jpg` | Sergeli hovli, 8 sotix (Sergeli) | hovli-uy tashqi ko‘rinishi |
| `static/images/listings/uy-22.jpg` | Mirobod, Pushkin ko‘chasi 2 xona (Mirobod) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-23.jpg` | Yakkasaroy elit penthaus (Yakkasaroy) | zamonaviy rezidensiya / yuqori qavatli bino fasadi |
| `static/images/listings/uy-24.jpg` | Shayxontohur, Chorsu yaqinida (Shayxontohur) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-25.jpg` | Mirzo Ulug‘bek, Minor ko‘li (Mirzo Ulug‘bek) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-26.jpg` | Yunusobod, Bodomzor studiya (Yunusobod) | studiya xona interyeri |
| `static/images/listings/uy-27.jpg` | Chilonzor 4 xonali oilaviy (Chilonzor) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-28.jpg` | Yashnobod, 2 xona ijara (Yashnobod) | ko‘p qavatli uy kvartirasi interyeri yoki fasadi |
| `static/images/listings/uy-new.jpg` | Foydalanuvchi qo‘shgan e‘lon | umumiy uy / interyer rasmi |

## Eslatmalar
- Xarita Leaflet + OpenStreetMap/CARTO plitkalari orqali ishlaydi (internet kerak; plitka yuklanmasa ham markerlar va boshqaruv ishlaydi).
- Ish joyi, maktab va uylar koordinatalari taxminiy. `seed.py` va `app.js` dagi `W`, `SC` ro‘yxatlarida aniqlashtiring.
- Ma‘lumotlar bazasi hozir SQLite; PostgreSQL uchun `database.py` va `models.SCHEMA` ni almashtirish kifoya.
