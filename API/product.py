from flask import Blueprint, request, jsonify
from Database.models import Product, Base
from Database.database import SessionLocal, engine

product_bp = Blueprint("product", __name__, url_prefix="/product")

Base.metadata.create_all(bind=engine)


@product_bp.route('/create', methods=['POST'])
def create_product():
    data = request.json

    product_id = data.get("product_id")
    name = data.get("name")
    price = data.get("price")
    quantity = data.get("quantity")

    if not product_id or not name or not price or not quantity:
        return jsonify({"error": "All fields are required"}), 400

    with SessionLocal() as session:
        existing_product = session.query(Product).filter_by(product_id=product_id).first()
        if existing_product:
            return jsonify({"error": "Product already exists"}), 400

        new_product = Product(
            product_id=product_id,
            name=name,
            price=price,
            quantity=quantity
        )

        session.add(new_product)
        session.commit()

        return jsonify({
            "message": "Product created successfully",
            "product_id": new_product.product_id,
            "name": new_product.name
        }), 201
