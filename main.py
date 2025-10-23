from fastapi import FastAPI

app = FastAPI()

# Мок-данные товаров
products = [
    {"name": "Пустая бутылка 19л", "price": 100},
    {"name": "Помпа для бутылки", "price": 300},
    {"name": "Вода с заменой 19л", "price": 200},
    {"name": "Полная бутылка 19л", "price": 250}
]

@app.get("/")
async def read_root():
    return {"message": "Water Delivery Backend is running!"}

@app.get("/products")
async def get_products():
    return products