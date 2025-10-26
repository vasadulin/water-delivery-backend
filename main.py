from fastapi import FastAPI
from fastapi.responses import Response

app = FastAPI()

# Мок-данные товаров
products = [
    {"id": 1, "name": "Пустая бутылка 19л", "price": 300},
    {"id": 2, "name": "Помпа для бутылки", "price": 200},
    {"id": 3, "name": "Вода с заменой бутылки 19л", "price": 100},
    {"id": 4, "name": "Полная бутылка 19л", "price": 250}
]

@app.get("/")
async def read_root():
    return {"message": "Water Delivery Backend is running!"}

@app.get("/products")
async def get_products():
    import json
    return Response(
        content=json.dumps(products, ensure_ascii=False),
        media_type="application/json; charset=utf-8"
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001, reload=True)
    