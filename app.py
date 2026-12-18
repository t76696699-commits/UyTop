import json
import random
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from sqlalchemy import Boolean, Column, Float, Integer, String, Text, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# ================= DATABASE (SQLite) =================
DATABASE_URL = "sqlite:///./uytop.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class PropertyModel(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True)
    deal = Column(String(20), default="buy")
    title = Column(String(200), nullable=False)
    district = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    priceUSD = Column(Integer, nullable=False)
    area = Column(Integer, default=60)
    floor = Column(String(20), default="1/9")
    rooms = Column(Integer, default=2)
    material = Column(String(50), default="Monolit")
    renovation = Column(String(100), default="Yevroremont")
    furniture = Column(String(100), default="Jihozlangan")
    aiMatch = Column(Integer, default=90)
    verified = Column(Boolean, default=True)
    metro = Column(String(100), default="Yaqin metro bekati")
    metroTime = Column(String(100), default="Piyoda ~7 daqiqa")
    school = Column(String(100), default="Yaqin maktab")
    schoolTime = Column(String(100), default="Piyoda ~5 daqiqa")
    lat = Column(Float, default=41.305)
    lng = Column(Float, default=69.275)
    phone = Column(String(50), default="+998 90 123 45 67")
    desc = Column(Text, default="")
    photos_json = Column(Text, default="{}")


class PropertyCreate(BaseModel):
    deal: str = "buy"
    title: str
    district: str
    address: str
    priceUSD: int
    rooms: int = 3
    area: int = 85
    floor: str = "4/9"
    phone: str = "+998 90 123 45 67"
    desc: str = ""
    image: Optional[str] = None


class ViewingRequest(BaseModel):
    visit_date: str


class DiscountRequest(BaseModel):
    offer_price: int


