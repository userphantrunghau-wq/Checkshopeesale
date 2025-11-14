from sqlalchemy.orm import Session
import crud

class FlashSaleService:
    def __init__(self, db: Session, shopee_client):
        self.db = db
        self.client = shopee_client

    def fetch_and_save(self):
        items = self.client.get_flashsale_data()
        for p in items:
            product_data = {
                "id": p["itemid"],
                "name": p["name"],
                "image": p["image"],
                "url": f"https://shopee.vn/product/{p['shopid']}/{p['itemid']}",
            }
            variants = [{
                "id": p["itemid"],
                "name": p["name"],
                "original_price": p["price_before_discount"] / 100000,
                "flash_price": p["price"] / 100000,
                "discount_percent": float(p["raw_discount"]),
                "stock": p["stock"],
                "flash_end_time": p["end_time"],
            }]
            crud.save_product_and_variants(self.db, product_data, variants)
