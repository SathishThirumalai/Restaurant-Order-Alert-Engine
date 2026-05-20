from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from routes import order
from database import init_db

app = FastAPI(
    title="Restaurant Order Alert Engine",
    description="API for managing restaurant orders",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API Routes
app.include_router(order.router)


@app.on_event("startup")
def startup_event():
    """
    Initialize database on startup
    """
    print("\n" + "=" * 50)
    print("Restaurant Order Alert Engine - Starting Up")
    print("=" * 50)

    # Create tables
    init_db()

    print("[OK] Server ready!\n")


@app.get("/")
def home():
    """
    Home endpoint
    """
    return {
        "message": "Restaurant Order Alert Engine API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "orders": "/api/orders",
            "dashboard": "/dashboard",
            "customer": "/customer"
        }
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy"
    }


@app.get("/dashboard")
def dashboard():
    """
    Admin dashboard page
    """
    return FileResponse("index.html")


@app.get("/customer")
def customer_page():
    """
    Customer ordering page
    """
    return FileResponse("customer.html")