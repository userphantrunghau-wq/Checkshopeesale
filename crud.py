from sqlalchemy.orm import Session
from models import Product, Variant

def save_product_and_variants(db: Session, product_data, variant_list):
    product = db.query(Product).filter(Product.id == product_data["id"]).first()
    if not product:
        product = Product(
            id=product_data["id"],
            name=product_data["name"],
            image_url=product_data["image"],
            url=product_data["url"]
        )
        db.add(product)
        db.commit()
    for v in variant_list:
        variant = db.query(Variant).filter(Variant.id == v["id"]).first()
        if not variant:
            variant = Variant(
                id=v["id"],
                product_id=product.id,
                name=v["name"],
                original_price=v["original_price"],
                flash_price=v["flash_price"],
                discount_percent=v["discount_percent"],
                stock=v["stock"],
                flash_end_time=v["flash_end_time"],
                url=product.url
            )
            db.add(variant)
    db.commit()