# ================= SEED DATA (Boshlang'ich 8 ta uy) =================
SEED_PROPERTIES = [
    {
        "deal": "buy",
        "title": "Yakkasaroyda oilaviy 3 xona",
        "district": "Yakkasaroy",
        "address": "Yakkasaroy, Shota Rustaveli ko'chasi",
        "priceUSD": 112000,
        "area": 96,
        "floor": "3/7",
        "rooms": 3,
        "material": "Monolit",
        "renovation": "Yevroremont",
        "furniture": "Jihozlangan",
        "aiMatch": 93,
        "verified": True,
        "metro": "«Oybek» metrosi",
        "metroTime": "Piyoda ~8 daqiqa",
        "school": "54-maktab",
        "schoolTime": "Piyoda ~4 daqiqa",
        "lat": 41.2858,
        "lng": 69.2612,
        "desc": "Keng yashash xonalari, yopiq hovli va xavfsiz avtoturargoh.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=1000&q=80",
            "Oshxona": "https://images.unsplash.com/photo-1556911220-bff31c812dba?auto=format&fit=crop&w=1000&q=80",
            "Yotoqxona": "https://images.unsplash.com/photo-1616594039964-ae9021a400a0?auto=format&fit=crop&w=1000&q=80",
            "Hammom": "https://images.unsplash.com/photo-1584622650111-993a426fbf0a?auto=format&fit=crop&w=1000&q=80",
            "Tashqi ko'rinish": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Yorug' 3 xonali kvartira",
        "district": "Chilonzor",
        "address": "Chilonzor 9-kvartal, Bunyodkor ko'chasi",
        "priceUSD": 78000,
        "area": 74,
        "floor": "4/5",
        "rooms": 3,
        "material": "G'isht",
        "renovation": "Zamonaviy ta'mir",
        "furniture": "Qisman jihozlangan",
        "aiMatch": 92,
        "verified": True,
        "metro": "«Chilonzor» metrosi",
        "metroTime": "Piyoda ~6 daqiqa",
        "school": "162-maktab",
        "schoolTime": "Piyoda ~3 daqiqa",
        "lat": 41.2745,
        "lng": 69.2045,
        "desc": "Metro va bog'ga yaqin, tinch va yashil mahallada joylashgan yorug' xonadon.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1586023492125-27b2c045efd7?auto=format&fit=crop&w=1000&q=80",
            "Oshxona": "https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?auto=format&fit=crop&w=1000&q=80",
            "Yotoqxona": "https://images.unsplash.com/photo-1595526114035-0d45ed16cfbf?auto=format&fit=crop&w=1000&q=80",
            "Hammom": "https://images.unsplash.com/photo-1552321554-5fefe8c9ef14?auto=format&fit=crop&w=1000&q=80",
            "Tashqi ko'rinish": "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Keng 4 xonali oilaviy uy",
        "district": "Mirzo Ulug'bek",
        "address": "Qorasuv-3, Mirzo Ulug'bek tumani",
        "priceUSD": 125000,
        "area": 115,
        "floor": "2/9",
        "rooms": 4,
        "material": "Panel",
        "renovation": "Mualliflik dizayni",
        "furniture": "To'liq jihozlangan",
        "aiMatch": 90,
        "verified": True,
        "metro": "«Buyuk Ipak Yo'li» metrosi",
        "metroTime": "Transportda ~10 daqiqa",
        "school": "208-maktab",
        "schoolTime": "Piyoda ~5 daqiqa",
        "lat": 41.3256,
        "lng": 69.3421,
        "desc": "Katta oilalar uchun barcha sharoitlarga ega keng va shinam xonadon.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1000&q=80",
            "Oshxona": "https://images.unsplash.com/photo-1565538810643-b5bdb714032a?auto=format&fit=crop&w=1000&q=80",
            "Yotoqxona": "https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=1000&q=80",
            "Hammom": "https://images.unsplash.com/photo-1620626011761-996317b8d101?auto=format&fit=crop&w=1000&q=80",
            "Tashqi ko'rinish": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Yunusobodda zamonaviy 2 xona",
        "district": "Yunusobod",
        "address": "Yunusobod 4-mavze, Amir Temur shoh ko'chasi",
        "priceUSD": 65000,
        "area": 62,
        "floor": "5/9",
        "rooms": 2,
        "material": "Monolit",
        "renovation": "Yevroremont",
        "furniture": "Jihozlangan",
        "aiMatch": 89,
        "verified": True,
        "metro": "«Minor» metrosi",
        "metroTime": "Piyoda ~7 daqiqa",
        "school": "9-maktab",
        "schoolTime": "Piyoda ~6 daqiqa",
        "lat": 41.3385,
        "lng": 69.2842,
        "desc": "Shahar markaziga qulay transport aloqasiga ega yangi turar-joy majmuasi.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1000&q=80",
            "Oshxona": "https://images.unsplash.com/photo-1556911220-bff31c812dba?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Mirobodda premium penthaus",
        "district": "Mirobod",
        "address": "Nukus ko'chasi, Mirobod tumani",
        "priceUSD": 240000,
        "area": 185,
        "floor": "12/12",
        "rooms": 4,
        "material": "Monolit",
        "renovation": "Hi-Tech",
        "furniture": "To'liq jihozlangan",
        "aiMatch": 95,
        "verified": True,
        "metro": "«Kosmonavtlar» metrosi",
        "metroTime": "Piyoda ~9 daqiqa",
        "school": "110-maktab",
        "schoolTime": "Piyoda ~5 daqiqa",
        "lat": 41.2932,
        "lng": 69.2741,
        "desc": "Shahar manzarali terassa va aqlli uy tizimiga ega hashamatli xonadon.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1600585154526-990dced4db0d?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Shayxontohurda shinam 3 xona",
        "district": "Shayxontohur",
        "address": "Labzak ko'chasi, Shayxontohur",
        "priceUSD": 98000,
        "area": 84,
        "floor": "6/9",
        "rooms": 3,
        "material": "G'isht",
        "renovation": "Yevroremont",
        "furniture": "Jihozlangan",
        "aiMatch": 88,
        "verified": True,
        "metro": "«Abdulla Qodiriy» metrosi",
        "metroTime": "Piyoda ~10 daqiqa",
        "school": "41-maktab",
        "schoolTime": "Piyoda ~4 daqiqa",
        "lat": 41.3214,
        "lng": 69.2588,
        "desc": "Anhor bo'yi sayilgohiga yaqin, oilaviy yashash uchun ideal tanlov.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Chilonzorda qulay 1 xonali uy",
        "district": "Chilonzor",
        "address": "Chilonzor 5-kvartal",
        "priceUSD": 48000,
        "area": 42,
        "floor": "2/4",
        "rooms": 1,
        "material": "G'isht",
        "renovation": "Yaxshi",
        "furniture": "Jihozlangan",
        "aiMatch": 86,
        "verified": True,
        "metro": "«Novza» metrosi",
        "metroTime": "Piyoda ~7 daqiqa",
        "school": "103-maktab",
        "schoolTime": "Piyoda ~3 daqiqa",
        "lat": 41.2812,
        "lng": 69.2189,
        "desc": "Yosh oilalar yoki investitsiya uchun tayyor ijara daromadli xonadon.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=1000&q=80",
        },
    },
    {
        "deal": "buy",
        "title": "Tashkent City yaqinida 3 xona",
        "district": "Shayxontohur",
        "address": "Furqat ko'chasi, 12",
        "priceUSD": 168000,
        "area": 110,
        "floor": "8/16",
        "rooms": 3,
        "material": "Monolit",
        "renovation": "Mualliflik dizayni",
        "furniture": "To'liq jihozlangan",
        "aiMatch": 94,
        "verified": True,
        "metro": "«Xalqlar Do'stligi» metrosi",
        "metroTime": "Piyoda ~5 daqiqa",
        "school": "113-maktab",
        "schoolTime": "Piyoda ~6 daqiqa",
        "lat": 41.3125,
        "lng": 69.2435,
        "desc": "Qo'riqlanadigan hudud, yerosti avtoturargohi va zamonaviy infratuzilma.",
        "photos": {
            "Mehmonxona": "https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?auto=format&fit=crop&w=1000&q=80",
        },
    },
]


