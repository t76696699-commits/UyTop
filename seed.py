import json
import random
from app import app
from database import db
from models import Property

# Har bir uy uchun 7 ta alohida xona va qism rasmlari
FULL_ROOMS_APT = [
    {"name": "🚪 Kirish xonasi (Prixojka)", "url": "https://images.unsplash.com/photo-1585412727339-54e4bae3bbf9?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛋️ Mehmonxona (Zal)", "url": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛏️ Yotoqxona", "url": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=800&q=80"},
    {"name": "🍳 Oshxona", "url": "https://images.unsplash.com/photo-1556911220-e15b29be8c8f?auto=format&fit=crop&w=800&q=80"},
    {"name": "🚿 Vanna va hojatxona", "url": "https://images.unsplash.com/photo-1584622650111-993a426fbf0a?auto=format&fit=crop&w=800&q=80"},
    {"name": "🌇 Balkon (Lodjiya)", "url": "https://images.unsplash.com/photo-1560185007-cde436f6a4d0?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛗 Lift va pod'ezd", "url": "https://images.unsplash.com/photo-1567496898669-ee935f5f647a?auto=format&fit=crop&w=800&q=80"}
]

FULL_ROOMS_LUX = [
    {"name": "🚪 Kirish xonasi (Prixojka)", "url": "https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛋️ Katta mehmonxona", "url": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛏️ Yotoqxona", "url": "https://images.unsplash.com/photo-1595526114035-0d45ed16cfbf?auto=format&fit=crop&w=800&q=80"},
    {"name": "🍳 Oshxona-studiya", "url": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?auto=format&fit=crop&w=800&q=80"},
    {"name": "🚿 Vanna va hojatxona", "url": "https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?auto=format&fit=crop&w=800&q=80"},
    {"name": "🌇 Keng balkon", "url": "https://images.unsplash.com/photo-1512918728675-ed5a9ecdebfd?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛗 Zamonaviy lift", "url": "https://images.unsplash.com/photo-1567496898669-ee935f5f647a?auto=format&fit=crop&w=800&q=80"}
]

FULL_ROOMS_UNFINISHED = [
    {"name": "🏗️ Qurilish jarayoni (Tashqi)", "url": "https://images.unsplash.com/photo-1541888946425-d81bb19240f5?auto=format&fit=crop&w=800&q=80"},
    {"name": "🚪 Kirish eshigi o‘rnatilgan", "url": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=800&q=80"},
    {"name": "🧱 Mehmonxona (Karobka)", "url": "https://images.unsplash.com/photo-1504307651254-35680f356dfd?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛏️ Yotoqxona bo‘linmasi", "url": "https://images.unsplash.com/photo-1503387762-592deb58ef4e?auto=format&fit=crop&w=800&q=80"},
    {"name": "🚿 Sanuzel nuqtasi (trubalar)", "url": "https://images.unsplash.com/photo-1584622650111-993a426fbf0a?auto=format&fit=crop&w=800&q=80"},
    {"name": "🌇 Balkon qismi", "url": "https://images.unsplash.com/photo-1560185007-cde436f6a4d0?auto=format&fit=crop&w=800&q=80"},
    {"name": "🛗 Lift shaxtasi va o‘rnatish", "url": "https://images.unsplash.com/photo-1567496898669-ee935f5f647a?auto=format&fit=crop&w=800&q=80"}
]

EXTERIORS = [
    "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=900&q=80",
    "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&w=900&q=80",
    "https://images.unsplash.com/photo-1515263487990-61b07816b324?auto=format&fit=crop&w=900&q=80",
    "https://images.unsplash.com/photo-1460317442991-0ec209397118?auto=format&fit=crop&w=900&q=80"
]

CONSTRUCTION_EXT = "https://images.unsplash.com/photo-1541888946425-d81bb19240f5?auto=format&fit=crop&w=900&q=80"

DISTRICTS = [
    ("Yunusobod", "Minor metro yaqini", 41.3264, 69.2845),
    ("Yunusobod", "Bodomzor / Mega Planet", 41.3380, 69.2880),
    ("Shayxontohur", "Boulevard TJM (Tashkent City)", 41.3145, 69.2489),
    ("Shayxontohur", "Chorsu / Beruniy metro", 41.3260, 69.2310),
    ("Chilonzor", "Novza metro / Muqimiy", 41.2925, 69.2230),
    ("Chilonzor", "Mirzo Ulug‘bek metro", 41.2810, 69.2090),
    ("Mirzo Ulug‘bek", "Buyuk Ipak Yo‘li metro", 41.3265, 69.3285),
    ("Mirzo Ulug‘bek", "Parkent bozori / IT Park", 41.3350, 69.3380),
    ("Uchtepa", "Farhod bozori / Lutfiy ko‘chasi", 41.2870, 69.1850),
    ("Uchtepa", "24-kvartal / Shiroq ko‘chasi", 41.2940, 69.1720),
    ("Sergeli", "Yangi Hayot / 5-metro bekati", 41.2248, 69.2185),
    ("Mirobod", "Oybek metro / Nukus ko‘chasi", 41.2985, 69.2740),
    ("Yakkasaroy", "Shota Rustaveli / Grand Mir", 41.2915, 69.2620)
]

ITEMS_LIST = [
    ["2 ta Samsung konditsioner", "Oshxona mebeli", "Kir yuvish mashinasi", "Smart TV 55\"", "Muzlatkich", "Balkon shkafi"],
    ["Markaziy sovutish", "Idish yuvish mashinasi Bosch", "Shkaf-kupe", "Issiq pol (tepliy pol)", "Wi-Fi router"],
    ["Temir eshik", "Akfa plastik romlar", "Suvoqdan chiqqan devorlar", "Hisoblagichlar"]
]

OWNERS = [
    ("Azizbek Karimov", "+998 90 911 22 33"),
    ("Dilshod Raximov", "+998 93 555 77 88"),
    ("Malika Yusupova", "+998 97 444 11 22"),
    ("Rustam Qodirov", "+998 90 321 65 43"),
    ("Jamshid Toshmatov", "+998 99 888 00 11"),
    ("Nodira Alimova", "+998 91 777 33 44")
]

# ====== KERAKLI SONLAR (shu yerdan o'zgartirish mumkin) ======
COUNT_RENT = 150         # ijara
COUNT_SALE = 350         # to'liq sotuv (tayyor)
COUNT_MORTGAGE = 300     # kredit / ipoteka
COUNT_UNFINISHED = 200   # bitmagan (qurilayotgan)


def build_dimensions(area):
    return [
        {"room": "Mehmonxona (Zal)", "size": f"{round(area*0.32, 1)} m²"},
        {"room": "Yotoqxona", "size": f"{round(area*0.24, 1)} m²"},
        {"room": "Oshxona", "size": f"{round(area*0.16, 1)} m²"},
        {"room": "Kirish xonasi", "size": f"{round(area*0.10, 1)} m²"},
        {"room": "Vanna va hojatxona", "size": f"{round(area*0.09, 1)} m²"},
        {"room": "Balkon", "size": f"{round(area*0.09, 1)} m²"}
    ]


def create_item(idx, deal_type, prop_type, build_status, title_suffix, rooms_set, ext_img, items, inst_text):
    dist, landmark, base_lat, base_lng = DISTRICTS[idx % len(DISTRICTS)]
    rooms = random.choice([1, 2, 3, 4])
    area = round(rooms * random.uniform(25, 33), 1)
    floor = random.randint(1, 9)
    total_floors = random.randint(max(floor, 5), 12)
    owner_name, owner_phone = OWNERS[idx % len(OWNERS)]

    if deal_type == "rent":
        price = rooms * random.randint(210, 290)
    else:
        rate = 720 if build_status == "qurilmoqda" else random.randint(1150, 1500)
        price = int(area * rate)

    return Property(
        title=f"{dist} ({landmark}) — {rooms} xonali {title_suffix} ({floor}/{total_floors}-qavat)",
        deal_type=deal_type,
        property_type=prop_type,
        build_status=build_status,
        district=dist,
        address=f"{dist} tumani, {landmark}, {idx}-uy, {random.randint(1, 80)}-xonadon",
        lat=round(base_lat + random.uniform(-0.008, 0.008), 5),
        lng=round(base_lng + random.uniform(-0.008, 0.008), 5),
        price=price,
        rooms=rooms,
        area=area,
        floor=floor,
        total_floors=total_floors,
        condition="Karobka (Qurilmoqda)" if build_status == "qurilmoqda" else "Yevro remont (Mebel va texnika bilan)",
        installment_info=inst_text,
        main_image=rooms_set[1]["url"] if build_status != "qurilmoqda" else ext_img,
        exterior_image=ext_img,
        floorplan_image="",
        room_images=json.dumps(rooms_set),
        included_items=json.dumps(items),
        room_dimensions=json.dumps(build_dimensions(area)),
        owner_verified=True,
        owner_name=owner_name,
        owner_phone=owner_phone,
        description=f"{landmark} yaqinida {floor}-qavatda joylashgan {rooms} xonali xonadon. Zamonaviy lift, balkon, alohida vanna-hojatxona va keng kirish xonasi mavjud."
    )


def seed_data():
    with app.app_context():
        db.drop_all()
        db.create_all()

        all_props = []
        idx = 0

        # 1. IJARA
        for _ in range(COUNT_RENT):
            idx += 1
            r_set = FULL_ROOMS_APT if idx % 2 == 0 else FULL_ROOMS_LUX
            all_props.append(create_item(
                idx, "rent", "kvartira", "tayyor", "kvartira ijaraga",
                r_set, EXTERIORS[idx % len(EXTERIORS)], ITEMS_LIST[idx % 2],
                "Oylik ijara to‘lovi (Kelishiladi)"
            ))

        # 2. TO'LIQ SOTUV (tayyor kvartira)
        for _ in range(COUNT_SALE):
            idx += 1
            r_set = FULL_ROOMS_APT if idx % 2 == 0 else FULL_ROOMS_LUX
            all_props.append(create_item(
                idx, "sale", "kvartira", "tayyor", "tayyor kvartira",
                r_set, EXTERIORS[idx % len(EXTERIORS)], ITEMS_LIST[idx % 2],
                "Naqd yoki kelishilgan holda (Chegirma bor)"
            ))

        # 3. KREDIT / IPOTEKA
        for _ in range(COUNT_MORTGAGE):
            idx += 1
            all_props.append(create_item(
                idx, "sale", "kvartira", "ipoteka", "ipoteka/kreditga kvartira",
                FULL_ROOMS_LUX, EXTERIORS[idx % len(EXTERIORS)], ITEMS_LIST[0],
                "Bank ipotekasi va subsidiya mavjud (15% boshlang‘ich to‘lov, 20 yilgacha)"
            ))

        # 4. BITMAGAN (QURILAYOTGAN) UYLAR
        for _ in range(COUNT_UNFINISHED):
            idx += 1
            all_props.append(create_item(
                idx, "sale", "novostroyka", "qurilmoqda", "qurilayotgan TJM (bitmagan)",
                FULL_ROOMS_UNFINISHED, CONSTRUCTION_EXT, ITEMS_LIST[2],
                "Hali qurib bitkazilmagan: 20% boshlang‘ich to‘lov, qolgani 36 oyga 0% rassrochka"
            ))

        random.shuffle(all_props)  # katalogda toifalar aralash chiqishi uchun
        db.session.add_all(all_props)
        db.session.commit()
        print(f"Muvaffaqiyatli: {COUNT_RENT} ijara + {COUNT_SALE} sotuv + {COUNT_MORTGAGE} kredit "
              f"+ {COUNT_UNFINISHED} bitmagan (Jami {len(all_props)} ta uy) bazaga qo'shildi!")


if __name__ == '__main__':
    seed_data()
