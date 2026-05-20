# Restaurant Order Alert Engine

A robust FastAPI backend and modern HTML/JS frontend application for managing restaurant orders, complete with smart real-time alerts.

## 🚀 Features (Week 1 & 2 & 3)
- **Smart Delay Alerts**: Automatically flags orders stuck in `PREPARING` for over 10 minutes as `DELAYED`.
- **Live Order Feed & Analytics**: Real-time dashboard showing live order counts and a dynamic Chart.js doughnut chart.
- **Filters & Notifications**: Filter orders by status (Placed, Preparing, Ready, Delayed). Instant toast notifications when orders are marked ready or delayed.
- **Role-based Access**: Admin role required to delete orders; standard staff can update/create.
- **Export Data**: Easily export order reports as CSV directly from the dashboard.
- **Premium UI**: Modern dark theme with smooth animations, custom scrollbars, and glassmorphism cards.

## 📁 Project Structure
```
restaurant-alert-engine/
│── main.py            # FastAPI Application Entry
│── database.py        # SQLAlchemy & DB connection
│── models.py          # SQLAlchemy Models (Order)
│── schemas.py         # Pydantic Schemas & Validation
│── index.html         # Premium Dashboard UI
│── routes/
│   └── order.py       # Order API Endpoints
│── tests.py           # Week 1 Test Cases
│── test_advanced.py   # Week 2 & 3 Advanced Tests
```

## 🛠️ Setup Instructions

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Start the Development Server**
```bash
uvicorn main:app --reload
```
Alternatively, use the provided `run.bat` or `run.sh` script.

3. **Access the Dashboard**
Open your browser and navigate to:
[http://127.0.0.1:8000/dashboard](http://127.0.0.1:8000/dashboard)

## 🧪 Testing
Run the automated test suites using `pytest`:
```bash
pytest tests.py -v
pytest test_advanced.py -v
```

## 📚 API Endpoints
- `GET /api/orders` - Retrieve all orders (triggers Smart Alert updates)
- `POST /api/orders` - Create a new order
- `PUT /api/orders/{id}` - Update order status
- `DELETE /api/orders/{id}` - Delete order (Requires `X-Role: admin` header)
- `GET /api/export` - Download orders report as CSV
