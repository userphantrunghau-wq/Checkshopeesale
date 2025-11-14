import requests

class ShopeeClient:
    def get_flashsale_data(self):
        url = "https://shopee.vn/api/v4/flash_sale/get_all_flash_sale_items?limit=100"
        res = requests.get(url, timeout=10)
        if res.status_code != 200:
            return []
        data = res.json()
        return data.get("data", {}).get("items", [])
