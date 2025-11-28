
# Medical Inventory System – FastAPI

A complete, beginner‑friendly and intermediate‑level **Medical Inventory Management System** built using **FastAPI**, **SQLAlchemy**, and **PostgreSQL/MySQL/SQLite**.

This project helps you understand:
- CRUD operations  
- Authentication (JWT)  
- Stock management  
- Purchase management  
- Supplier & Category management  
- API structure for production  
- Schemas, Models, Routers separation  

---

## 🚀 Features

### ✔ Authentication
- Register  
- Login with JWT  
- Protected Routes  

### ✔ Inventory Management
- Medicines CRUD  
- Categories CRUD  
- Suppliers CRUD  
- Purchases (Auto‑update stock)  
- Stock In / Stock Out  

### ✔ Stock History
- Track every stock movement  
- IN / OUT logs  

---

## 📁 Project Structure

```
app/
│
├── main.py
├── database.py
│
├── models/
│   ├── user.py
│   ├── category.py
│   ├── supplier.py
│   ├── medicine.py
│   ├── purchase.py
│   └── stock.py
│
├── schemas/
│   ├── user.py
│   ├── category.py
│   ├── supplier.py
│   ├── medicine.py
│   ├── purchase.py
│   └── stock.py
│
├── routers/
│   ├── auth.py
│   ├── categories.py
│   ├── suppliers.py
│   ├── medicines.py
│   ├── purchase.py
│   └── stock.py
│
└── utils/
    └── jwt_handler.py
```

---

## 🛠 Setup Instructions

### 1️⃣ Clone the project
```
git clone https://github.com/zainchodry/medical_inventory_fastapi.git
cd medical_inventory_fastapi
```

### 2️⃣ Create virtual environment
```
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install requirements
```
pip install -r requirements.txt
```

### 4️⃣ Run migrations (if using alembic)
```
alembic upgrade head
```

### 5️⃣ Start the server
```
uvicorn app.main:app --reload
```

---

## 🧪 API Testing (Postman Ready)

### 🔐 AUTH
```
POST /auth/register
POST /auth/login
```

### 📦 Inventory
```
POST /categories/
POST /suppliers/
POST /medicines/
POST /purchase/
POST /stock/in/{medicine_id}/{qty}
POST /stock/out/{medicine_id}/{qty}
```

### 📚 Full JSON Examples  
You can test all APIs easily in Postman.  
(Already provided separately in conversation.)

---

## 🗄 Database Tables

- Users  
- Categories  
- Suppliers  
- Medicines  
- Purchases  
- StockHistory  

---

## 📌 Requirements.txt (sample)
```
fastapi
uvicorn
sqlalchemy
pydantic
python-jose
passlib[bcrypt]
python-multipart
```

---

## 🤝 Contributing

Pull requests are welcome.

---

## 📄 License
MIT License

---

## 💬 Contact
If you need the full project code, setup help or deployment guide, message anytime.  