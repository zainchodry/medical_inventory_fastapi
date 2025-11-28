from fastapi import FastAPI
from app.database import Base, engine
from app.routes import users, medicines, categories, suppliers, stock, purchase, dashboard

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Medical Inventory System")

app.include_router(users.router)
app.include_router(medicines.router)
app.include_router(categories.router)
app.include_router(suppliers.router)
app.include_router(stock.router)
app.include_router(purchase.router)
app.include_router(dashboard.router)