def serialize_property(p: PropertyModel) -> dict:
    return {
        "id": p.id,
        "deal": p.deal,
        "title": p.title,
        "district": p.district,
        "address": p.address,
        "priceUSD": p.priceUSD,
        "area": p.area,
        "floor": p.floor,
        "rooms": p.rooms,
        "material": p.material,
        "renovation": p.renovation,
        "furniture": p.furniture,
        "aiMatch": p.aiMatch,
        "verified": p.verified,
        "metro": p.metro,
        "metroTime": p.metroTime,
        "school": p.school,
        "schoolTime": p.schoolTime,
        "lat": p.lat,
        "lng": p.lng,
        "phone": p.phone,
        "desc": p.desc,
        "photos": json.loads(p.photos_json or "{}"),
    }


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(PropertyModel).count() == 0:
            for item in SEED_PROPERTIES:
                data = item.copy()
                photos = data.pop("photos", {})
                db.add(PropertyModel(**data, photos_json=json.dumps(photos, ensure_ascii=False)))
            db.commit()
    finally:
        db.close()
    yield


app = FastAPI(title="UyTop API", version="1.0.0", lifespan=lifespan)

# Static & Templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# ================= FRONTEND ROUTE (YANGI FASTAPI/STARLETTE SINTAKSISI) =================
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="Index.html")


# ================= API ROUTES =================
@app.get("/api/properties")
async def get_properties(
        q: Optional[str] = Query(None),
        district: Optional[str] = Query(None),
        rooms: Optional[str] = Query(None),
        verified: bool = Query(False),
        min_price: Optional[int] = Query(None),
        max_price: Optional[int] = Query(None),
        sort: Optional[str] = Query("default"),
):
    db = SessionLocal()
    try:
        query = db.query(PropertyModel)

        if verified:
            query = query.filter(PropertyModel.verified.is_(True))
        if district and district != "all":
            query = query.filter(PropertyModel.district == district)
        if rooms and rooms != "all":
            if rooms == "4+":
                query = query.filter(PropertyModel.rooms >= 4)
            elif rooms.isdigit():
                query = query.filter(PropertyModel.rooms == int(rooms))
        if min_price is not None:
            query = query.filter(PropertyModel.priceUSD >= min_price)
        if max_price is not None:
            query = query.filter(PropertyModel.priceUSD <= max_price)

        items = query.all()

        if q:
            q_lower = q.lower()
            items = [
                p for p in items
                if q_lower in p.title.lower()
                   or q_lower in p.address.lower()
                   or q_lower in p.district.lower()
            ]

        if sort == "cheap":
            items.sort(key=lambda x: x.priceUSD)
        elif sort == "expensive":
            items.sort(key=lambda x: x.priceUSD, reverse=True)
        else:
            items.sort(key=lambda x: x.id, reverse=False)

        return [serialize_property(p) for p in items]
    finally:
        db.close()


@app.post("/api/properties")
async def create_property(payload: PropertyCreate):
    db = SessionLocal()
    try:
        img_url = payload.image or "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=1000&q=80"
        new_prop = PropertyModel(
            deal=payload.deal,
            title=payload.title or "Yangi shinam xonadon",
            district=payload.district,
            address=payload.address or f"{payload.district} tumani",
            priceUSD=payload.priceUSD,
            rooms=payload.rooms,
            area=payload.area,
            floor=payload.floor,
            phone=payload.phone,
            desc=payload.desc or "Mulkdordan yangi joylashtirilgan e’lon.",
            aiMatch=random.randint(87, 96),
            verified=True,
            lat=41.30 + (random.random() - 0.5) * 0.04,
            lng=69.27 + (random.random() - 0.5) * 0.04,
            photos_json=json.dumps({"Asosiy ko'rinish": img_url}, ensure_ascii=False),
        )
        db.add(new_prop)
        db.commit()
        db.refresh(new_prop)
        return serialize_property(new_prop)
    finally:
        db.close()


@app.post("/api/properties/{prop_id}/viewing")
async def schedule_viewing(prop_id: int, req: ViewingRequest):
    db = SessionLocal()
    try:
        prop = db.query(PropertyModel).filter(PropertyModel.id == prop_id).first()
        if not prop:
            raise HTTPException(status_code=404, detail="E'lon topilmadi")
        return {"status": "ok", "message": f"{req.visit_date} ga ko‘rishga yozilish so‘rovi yuborildi!"}
    finally:
        db.close()


@app.post("/api/properties/{prop_id}/discount")
async def request_discount(prop_id: int, req: DiscountRequest):
    db = SessionLocal()
    try:
        prop = db.query(PropertyModel).filter(PropertyModel.id == prop_id).first()
        if not prop:
            raise HTTPException(status_code=404, detail="E'lon topilmadi")
        return {"status": "ok", "message": f"${req.offer_price} lik chegirma taklifingiz mulkdorga yuborildi!"}
    finally:
        db.close()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
