from fastapi import FastAPI
from fastapi.responses import Response
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import json

# HTTP статус коды
STATUS_OK = 200
STATUS_BAD_REQUEST = 400
STATUS_INTERNAL_ERROR = 500

app = FastAPI()

# Настройка CORS для работы с фронтендом
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене нужно указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Мок-данные товаров
products = [
    {"id": 1, "name": "Пустая бутылка 19л", "price": 300},
    {"id": 2, "name": "Помпа для бутылки", "price": 200},
    {"id": 3, "name": "Вода с заменой бутылки 19л", "price": 100},
    {"id": 4, "name": "Полная бутылка 19л", "price": 250}
]

# Хранение заказов (пока в памяти, потом переедет в БД)
orders = []
order_counter = 1

@app.get("/")
async def read_root():
    return {"message": "Water Delivery Backend is running!"}

@app.get("/products")
async def get_products():
    return Response(
        content=json.dumps(products, ensure_ascii=False),
        media_type="application/json; charset=utf-8"
    )

@app.post("/orders")
async def create_order(order_data: dict):
    """
    Создание нового заказа
    Ожидает:
    {
        "items": [{"id": 1, "name": "Пустая бутылка 19л", "price": 300, "quantity": 2}],
        "address": "ул. Примерная, д. 1",
        "delivery_time": "14:00",
        "comment": "Комментарий к заказу"
    }
    """
    global order_counter
    
    try:
        # Валидация данных
        if not order_data.get("items"):
            return {"error": "Нет товаров в заказе"}, STATUS_BAD_REQUEST
        
        items = order_data.get("items", [])
        address = order_data.get("address", "")
        delivery_time = order_data.get("delivery_time", "")
        comment = order_data.get("comment", "")
        
        # Формируем полную информацию о товарах
        order_items = []
        total = 0
        for item in items:
            product_id = item.get("id")
            quantity = item.get("quantity", 1)
            product = next((p for p in products if p["id"] == product_id), None)
            if product:
                item_total = product["price"] * quantity
                total += item_total
                order_items.append({
                    "product": product,
                    "quantity": quantity,
                    "total": item_total
                })
        
        # Создаем заказ
        order = {
            "order_id": order_counter,
            "creation_date": datetime.now().isoformat(),
            "closing_date": None,
            "items": order_items,
            "total": total,
            "address": address,
            "delivery_time": delivery_time,
            "comment": comment,
            "status": "new"
        }
        
        orders.append(order)
        order_counter += 1
        
        # Возвращаем созданный заказ
        return {
            "success": True,
            "order": order
        }
    
    except Exception as e:
        return {"error": str(e)}, STATUS_INTERNAL_ERROR

@app.get("/orders")
async def get_orders():
    """Получить все заказы (для админ-панели)"""
    return {"orders": orders}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)
    