import json
import math
from flask import Flask, render_template, request, jsonify
from database import db
from models import Property

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///uytop.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

TASHKENT_POIS = [
    {"name": "Prezident maktabi (Mirzo Ulug‘bek)", "type": "maktab", "lat": 41.3340, "lng": 69.3350},
    {"name": "110-ixtisoslashtirilgan maktab (Mirobod)", "type": "maktab", "lat": 41.3015, "lng": 69.2780},
    {"name": "5-sonli maktab (Yunusobod)", "type": "maktab", "lat": 41.3310, "lng": 69.2890},
    {"name": "324-davlat bog‘chasi (Chilonzor)", "type": "bogcha", "lat": 41.2890, "lng": 69.2190},
    {"name": "Wunderkind xususiy bog‘chasi", "type": "bogcha", "lat": 41.3180, "lng": 69.2540},
    {"name": "Toshkent Tibbiyot Akademiyasi (TMA)", "type": "ish", "lat": 41.3485, "lng": 69.1760},
    {"name": "IT Park Tashkent", "type": "ish", "lat": 41.3408, "lng": 69.3365},
    {"name": "Amir Temur xiyoboni (Markaz)", "type": "ish", "lat": 41.3111, "lng": 69.2797},
    {"name": "Artel / Texnopark zavodi (Yashnobod)", "type": "zavod", "lat": 41.2980, "lng": 69.3450},
    {"name": "Toshkent Traktor Zavodi (TTZ)", "type": "zavod", "lat": 41.3520, "lng": 69.3890},
    {"name": "Korzinka Supermarket / Chorsu bozori", "type": "dokon", "lat": 41.3260, "lng": 69.2345},
    {"name": "Samarqand Darvoza / Tashkent City Mall", "type": "dokon", "lat": 41.3160, "lng": 69.2480},
    {"name": "Farhod dehqon bozori (Uchtepa)", "type": "dokon", "lat": 41.2855, "lng": 69.1880}
]

def haversine_km(lat1, lon1, lat2, lon2):
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return round(R * c * 1.25, 2)

def get_nearby_distances(lat, lng):
    categories = {"maktab": None, "bogcha": None, "zavod": None, "dokon": None, "ish": None}
    for poi in TASHKENT_POIS:
        dist = haversine_km(lat, lng, poi["lat"], poi["lng"])
        cat = poi["type"]
        if categories[cat] is None or dist < categories[cat]["km"]:
            categories[cat] = {"name": poi["name"], "km": dist}
    return categories

def serialize_property(prop, target_lat=None, target_lng=None):
    nearby = get_nearby_distances(prop.lat, prop.lng)
    custom_km = haversine_km(prop.lat, prop.lng, target_lat, target_lng) if (target_lat and target_lng) else None

    return {
        "id": prop.id,
        "title": prop.title,
        "deal_type": prop.deal_type,
        "property_type": prop.property_type,
        "build_status": prop.build_status,
        "district": prop.district,
        "address": prop.address,
        "lat": prop.lat,
        "lng": prop.lng,
        "price": prop.price,
        "price_per_sqm": round(prop.price / prop.area, 1),
        "rooms": prop.rooms,
        "area": prop.area,
        "floor": prop.floor,
        "total_floors": prop.total_floors,
        "condition": prop.condition,
        "installment_info": prop.installment_info,
        "main_image": prop.main_image,
        "exterior_image": prop.exterior_image,
        "floorplan_image": prop.floorplan_image,
        "room_images": json.loads(prop.room_images),
        "included_items": json.loads(prop.included_items),
        "room_dimensions": json.loads(prop.room_dimensions),
        "owner_verified": prop.owner_verified,
        "owner_name": prop.owner_name,
        "owner_phone": prop.owner_phone,
        "description": prop.description,
        "nearby": nearby,
        "custom_km": custom_km
    }

@app.route('/')
def index():
    return render_template('Index.html')

@app.route('/api/pois', methods=['GET'])
def get_pois():
    return jsonify(TASHKENT_POIS)

@app.route('/api/properties', methods=['GET'])
def get_properties():
    deal_type = request.args.get('deal_type')
    district = request.args.get('district')
    build_status = request.args.get('build_status')
    rooms = request.args.get('rooms')
    target_lat = request.args.get('target_lat', type=float)
    target_lng = request.args.get('target_lng', type=float)

    query = Property.query
    if deal_type and deal_type != 'all':
        query = query.filter_by(deal_type=deal_type)
    if district and district != 'all':
        query = query.filter_by(district=district)
    if build_status and build_status != 'all':
        query = query.filter_by(build_status=build_status)
    if rooms and rooms != 'all':
        query = query.filter_by(rooms=int(rooms))

    props = query.order_by(Property.id.desc()).all()
    return jsonify([serialize_property(p, target_lat, target_lng) for p in props])

