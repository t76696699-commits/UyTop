from datetime import datetime
from database import db


class Property(db.Model):
    __tablename__ = 'properties'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    deal_type = db.Column(db.String(20), nullable=False)  # 'sale' yoki 'rent'
    property_type = db.Column(db.String(50), nullable=False)  # 'kvartira', 'hovli', 'novostroyka'
    build_status = db.Column(db.String(50), default='tayyor')  # 'tayyor', 'qurilmoqda', 'ipoteka'

    district = db.Column(db.String(100), nullable=False)
    address = db.Column(db.String(250), nullable=False)
    lat = db.Column(db.Float, nullable=False)
    lng = db.Column(db.Float, nullable=False)

    price = db.Column(db.Integer, nullable=False)
    rooms = db.Column(db.Integer, nullable=False)
    area = db.Column(db.Float, nullable=False)
    floor = db.Column(db.Integer, nullable=False)
    total_floors = db.Column(db.Integer, nullable=False)
    condition = db.Column(db.String(100), nullable=False)
    installment_info = db.Column(db.String(250), default="Naqd yoki bank orqali")

    main_image = db.Column(db.String(500), nullable=False)
    exterior_image = db.Column(db.String(500), nullable=False)
    floorplan_image = db.Column(db.String(500), default="")
    room_images = db.Column(db.Text, nullable=False)

    included_items = db.Column(db.Text, nullable=False)
    room_dimensions = db.Column(db.Text, nullable=False)

    owner_verified = db.Column(db.Boolean, default=True)
    owner_name = db.Column(db.String(100), default="Uy egasi")
    owner_phone = db.Column(db.String(30), default="+998 90 123 45 67")
    description = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)