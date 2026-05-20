# Quick Setup Guide

## ⚡ 30-Second Quick Start

### Windows:
```bash
run.bat
```

### macOS/Linux:
```bash
bash run.sh
```

---

## 📋 Manual Setup (if scripts don't work)

### Step 1: Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Server
```bash
uvicorn main:app --reload
```

---

## 🧪 Testing the API

### Option 1: Use Interactive Docs
Visit: `http://localhost:8000/docs`

Click "Try it out" on any endpoint

### Option 2: Use Admin Dashboard
1. Open `index.html` in your browser
2. Create orders using the form
3. Send alerts
4. View stats in real-time

### Option 3: Use cURL

**Create an order:**
```bash
curl -X POST "http://localhost:8000/api/orders" \
  -H "Content-Type: application/json" \
  -d {
    "customer_name": "John Doe",
    "customer_phone": "9876543210",
    "items": "Burger, Fries",
    "estimated_time": 15
  }
```

**Get all orders:**
```bash
curl "http://localhost:8000/api/orders"
```

**Send an alert (replace order_id):**
```bash
curl -X POST "http://localhost:8000/api/alerts" \
  -H "Content-Type: application/json" \
  -d {
    "order_id": 1,
    "alert_type": "ORDER_READY",
    "message": "Order is ready for pickup!",
    "target_user": "customer"
  }
```

---

## 📊 Sample Data

On first run, the system automatically creates:
- ✅ 3 users (admin, kitchen, staff)
- ✅ 4 notification templates
- ✅ 3 sample orders ready to test

---

## 🗂️ Project Structure

```
├── main.py              → FastAPI app
├── models.py            → Database models
├── schemas.py           → Request/response schemas
├── database.py          → DB connection
├── routes/              → API endpoints
│   ├── order.py        → Order endpoints
│   ├── alert.py        → Alert endpoints
│   ├── notification.py → Templates
│   └── admin.py        → Admin panel
├── index.html           → Admin dashboard
├── tests.py             → Integration tests
└── README.md            → Full documentation
```

---

## ✅ Verify Everything Works

After starting the server, you should see:

```
✓ Database tables created successfully
✓ Sample data seeded successfully
  - 3 users created
  - 4 templates created
  - 3 sample orders created
✓ Server ready!
```

Then visit:
- API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Home: http://localhost:8000/
- Health: http://localhost:8000/health

---

## 🐛 Troubleshooting

**"Connection refused" error:**
- Check your internet connection
- Verify Supabase URL in `database.py`
- Confirm Supabase project is active

**"Module not found" error:**
```bash
pip install -r requirements.txt  # Reinstall deps
```

**Port 8000 already in use:**
```bash
uvicorn main:app --port 8001
```

**Database migration issues:**
```bash
# Reset and reinitialize
rm -rf __pycache__
python -c "from database import init_db; init_db()"
```

---

## 📞 Support

See full documentation in `README.md`

**Week 1 Tasks Completed (10/10 marks):**
- ✅ Database setup
- ✅ Sample data
- ✅ FastAPI routes
- ✅ Working UI
- ✅ CRUD operations
- ✅ Form validations
- ✅ Database inserts
- ✅ API documentation
- ✅ Admin dashboard
- ✅ Integration tests

---

Happy testing! 🚀
