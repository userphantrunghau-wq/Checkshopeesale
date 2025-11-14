import threading, time
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from database import Base, engine, SessionLocal
from flashsale_service import FlashSaleService
from shopee_client import ShopeeClient
from notifier import TelegramNotifier
from config import FLASHSALE_JOB_INTERVAL

Base.metadata.create_all(bind=engine)
app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

def scheduler_loop():
    client = ShopeeClient()
    while True:
        db = SessionLocal()
        try:
            FlashSaleService(db, client).fetch_and_save()
        except:
            pass
        finally:
            db.close()
        time.sleep(FLASHSALE_JOB_INTERVAL)

threading.Thread(target=scheduler_loop, daemon=True).start()