@app.route('/api/properties', methods=['POST'])
def create_property():
    data = request.json
    new_prop = Property(
        title=data['title'],
        deal_type=data['deal_type'],
        property_type=data.get('property_type', 'kvartira'),
        build_status=data.get('build_status', 'tayyor'),
        district=data['district'],
        address=data['address'],
        lat=float(data['lat']),
        lng=float(data['lng']),
        price=int(data['price']),
        rooms=int(data['rooms']),
        area=float(data['area']),
        floor=int(data.get('floor', 1)),
        total_floors=int(data.get('total_floors', 9)),
        condition=data.get('condition', 'Yaxshi'),
        installment_info=data.get('installment_info', 'Naqd yoki kelishilgan holda'),
        main_image=data.get('main_image') or "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=900&q=80",
        exterior_image=data.get('exterior_image') or "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=900&q=80",
        floorplan_image="",
        room_images=json.dumps(data.get('room_images', [])),
        included_items=json.dumps(data.get('included_items', ["Asosiy jihozlar"])),
        room_dimensions=json.dumps(data.get('room_dimensions', [{"room": "Umumiy maydon", "size": f"{data['area']} m²"}])),
        owner_verified=True,
        owner_name=data.get('owner_name', 'Uy egasi'),
        owner_phone=data.get('owner_phone', '+998 90 000 00 00'),
        description=data.get('description', '')
    )
    db.session.add(new_prop)
    db.session.commit()
    return jsonify({"status": "ok", "id": new_prop.id})

@app.route('/api/discount-request', methods=['POST'])
def discount_request():
    data = request.json
    prop = Property.query.get(data.get('property_id'))
    if not prop:
        return jsonify({"error": "Uy topilmadi"}), 404
    offer_price = data.get('offer_price')
    buyer_phone = data.get('buyer_phone')
    return jsonify({
        "status": "ok",
        "message": f"Sizning ${offer_price} taklifingiz uy egasi ({prop.owner_name} — {prop.owner_phone}) ga yuborildi! Tez orada {buyer_phone} raqamingizga bog‘lanishadi."
    })

@app.route('/api/ai-compare', methods=['POST'])
def ai_compare():
    data = request.json
    ids = data.get('ids', [])
    target_lat = data.get('target_lat')
    target_lng = data.get('target_lng')

    if len(ids) < 2:
        return jsonify({"error": "Taqqoslash uchun kamida 2 ta uy tanlang"}), 400

    p1 = Property.query.get(ids[0])
    p2 = Property.query.get(ids[1])
    if not p1 or not p2:
        return jsonify({"error": "Uylar topilmadi"}), 404

    s1 = serialize_property(p1, target_lat, target_lng)
    s2 = serialize_property(p2, target_lat, target_lng)

    def calculate_ai_score(item, other):
        score = 50
        reasons = []
        if item['price_per_sqm'] < other['price_per_sqm']:
            score += 16
            reasons.append(f"1 m² narxi arzonroq (${item['price_per_sqm']}/m²)")
        else:
            score += 6

        maktab_km = item['nearby']['maktab']['km']
        if maktab_km <= 1.5:
            score += 14
            reasons.append(f"Maktab juda yaqin ({maktab_km} km)")
        elif maktab_km <= 3.5:
            score += 8
        else:
            score += 3

        if item['build_status'] == 'tayyor':
            score += 10
            reasons.append("Ko‘chib kirishga 100% tayyor")
        elif item['build_status'] == 'ipoteka':
            score += 8
            reasons.append("Ipoteka / kredit imkoniyati bor")
        else:
            score += 4
            reasons.append("Qurilayotgan loyiha (sarmoya uchun qulay)")

        if len(item['included_items']) >= 4:
            score += 8
            reasons.append(f"{len(item['included_items'])} ta buyum qoldiriladi")

        if 1 < item['floor'] < item['total_floors']:
            score += 5
            reasons.append(f"Qulay o‘rta qavat ({item['floor']}/{item['total_floors']})")

        if item['custom_km'] is not None and item['custom_km'] <= 3.0:
            score += 10
            reasons.append(f"Belgilangan manzilga yaqin ({item['custom_km']} km)")

        return max(12, min(98, score)), reasons

    score1, reasons1 = calculate_ai_score(s1, s2)
    score2, reasons2 = calculate_ai_score(s2, s1)

    if score1 > score2:
        verdict = f"AI Xulosasi: «{s1['title']}» ({score1}/100 ball) umumiy qulaylik va narx-sifat bo‘yicha ustunroq."
    elif score2 > score1:
        verdict = f"AI Xulosasi: «{s2['title']}» ({score2}/100 ball) umumiy qulaylik va narx-sifat bo‘yicha ustunroq."
    else:
        verdict = f"AI Xulosasi: Ikkala uy ham teng imkoniyatga ega ({score1}/100 ball)."

    return jsonify({
        "house1": {"data": s1, "score": score1, "reasons": reasons1},
        "house2": {"data": s2, "score": score2, "reasons": reasons2},
        "verdict": verdict
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)